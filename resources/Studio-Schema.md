# Studio mode • contract for the model

Return one complete UTF-8 JSON object. No comments, trailing commas, JavaScript, markdown fences or omitted scenes. Use double quotes and escape line breaks as \n. The example below is a working two-state demonstration. Write the full deck your topic needs. The engine is already built. Do not output another player in JSON mode.

```json
{
  "title": "The choice",
  "slides": [
    {
      "name": "The starting point",
      "bg": "#102424",
      "notes": "We have a choice between two launch dates. Which constraint should we investigate first?",
      "seconds": 9,
      "layers": [
        {"id":"date","text":"September","x":90,"y":235,"w":1410,"size":180,"font":"serif","color":"#ffbf72"},
        {"id":"q","text":"Can we launch on time?","x":100,"y":540,"w":1200,"size":60}
      ]
    },
    {
      "name": "The constraint",
      "bg": "#102424",
      "ms": 1000,
      "notes": "In this fictional example, the review team has no openings until October. Ask which activities could run in parallel.",
      "sources": ["Illustrative case assumption"],
      "layers": [
        {"id":"date","text":"September","x":90,"y":72,"w":800,"size":66,"font":"serif","color":"#ffbf72"},
        {"id":"accent","x":90,"y":240,"w":12,"h":300,"fill":"#ffbf72"},
        {"id":"finding","text":"The first available review slot is in October.","x":150,"y":240,"w":1230,"size":94,"weight":700,"delay":350}
      ]
    }
  ]
}
```

## Canvas and layers

- Logical stage 1600 × 900. Coordinates are numeric design pixels, top left is (0,0). The player scales to fit. A practical content area is x=80–1520 and y=60–840. Backdrops may bleed to the edges. Keep rotation and scale in bounds unless explicitly cropping. Use the layer array as paint order, back first.
- Root requires a string title and a nonempty slides array. Per slide use name, bg (solid CSS colour), notes (spoken script string), optional sources (array of strings), seconds (autoplay hold including movement, minimum 2, default 9), ms (incoming duration in milliseconds, default 900), and a nonempty layers array. Use a distinct layer for each independent item.
- Every layer needs a string id plus numeric x, y and w. For block or image layers also give h. No units on numeric fields. Use JSON numbers, never numeric strings.
- Text needs text. Possible extras are size (default 40), weight (400 or 700), color, font ("serif", "sans", "mono", "display"), italic (boolean), align ("left", "center", "right"), line (unitless line height, default 1.12), spacing (letter spacing in design pixels). Omit h to allow natural text height. Use separate blocks behind text for padding. No HTML, Markdown, LaTeX or inline styles in text. Use readable Unicode and short worked steps for equations.
- Block needs fill (solid hex colour), w and h. Set radius for rounded corners or a circle. Use blocks for quantitative comparisons, overlays and purposeful diagrams. For bars, calculate lengths from a common baseline and label values directly. Do not insert chart screenshots for invented data.
- Image needs image (basename only, e.g. "product-01.png"), alt, w and h. Supply actual local JPG, PNG or WebP files as separate assets with matching case. No URLs or data URI in deck JSON. Set fit to "contain" for screenshots or "cover" for photography. Set focus e.g. "70% 50%" for crop alignment. One photo can be used repeatedly by its name. Keep screenshots proportionate.
- All layers support opacity (0–1), scale (1 by default, centred), rotate (degrees), radius, delay (ms) and rise (entry offset in px, default 34). Defaults are full opacity, zero rotation and zero radius. Transform occurs about the layer centre. Set rise to 0 on backgrounds. Keep delays below the hold time.

## Make it move

The player preserves a layer when the same id occurs on consecutive slides. Give that object a new position, scale, crop or size. An id must be unique within one slide and retain its type throughout. Keep content and image filename stable across a morph. Text strings change instantly, so use a new id to fade from one sentence to another. New layers enter from below and fade in. Removed layers fade away. For a stationary element keep its id, geometry and content unchanged. Use the same background colour between matched shots when possible. To stage a reveal, duplicate the slide in JSON, preserve its existing ids and add only the new material. Use a short new notes cue. Build real overview/detail movement, not a new set of ids on each slide.

Keep bullet lists short. Estimate text width using roughly 0.55 × size × character count for mixed case and more for capitals. Allow extra space for system fonts. Inspect at full size if possible. Arbitrary SVG, video, audio, live external embeds, data connections, branches, click hotspots and custom masks require custom HTML mode.

## Optional file automation

With file tools, Studio.html and a finished JSON object, use resources/pack.py. Place the referenced images beside the JSON and run:
```
python3 resources/pack.py path/to/deck.json path/to/New-Talk.html
```
Run from the extracted kit root. The browser route requires no Python. Test the resulting file either way.
