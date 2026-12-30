#!/usr/bin/env python3
"""Usage: python engine/build.py deck.json out.html [image folder]
Puts the deck and its pictures inside engine.html to make one offline file."""
import base64, json, mimetypes, pathlib, sys
if len(sys.argv) < 3: sys.exit(__doc__)
root = pathlib.Path(__file__).resolve().parent
deck_path, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
folder = pathlib.Path(sys.argv[3]) if len(sys.argv) > 3 else deck_path.parent
deck = json.loads(deck_path.read_text(encoding="utf-8"))
from validate import check
errors,_=check(deck,folder)
if errors: sys.exit("\n".join(errors))
assets = {}
for scene in deck["scenes"]:
    for layer in scene.get("layers", []):
        name = layer.get("src")
        if name and not name.startswith("data:"):
            f = folder / name
            if not f.is_file(): sys.exit(f"Missing image: {f}")
            mime = mimetypes.guess_type(f.name)[0] or "image/png"
            assets[name] = f"data:{mime};base64,{base64.b64encode(f.read_bytes()).decode()}"
def block(html, ident, data):
    start = html.index(f'id="{ident}">') + len(f'id="{ident}">')
    end = html.index("</script>", start)
    return html[:start] + json.dumps(data, ensure_ascii=False).replace("<", "\\u003c") + html[end:]
html = (root / "engine.html").read_text(encoding="utf-8")
html = block(block(html, "deck", deck), "assets", assets)
title = deck.get("title", "Presentation").replace("&", "&amp;").replace("<", "&lt;")
html = html.replace("<title>Cinematic deck</title>", f"<title>{title}</title>")
out.write_text(html, encoding="utf-8")
print(f"Wrote {out} ({len(deck['scenes'])} scenes, {len(assets)} images)")
