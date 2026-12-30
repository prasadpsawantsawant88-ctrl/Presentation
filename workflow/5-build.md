# 5. Build

1. Copy the structure of the nearest template. Replace every word, number and picture.
2. Write scenes 1 to 3 first, build them and look. Fix the look before writing the rest.
3. Follow [engine/README.md](../engine/README.md) for fields and [guides/motion.md](../guides/motion.md)
   for what each transition is for.
4. Write notes as spoken sentences. See [guides/writing.md](../guides/writing.md).

```sh
python engine/validate.py deck.json        # no browser needed
python engine/build.py deck.json talk.html # embeds images from the deck's folder
python engine/check.py talk.html shots     # needs playwright; screenshots every move
```

Setup for check.py: `pip install playwright` then `playwright install chromium`.

Without code tools, check your JSON by hand against the checklist in step 6, reply with it in one
code block, and give these steps: download `engine/engine.html`, open it, press **Load a deck**,
paste, choose pictures, **Build deck**, **Save HTML**.

For a long deck that will not fit one reply, send `scenes` in two clearly labelled blocks and tell
the user to join the second list onto the first. Never abbreviate with "...".
