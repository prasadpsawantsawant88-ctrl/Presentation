# Techniques from short videos

Ideas collected from PowerPoint short videos, rebuilt for this engine. Each recipe is a scene or two
in [`templates/techniques.json`](../templates/techniques.json). Copy the structure, not the words or
pictures. Use one or two in a talk, where the technique explains something.

| Ask for | Source | Recipe |
|---|---|---|
| Honeycomb opening, then push | [short](https://www.youtube.com/shorts/cHB7hPuMbPk) | `image` with `"mask": "honeycomb"`; next scene `"transition": {"type": "push", "from": "down"}` |
| Poll or quiz | [short](https://www.youtube.com/shorts/PZFHUf_EZ6g) | question scene, then a copy with the answer raised and the others at `"o": 0.3`. Voting is by hands |
| Video behind a cut-out headline | [short](https://www.youtube.com/shorts/AUK9W3FyCA0) | `video` layer, then a `knockout` above it with `points` for a slanted panel |
| Zoom through lettering | [short](https://www.youtube.com/shorts/6XCrMQea2Y0) | `image`, then `knockout`; next scene the same ids with `"zoom": 12, "at": [x, y]` inside a letter |
| Split card that opens | [short](https://www.youtube.com/shorts/YDTi0JPJ2zc) | one image twice with `"clip": [0,50,0,0]` and `[0,0,0,50]`; next scene move the halves apart and fade in a card |
| Zoomable contents page | [playlist](https://www.youtube.com/playlist?list=PLoyECfvEFOjZdvjCllWktrNhfM1Hjehub) | one `frame` per chapter; `{"type": "dive", "into": "chapter-2"}` |
| Plain Morph | [1](https://www.youtube.com/shorts/4sWubfXVr-E), [2](https://www.youtube.com/shorts/XTImevgo-is) | same `id` on two scenes, new position or size |
| Cinematic storytelling | [short](https://www.youtube.com/shorts/Q9WJOxTMrfQ) | see [motion.md](motion.md) and `templates/history.json` |
| Skyline that travels | [short](https://www.youtube.com/shorts/h0omCD3e9o0) | `art: "skyline"` wider than the canvas, same id, moved left on each scene |
| Hierarchy from bullets | [short](https://www.youtube.com/shorts/M3bLVquHhpM) | `tree` layer with indented `items` |
| Picture on a tilted screen | same | `image` with `corners` |
| Picture-filled lettering and waves | same | `text` with `src`; `image` with `"mask": "wave"` |
| Custom curved shapes | [short](https://www.youtube.com/shorts/_WbZDg971gA) | `shape` with `"shape": "path"` and `d` |
| Themed event slide | [short](https://www.youtube.com/shorts/2imfRbhcptk) | theme colours plus art and icons chosen for the occasion |

## Not reproduced
- Live polls with a QR code need an online form service. Ask the user for their form's QR image if wanted.
- Rotating 3D models. Use two or three photos of the object from different angles under one id.
- Live camera inside a slide, PowerPoint Designer and Microsoft's stock library.
- One link ([G0WKlt8BY8U](https://www.youtube.com/shorts/G0WKlt8BY8U)) had no description of the trick.
- [bc7_KJqxZSM](https://www.youtube.com/shorts/bc7_KJqxZSM) advertises a conference and shows no technique.

Recipes were written from text descriptions of the videos, not from watching them. They may differ
in look from the originals.
