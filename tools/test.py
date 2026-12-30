#!/usr/bin/env python3
"""Validates, builds and plays every template. Needs playwright. Screenshots go to ./check/."""
import pathlib, subprocess, sys, tempfile
root = pathlib.Path(__file__).resolve().parent.parent
def run(*a): subprocess.run([sys.executable, *map(str, a)], cwd=root, check=True)
with tempfile.TemporaryDirectory() as tmp:
    for deck in sorted((root / "templates").glob("*.json")):
        run("engine/validate.py", deck)
        out = pathlib.Path(tmp) / f"{deck.stem}.html"
        run("engine/build.py", deck, out)
        r = subprocess.run([sys.executable, "engine/check.py", str(out), str(root / "check" / deck.stem)], cwd=root, check=True, capture_output=True, text=True)
        print(r.stdout, end="")
        if "Errors: none" not in r.stdout: sys.exit(f"{deck.name} failed")
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    page = p.chromium.launch().new_page(viewport={"width": 1280, "height": 720})
    errors = []; page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto((root / "engine/engine.html").as_uri())
    page.click("#load")
    page.fill("#json", (root / "templates/pitch.json").read_text(encoding="utf-8"))
    page.click("#build"); page.click("#silent"); page.wait_for_timeout(7000)
    for key in ["ArrowRight", "ArrowRight", "ArrowLeft", "End", "Home", "n", "r"]:
        page.keyboard.press(key); page.wait_for_timeout(400)
    if errors: sys.exit(f"Player errors: {errors}")
print("All templates passed")
