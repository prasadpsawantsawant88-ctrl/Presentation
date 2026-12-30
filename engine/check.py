#!/usr/bin/env python3
"""Usage: python engine/check.py presentation.html [folder]
Screenshots every scene and three moments of every transition. Needs playwright."""
import pathlib, sys
from playwright.sync_api import sync_playwright
src = pathlib.Path(sys.argv[1]).resolve()
out = pathlib.Path(sys.argv[2] if len(sys.argv) > 2 else "check"); out.mkdir(parents=True, exist_ok=True)
with sync_playwright() as p:
    page = p.chromium.launch().new_page(viewport={"width": 1600, "height": 900})
    errors = []; page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto(src.as_uri()); n = page.evaluate("deckAPI.count")
    for i in range(n):
        if i:
            for t in (.25, .5, .75):
                page.evaluate("([i,t])=>deckAPI.frame(i,t)", [i, t])
                page.screenshot(path=out / f"{i:02d}-a-{int(t*100)}.png")
        page.evaluate("i=>deckAPI.show(i)", i)
        page.screenshot(path=out / f"{i:02d}-b-settled.png")
        clipped = page.evaluate("""()=>[...document.querySelectorAll('#world>.cam>.scene>.L')].filter(d=>{
          const t=d.querySelector(':scope>.tx'); return t&&(t.offsetHeight>d.offsetHeight*1.3||t.scrollWidth>d.offsetWidth+4)}).map(d=>d.dataset.id)""")
        if clipped: print(f"Scene {i+1}: text overflows its box: {clipped}")
    print("Errors:", errors or "none"); print(f"Screenshots in {out}/")
