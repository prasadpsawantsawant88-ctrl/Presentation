# Collage Morph engine

For AI assistants. Use this route when the user wants a presentation that feels like a film opening:
huge lettering, cut-out pictures, and slides that turn into objects inside the next slide.
The animation code is already written in `engine.html`. You write content and layout as JSON.
Do not rewrite the engine.

Process: `../AGENTS.md` and `../workflow/`. This page is the format reference.

## Deliver
- With code: `python engine/validate.py deck.json`, `python engine/build.py deck.json talk.html`,
  `python engine/check.py talk.html shots`.
- Without: reply with deck JSON. The user opens `engine.html`, presses **Load a deck**, pastes it,
  selects pictures, presses **Build deck**, then **Save HTML**.

## Deck format
Canvas is 1600 x 900. `x`,`y` is the top-left corner.

```json
{"title": "My talk", "scenes": [
  {"bg": "#f7f1e3", "auto": 3, "notes": "Words to say", "transition": "morph",
   "layers": [{"id": "title", "type": "text", "text": "Hello", "x": 100, "y": 300, "w": 1400, "h": 300,
               "size": 260, "style": "head", "align": "center"}]}
]}
```

`bg`: a colour, `["centre","edge"]`, or `{"type": "bands"|"wood"|"paper"|"cork"|"spot"|"linear", "colors": [...]}`.
`auto`: seconds to hold during the opening film. Give it to the first 2 or 3 scenes only.

Layers. All take `id x y w h r` (degrees) `o` (opacity) `z` `enter delay shadow`.

| type | fields |
|---|---|
| text | `text` (use `\n` for line breaks), `size`, `color`, `style`: head or serif, `align`, `box` (label colour), `outline` |
| shape | `shape`: rect, circle, star, triangle, slant, arrow, hexagon (use h ≈ 0.866 × w), beam (projector cone). `color`, `radius` |
| image | `src` (file name), `cutout` (white edge, for transparent PNGs), `mono`, `fit`, `focus` |
| art | `art`: skyline, crowd, wall, rays, dots. `color`. Needs no image file |
| frame | `frame`: tv, cover, spread, phone, monitor, polaroid, billboard, window, plain. `src` or `art` for its screen. `masthead`, `kicker` for cover. `caption` for polaroid |
| chart | `kind`: bar, hbar, line, donut. `values`, `labels`, `display`, `highlight` (index), `color`, `accent`, `ink`, `min`, `max` |
| table | `rows` (first is the header), `highlight` (row index), `size` |
| icon | `icon`: user, users, check, cross, clock, money, chart, growth, bulb, gear, target, globe, lock, search, warning, box, truck, database, doc, mail, phone. `color`, `stroke` |

Text with `"count": true` counts its numbers up on arrival.

Theme: `"theme": {"name": "noir|signal|ivory|boardroom|lab|forest|plum|blueprint|reel", "colors": {}, "fonts": {"head": "", "body": ""}}`.
Write colours as `$bg $ink $accent $accent2 $muted $paper`. Default text colour is `$ink`.

`enter`: rise, fade, zoom, pop, slide (with `from`: left, right, up, down), letters (title assembles).

## Transitions
Set `transition` on the scene being arrived at. Back plays it in reverse.

| value | effect | requirement |
|---|---|---|
| morph | objects with the same `id` travel, resize, rotate and recolour | reuse ids |
| pullout | the previous slide turns out to be on a screen or page in this one | one frame with `"shows": "previous"` |
| `{"type":"dive","into":"frameId"}` | fly into a frame on the previous slide and arrive here | that frame exists on the previous slide |
| `{"type":"wipe","colors":[...]}` | slanted colour bands, for a change of chapter | |
| cut | hard cut | |

## Making it look directed
- Carry at least one object across every morph: a band becomes a sun, a TV becomes a magazine,
  a magazine becomes an open book. Same `id`, new position, size or frame.
- Use pullout or dive twice in a talk, at turning points. More than that tires the room.
- Use wipes selectively. Keep a composition stable during direct comparisons.
- Keep text clear of the objects behind it. Titles 100 to 330, body 28 to 40.
- Use the user's pictures or ones you are allowed to use. Do not copy real magazine or brand mastheads.
  Never present a generated picture of a real person or event as a photograph.

Worked decks are in `../templates/`. Do not reuse their content for other topics.

## Tracking data through a transition

Use templates/signed-chart.json as a working example. Each chart has an id for the comparison, a kind, numeric values and an optional unit. Use a new id for a new measure. Supply unique, nonempty string keys or use unique string labels as keys. Keys, labels and display arrays align with values. Use display for formatted text and the original numbers for geometry.

- Bar and hbar compare signed values around a shared zero. Keep the same id, kind, unit, min, max and set of keys. Ranks can change. Reorder labels and keys along with their values. Recalculate highlight by key.
- Lines interpolate observations only with identical keys in identical order. Use a custom trace reveal for an extending time series.
- The scale covers the whole compatible series. Give every state the same explicit min and max to fix it yourself. Include all values, plus zero for bars. Separate a value change from a sort. The motion shows two snapshots, never measured intermediate values.
- Different measures, entities, scales, kinds or unkeyed data require a new view. When reusing a layer box across different chart types its contents dissolve. Donuts require nonnegative parts with a positive sum.
- The default heading face is embedded Oswald Bold. Other font overrides require matching fonts at presentation time.

## Book cover
Default to one professional book-jacket design filling the widescreen canvas directly. Use top-level `"cover":"book"`. The controls sit at bottom right, the first scene stays composed when Play is pressed, and `auto` sets its hold. Use large live title typography with intentional line breaks, one illustration or graphic idea and a short supporting line. No physical book or bookshelf. Carry a title word or visual into the next scene through the same layer id. In templates/signed-chart.json ZERO becomes the chart baseline label. See resources/Cover.md for other treatments.
