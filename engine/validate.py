#!/usr/bin/env python3
"""Usage: python engine/validate.py deck.json
Checks a deck without a browser. Errors must be fixed; warnings deserve a look."""
import json, math, pathlib, sys
TYPES = {"text", "shape", "image", "frame", "art", "chart", "table", "icon"}
TRANSITIONS = {"morph", "pullout", "dive", "wipe", "cut"}
def check(deck, folder):
    errors, warnings, previous = [], [], []
    scenes = deck.get("scenes")
    if not isinstance(scenes, list) or not scenes:
        return ['The deck needs a non-empty "scenes" list.'], []
    for n, scene in enumerate(scenes, 1):
        layers, ids, words = scene.get("layers", []), set(), 0
        for k, L in enumerate(layers):
            where = f"Scene {n}, layer {L.get('id', k)}:"
            kind = L.get("type")
            if kind not in TYPES: errors.append(f"{where} unknown type {kind!r}")
            if L.get("id") in ids: errors.append(f"{where} id used twice")
            ids.add(L.get("id"))
            for key in ("x", "y", "w", "h", "r", "o", "size"):
                v = L.get(key, 0)
                if not isinstance(v, (int, float)) or not math.isfinite(v): errors.append(f"{where} {key} must be a number")
            if errors: continue
            x, y, w, h = L.get("x", 0), L.get("y", 0), L.get("w", 1600), L.get("h", 900)
            if kind == "text" and L.get("o", 1) > 0:
                text, size = str(L.get("text", "")), L.get("size", 36)
                lines = text.split("\n")
                words += len(text.split())
                glyph = 0.46 if L.get("style") == "head" else 0.52
                widest = max(len(s) for s in lines) * size * glyph
                if widest > w * 1.05: warnings.append(f"{where} a line needs about {widest:.0f}px but the box is {w:.0f}px")
                if len(lines) * size * (0.96 if L.get("style") == "head" else 1.08) > h * 1.1: warnings.append(f"{where} {len(lines)} line(s) at size {size} do not fit height {h}")
                if size < 24: warnings.append(f"{where} size {size} is too small for a projector")
                if x < 0 or x + w > 1601 or y < 0 or y + h > 901: warnings.append(f"{where} text box leaves the canvas")
            if kind == "chart":
                v = L.get("values", [])
                if not v: errors.append(f"{where} chart has no values")
                for key in ("labels", "display"):
                    if key in L and len(L[key]) != len(v): errors.append(f"{where} {key} and values differ in length")
            if kind == "image" or L.get("src"):
                src = L.get("src", "")
                if not src: errors.append(f"{where} image has no src")
                elif src.startswith("http"): errors.append(f"{where} use a local file, not a web address")
                elif not src.startswith("data:") and not (folder / src).is_file(): warnings.append(f"{where} image file {src} is not beside the deck")
        t = scene.get("transition", "morph")
        name = t if isinstance(t, str) else t.get("type", "morph")
        if name not in TRANSITIONS: errors.append(f"Scene {n}: unknown transition {name!r}")
        if name == "pullout" and not any(L.get("shows") == "previous" for L in layers): errors.append(f'Scene {n}: pullout needs a frame with "shows": "previous"')
        if name == "dive" and isinstance(t, dict) and t.get("into") not in [L.get("id") for L in previous]: errors.append(f"Scene {n}: dive target is not on the previous slide")
        if n > 1 and name == "morph" and not ids & {L.get("id") for L in previous}: warnings.append(f"Scene {n}: nothing carries over from the previous slide, so this will not look like a morph")
        if words > 45: warnings.append(f"Scene {n}: {words} words on screen; move some to the notes")
        if not scene.get("notes"): warnings.append(f"Scene {n}: no speaker notes")
        previous = layers
    return errors, warnings
if __name__ == "__main__":
    if len(sys.argv) != 2: sys.exit(__doc__)
    path = pathlib.Path(sys.argv[1])
    try: deck = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e: sys.exit(f"Not valid JSON: {e}")
    errors, warnings = check(deck, path.parent)
    for m in errors: print("ERROR  ", m)
    for m in warnings: print("warning", m)
    print(f"{len(errors)} errors, {len(warnings)} warnings")
    sys.exit(1 if errors else 0)
