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
