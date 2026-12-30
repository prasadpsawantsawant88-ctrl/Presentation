# Troubleshooting

| Problem | Fix |
|---|---|
| "Not valid JSON" | remove trailing commas and comments; escape quotes inside text as \" |
| Missing image box | the `src` name must match the file name exactly, including capitals |
| Text looks small | the engine shrinks text to fit its box; give the box more room or use fewer words |
| Objects fade instead of moving | give them the same `id` on both scenes |
| Pull-out does nothing special | the new scene needs a frame with `"shows": "previous"` |
| No sound | press **Play with sound**; browsers block sound before a click |
| No movement at all | the computer has "reduce motion" turned on |
| Fonts differ between computers | only installed fonts show; build and rehearse on the presenting machine |
| GitHub shows code, not slides | download the file, then open it |
