"""Optional captures for trusted offline HTML implementing window.review.
Install playwright for Python and its Chromium browser in your own test environment.
Run python resources/Review.py examples/Rush.html review-output
"""
import argparse
from pathlib import Path
from playwright.sync_api import sync_playwright

def capture(page, folder, name):
    page.evaluate("() => document.fonts.ready.then(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(()=>r(true)))))")
    page.screenshot(path=str(folder / (name + ".png")))

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('deck',type=Path)
    parser.add_argument('output',type=Path)
    args=parser.parse_args()
    args.output.mkdir(parents=True,exist_ok=False)
    errors=[]
    with sync_playwright() as engine:
        browser=engine.chromium.launch()
        for width,height in [(1440,810),(844,390)]:
            page=browser.new_page(viewport=dict(width=width,height=height),offline=True)
            page.on('pageerror',lambda e: errors.append(str(e)))
            page.on('request',lambda req: errors.append('External dependency '+req.url[:160]) if req.url.startswith(('http:','https:')) else None)
            page.goto(args.deck.resolve().as_uri())
            count=page.evaluate("() => window.review?.last")
            if type(count) is not int or not 0<count<=150:
                raise ValueError('Supply window.review.last as the last integer shot index, 1 to 150')
            for step in range(4*count+1):
                page.evaluate('v=>window.review.seek(v)',step/4)
                capture(page,args.output,f'{width}-{step:04d}')
            for i in range(count,-1,-1):
                page.evaluate('v=>window.review.seek(v)',i)
                capture(page,args.output,f'{width}-reverse-{i:03d}')
            if page.evaluate("() => Array.from(document.images).some(i=>!i.naturalWidth)"):
                errors.append('Broken HTML image')
            page.close()
        browser.close()
    if errors:
        raise RuntimeError(str(errors[:10]))
    print('Inspect the PNGs for overlaps, scale, legibility and visual continuity. Test playback separately.')

if __name__=='__main__':
    main()
