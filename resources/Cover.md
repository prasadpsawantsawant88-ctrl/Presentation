# Art direction for a film-poster cover

Start with a single line about the subject. A price cut threatens margin. A user must find one exception among thousands. A decision made long ago still shapes a city. Choose the visual that expresses that line with the least explanation.

## Pick the composition that suits the words

| Composition | When it works | How to construct it | First move |
|---|---|---|---|
| Split headline | Two compact words or balanced phrases | On a 1600 × 900 stage reserve the central third for one sculptural subject. Put the two words on one optical baseline. Adjust both sides by eye. | Carry one word into a section heading while the subject makes space for evidence. |
| Asymmetric portrait or product | Long names, research questions or a detailed object | Light the subject on the outer third. Set the full title in the quiet half, with line breaks at natural phrases. | Open the product view or track a distinguishing feature. |
| Environmental title | A place or period drives the story | Frame the skyline, doorway or horizon. Place live text in open sky or shadow. A separate foreground layer can pass in front of the title without covering a crucial letter. | Travel through the doorway or reveal the location on a map. |
| Evidence as title | A verified observation is the hook | Make the actual measurement dominant with its unit, period and qualifier. Keep the underlying chart geometry available. | Shrink the figure into the correct data label and reveal its baseline and context. |

## Make art with a job to do

For a central subject adapt this brief. “Wide 16 by 9 editorial photograph. One [object] made of [material] bearing [detail relevant to the story]. Its silhouette fits the central third of the canvas at title height. Leave the outer thirds uninterrupted [surface or atmosphere]. Light from [direction], [shadow quality], one restrained edge light. Control the crop around [critical detail]. No words, numbers, logos or borders.” Inspect what was actually produced. If the subject intrudes, change the framing or the typography.

For business software, use a verified product detail or a relevant physical object. For academic work, visualise the question without implying results. For sensitive stories, use a restrained composition and accurately identified imagery. If no image tool is available, make live type and a verified diagram do the work.

## Type and delivery

- A short hook can sit above the exact formal title when required. Preserve required group names, institution, project and date. Never invent a credit. Move optional credits to an end frame or notes.
- Size for the actual words. With a 1600-pixel stage try 160–280 px condensed type for short words, 75–115 px for longer lines. Adjust after measuring. Use appropriate language fonts and natural reading order. Never split a word just to fit a picture.
- For offline use embed a permitted font and its licence or verify a system fallback. Use document.fonts.ready before measuring SVG text with getBBox. Map the boxes into stage coordinates when transformed. Check both ends of each line and leave visible air beside the silhouette.
- Test the still at 320 × 180. If the subject, title or ordering is ambiguous, recompose. Inspect the slide before play, after skip, mid-move, on reverse and with motion reduced. Visible interaction hints can appear on focus or pointer movement. Preserve a keyboard route.

## Worked example

Open examples/Price-War.html. A cracked stone king suggests fragility in a competitive game. The left word moves intact into the next heading. The king shifts right and the question appears on the left. A second click shows a fictional calculation. Compare the resting frame with examples/Price-War.jpg. The embedded Bebas Neue typeface is accompanied by its SIL Open Font License. The illustrative art was generated for this example. The title is live SVG text. Change the words and recompute placement before reusing the construction.
