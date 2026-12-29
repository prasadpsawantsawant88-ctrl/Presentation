"""Offline smoke checks for the two bundled SVG presentations. Run from kit root."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import shutil

def check(browser, name, width, height):
    page = browser.new_page(viewport=dict(width=width,height=height), offline=True)
    page.set_default_timeout(6000)
    errors = []
    page.on('pageerror',lambda error: errors.append(str(error)))
    page.on('request',lambda r: errors.append(r.url[:120]) if r.url.startswith(('https:', 'http:')) else None)
    page.goto((Path('examples') / (name+'.html')).resolve().as_uri())
    page.evaluate('() => document.fonts.ready.then(()=>true)')
    page.wait_for_function('() => !!window.review')
    stages = page.evaluate('() => [window.review.first || 0, window.review.last]')
    first, last = stages
    assert page.locator('svg').count() == 1
    if name == 'Price-War':
        assert page.evaluate("""() => [...document.fonts].some(f=>f.family.includes('Bebas') && f.status==='loaded')""")
    for i in range(first,last+1):
        page.evaluate('x=>window.review.seek(x)',i)
        outside = page.evaluate("""() => {
          const b=document.querySelector('svg').getBoundingClientRect()
          return [...document.querySelectorAll('svg text')].filter(t=>{
            for(let p=t;p;p=p.parentElement)if(+getComputedStyle(p).opacity===0)return false
            const r=t.getBoundingClientRect()
            return r.left<b.left-1||r.right>b.right+1||r.top<b.top-1||r.bottom>b.bottom+1
          }).map(t=>t.textContent)
        }""")
        assert not outside, (name,i,outside)
    page.keyboard.press('Home')
    page.keyboard.press('ArrowRight')
    page.wait_for_timeout(300)
    page.keyboard.press('ArrowLeft')
    page.wait_for_timeout(700)
    def verify(frame):
        assert page.evaluate("""x=>{
            const stage=document.querySelector('svg')
            const before=stage.outerHTML
            window.review.seek(x)
            return before===stage.outerHTML
        }""",frame), (name,'unexpected frame',frame)
    verify(first)
    page.keyboard.press('ArrowRight')
    page.wait_for_timeout(2050)
    verify(first+1)
    page.keyboard.press('n')
    assert page.locator('aside').is_visible()
    page.keyboard.press('Escape')
    assert not page.locator('aside').is_visible()
    page.emulate_media(reduced_motion='reduce')
    page.keyboard.press('ArrowLeft')
    verify(first)
    page.keyboard.press('End')
    verify(last)
    assert not errors, errors
    print(name,width,height,'passed')
    page.close()

if __name__=='__main__':
    with sync_playwright() as pw:
        browser=pw.chromium.launch(executable_path=shutil.which('google-chrome'))
        for name in ['Price-War','Rush']:
            for width,height in [(1440,810),(844,390)]:
                check(browser,name,width,height)
        browser.close()
