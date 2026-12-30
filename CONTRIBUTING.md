# Changing the kit

- After editing `engine/engine.html`, run `python tools/test.py` and look at the screenshots.
- After editing the workflow, guides or deck format, run `python tools/make_prompt.py`.
- A new layer type or transition needs: the engine, `engine/validate.py`, `engine/README.md`,
  and a scene in `templates/layout-gallery.json`.
- Keep the engine one file with no network requests.
