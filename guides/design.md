# Design

## Themes
Set `"theme": {"name": "..."}` and write colours as `$bg $ink $accent $accent2 $muted $paper`.

| Name | Feel | Suits |
|---|---|---|
| noir | black, cream, amber | products, film, general |
| signal | black, red, gold | history, debate, urgent cases |
| ivory | warm paper, oxblood | reports, humanities |
| boardroom | navy, teal, sand | management, finance, lessons |
| lab | white, blue, orange | research, data, bright rooms |
| forest | deep green, lime | sustainability, agriculture |
| plum | aubergine, coral, yellow | culture, marketing |
| reel | terracotta, charcoal, warm cream | cinematic essays, portfolios, case documentaries, honeycomb diagrams |
| blueprint | blue, cyan | engineering, operations |

Brand colours: `"theme": {"colors": {"accent": "#e4002b"}}`. Take them from the user's files.
Projector rooms with daylight need a light theme (lab, ivory).

## Type
| Use | Size on the 1600 x 900 canvas |
|---|---|
| Cover title | 160–330, `style: head` |
| Scene title | 80–130 |
| Big number | 200–400 |
| Body | 32–46 |
| Sources and labels | 24–28, never smaller |

Break lines yourself with `\n` so phrases stay together. Two families at most.
`"theme": {"fonts": {"head": "Georgia, serif"}}` changes them. The engine embeds Oswald Bold for headings. Other overrides rely on installed fonts. Check language coverage and fallback glyphs.

## Layout
- Margins of 100 at the sides and 60 top and bottom for text.
- One focal point. Leave a third of the frame quiet.
- Align to a few edges and reuse them across scenes, so morphs look intended.
- Colour has a job: one accent marks the thing being discussed.
- Never rely on colour alone to tell two things apart.

## The collage look
Huge type, a cut-out subject in front of it, flat colour bands, one textured background
(wood, cork, paper). Put the title at `z: 0` and the cut-out above it.

## Reel

Use the warm cinema palette for storytelling. Start on charcoal #343334 with cream #f1ddb5 titles and off-white #fff4df copy. Use terracotta #bc705b for the artwork or one large panel. Use near-black lettering on the terracotta. Reserve muted sand #d6c5b1 for secondary information on charcoal. Keep the fine cream border clear of text. Pair condensed live headings with short captions and monochrome photographs or silhouette art. Alternate a full composition, a split frame and a single focal detail. Keep colour and shape consistent for evidence.

In a honeycomb, choose one clear question at the centre and up to six equally important categories around it. Carry each polygon and its label by ID as it enlarges. The area of a selected cell indicates focus only. Use a chart for quantitative comparison. Replace the example counts and check the sum if the categories partition a total.
