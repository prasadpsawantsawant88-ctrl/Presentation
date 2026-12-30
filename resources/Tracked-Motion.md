# Direct a sequence the audience can follow

Write one line per handoff before coding. Name the question, subject ID, three poses, what stays fixed, and what the presenter can point at after it settles. If every row says a new title enters from the side, redesign the sequence.

| Story | Wide | Halfway | Landing |
|---|---|---|---|
| App demo | A result occupies 18% of a monitor | The bezel falls away as the same result reaches 44% | At 78% width a highlighted row opens to reveal its inputs |
| MBA case | A store map shows eight affected sites | The eight selected dots move into named rows | Each dot stretches into its own sales bar from zero, labels stay attached |
| Lesson | A sentence appears on the original page | Track a single verb as the page recedes | The verb holds still while alternate endings align around it |

For a close-up around local point (u,v), interpolate scale s and the desired screen position (x,y). Set the SVG group transform to translate(x-s*u,y-s*v) scale(s). Use the same coordinate system throughout. Choose the destination to leave room for the explanation. Start by moving the viewer's eye, then reveal the evidence, then hold. Save abrupt cuts for changes of idea. Revisit the opening composition with the answer visible.

Use resources/Motion.js for timing. The clock alone creates no motion. Keep the subject alive across changes and interpolate its geometry inside draw. For example, with one persistent SVG group called detail and a local focus at (120,80) on a 1600 by 900 stage:

```js
detail.setAttribute('data-motion-id','selected-region')
function draw(t) {
  const a=phase(t,0,1), b=phase(t,1,2)
  const s=.5+1.5*a-.8*b
  const x=1220-410*a-420*b, y=245+210*a
  detail.setAttribute('transform',`translate(${x-s*120} ${y-s*80}) scale(${s})`)
  // Update context, labels and the record from t as well.
}
const clock=filmClock({draw,seconds:[1.9,1.5]})
window.review={last:clock.last,seek:clock.seek}
// Bind real controls to clock.go(clock.target + 1) and clock.go(clock.target - 1).
```

## Verify in the browser

Install Python Playwright and its Chromium browser. Run `python resources/Review.py deck.html new-review-folder --require-motion` on trusted custom HTML. Mark individual chart marks, images or subject groups with unique stable data-motion-id values. Exclude backgrounds, slide wrappers and UI. The optional flag requires a tracked zoom and, for three or more shots, motion after the first transition. Older decks can omit the flag.

Read motion-1440.json and motion-844.json alongside index.html. The probe matches actual DOM nodes at five samples per transition. It looks for an intermediate pose and at least 8% travel in viewport units or 25% size change. Zoom requires 1.5× growth or reciprocal shrink on both axes. Empty tracks can mean a cut, missing tags or a broken handoff. Inspect them. The test measures bounding boxes. It cannot establish meaning, detect all clipping, distinguish parent movement or evaluate canvas pixels. Inspect footage for these, especially if the subject intentionally disappears mid-shot. Compare the real Next and Back actions with the sampled frames. Verify an interrupted move, keyboard controls, and the reduced-motion path. Report precisely what was checked.
