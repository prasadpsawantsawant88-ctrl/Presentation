"""Create a compact browser contact sheet from tools/test.py captures."""
from pathlib import Path
from html import escape
from playwright.sync_api import sync_playwright

folder=Path(__file__).resolve().parents[1]/"check"
shots=sorted(folder.glob("*/*settled.png"))
if not shots: raise SystemExit("Run tools/test.py first")
index=folder/"review.html"
cards=[]
for shot in shots:
    path=escape(shot.relative_to(folder).as_posix())
    cards.append(f'<a href="{path}"><img src="{path}">{escape(shot.parent.name)} · {shot.name[:2]}</a>')
if (folder/"freight/00-b-settled.png").exists():
    cards.insert(0, '<img style="grid-column:1/-1;width:100%" alt="Layered poster readability check" src="freight/00-b-settled.png">')
index.write_text('<!doctype html><meta charset=utf-8><title>Template review</title><style>body{display:grid;grid-template-columns:repeat(5,1fr);gap:6px;background:#191919}a{color:white;font:12px system-ui;text-decoration:none}img{width:100%;display:block}</style>'+''.join(cards),encoding='utf-8')
with sync_playwright() as pw:
    browser=pw.chromium.launch()
    page=browser.new_page(viewport={"width":1600,"height":900},offline=True)
    page.goto(index.as_uri())
    page.screenshot(path=folder/"preview.jpg",full_page=True,type='jpeg',quality=86)
    browser.close()
