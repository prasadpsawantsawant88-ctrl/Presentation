"""Optional captures for trusted offline HTML implementing window.review.
Install playwright for Python and its Chromium browser in your own test environment.
Run python resources/Review.py examples/Rush.html review-output
"""
import argparse, json
import shutil

def contact_sheet(folder):
    """Relative links keep the review local. Click any image to inspect it."""
    parts = ['<!doctype html><meta charset=utf-8><title>Motion review</title>',
             '<style>body{font:16px system-ui;color:#eee;background:#17191b;margin:3%}section{display:grid;grid-template-columns:repeat(auto-fit,minmax(245px,1fr));gap:10px}img{display:block;width:100%}a{color:#ffe0bb;text-decoration:none}summary{padding:1em 0;cursor:pointer}</style>',
             '<h1>Review the sequence</h1><p>Inspect every landing and the motion between them. Open an image at full size to check labels.</p>']
    for width in (1440,844):
        files = sorted(folder.glob(f'{width}-[0-9]*.png'))
        for label,images in [('Landings',files[::4]),('Quarter steps',files),('Reverse',sorted(folder.glob(f'{width}-reverse-*.png'),reverse=True))]:
            parts.append('<details'+(' open' if label=='Landings' else '')+f'><summary>{width} px · {label}</summary><section>')
            for f in images:
                shot = int(f.stem.split('-')[-1]) / (1 if label=='Reverse' else 4)
                parts.append(f'<a href="{f.name}"><img loading="lazy" src="{f.name}" alt="Shot {shot:g}">Shot {shot:g}</a>')
            parts.append('</section></details>')
    (folder/'index.html').write_text(''.join(parts),encoding='utf-8')

from pathlib import Path
from playwright.sync_api import sync_playwright

def capture(page, folder, name):
    page.evaluate("() => document.fonts.ready.then(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(()=>r(true)))))")
    page.screenshot(path=str(folder / (name + ".png")))

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('deck',type=Path)
    parser.add_argument('output',type=Path)
    parser.add_argument("--require-motion",action="store_true",help="Require tracked zoom and, for 3+ shots, body motion")
    args=parser.parse_args()
    args.output.mkdir(parents=True,exist_ok=False)
    errors=[]
    with sync_playwright() as engine:
        browser=engine.chromium.launch(executable_path=shutil.which('google-chrome'))
        for width,height in [(1440,810),(844,390)]:
            page=browser.new_page(viewport=dict(width=width,height=height),offline=True)
            page.on('pageerror',lambda e: errors.append(str(e)))
            page.on('request',lambda req: errors.append('External dependency '+req.url[:160]) if req.url.startswith(('http:','https:')) else None)
            page.goto(args.deck.resolve().as_uri())
            count=page.evaluate("() => window.review?.last")
            if type(count) is not int or not 0<count<=150:
                raise ValueError('Supply window.review.last as the last integer shot index, 1 to 150')
            page.evaluate(Path(__file__).with_name("MotionAudit.js").read_text(encoding="utf-8"))
            for step in range(4*count+1):
                page.evaluate('v=>window.review.seek(v)',step/4)
                capture(page,args.output,f'{width}-{step:04d}')
                page.evaluate("() => window.sampleMotion()")
            report=page.evaluate("() => window.motionReport()")
            (args.output/f"motion-{width}.json").write_text(json.dumps(report,indent=2),encoding="utf-8")
            if args.require_motion and (not report["zoom"] or (count>1 and not report["body"])):
                errors.append(f"{width}px missing tracked zoom or body motion. Inspect data-motion-id and motion-{width}.json")
            for i in range(count,-1,-1):
                page.evaluate('v=>window.review.seek(v)',i)
                capture(page,args.output,f'{width}-reverse-{i:03d}')
            if page.evaluate("() => Array.from(document.images).some(i=>!i.naturalWidth)"):
                errors.append('Broken HTML image')
            page.close()
        browser.close()
    contact_sheet(args.output)
    if errors:
        raise RuntimeError(str(errors[:10]))
    print('Open index.html and inspect the PNGs for overlaps, scale, legibility and visual continuity. Test playback separately.')

if __name__=='__main__':
    main()
