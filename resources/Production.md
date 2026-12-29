# From a topic to a directed presentation

Use the relevant parts while building. The audience sees the story. Production instructions stay in the working materials.

## 1. Find the conflict

Finish this sentence with something concrete. “At first the audience expects ____. When they see ____ they will reconsider ____.” If the material has no surprise, identify a question they can answer or a skill they can demonstrate. Never manufacture suspense around a sensitive event.

Write two visual concepts with different physical settings and different ways to reveal information. Test each against source fidelity, the hardest middle exhibit, availability of assets, and whether it can sustain a close. A spectacular opening with no middle is a weak concept. Recommend the strongest in a sentence. Pick the other if requested.

For each act, plan backwards from the audience decision. Keep this compact record for each shot.

| Field | Example |
|---|---|
| Audience question | Can the second station cut the last wait in half? |
| Evidence | Six simultaneous orders, two minutes per drink, independent stations, hypothetical |
| Object and coordinates | Order 06 moves from x 1264 to 704 on a 1600 wide canvas |
| First move | Separate alternate orders vertically into two lanes |
| Midpoint | IDs readable, axis still, empty gap along the old row |
| Second move | Compress horizontally by schedule, retaining two-minute widths |
| Landing | Wait marker ends at 8:14. Reveal four minutes |
| Narration | “Two drinks start together. Count the pairs ahead of number six.” |
| Pause and reverse | Let the room count. Back restores spacing before rows rejoin |

### Spend the time where it counts

For a seven-minute talk one possible allocation is 12 seconds of opening, 48 seconds on the question, 90 seconds on context, 115 seconds of evidence, 70 seconds on a competing explanation, 55 seconds for a decision and 30 seconds to close. Time the actual script, leave space to read, and redistribute around the real argument. A one-minute pitch needs a shorter opening. Keep the audience in control after it.

## 2. Select a visual language

Treat these as examples of reasoning. Invent another visual language if that fits better.

| Story | First encounter | Middle reveal | Ending |
|---|---|---|---|
| Business decision | A tagged product on a shelf | Trace a shopper switching brands. Separate cannibalised from incremental sales using justified data | Return to the actual shelf space being contested |
| Product demonstration | A user waiting for an answer | Follow a specific verified input into the real screen and show a failure path | Put the resulting action back in the user's hands |
| Research defence | A surprising observation with its source | Zoom out to the sample, expose uncertainty and test an alternative | Revisit what can be stated about that observation |
| Lesson | A rolling die poised at a decision | Match outcomes to counted observations, then to a distribution | Ask for a prediction under a changed assumption |
| History or literature | A place or object with a question | Return to that object after a change in ownership, meaning or time | Revisit the first setting with a changed interpretation |
| Technical system | One request reaching a boundary | Pass its verified ID through stages. Freeze where latency accumulates | Rerun the request and disclose what remains unmeasured |

### Three sequences worked through

**Application walkthrough.** Begin with the actual failed task, for example an order that cannot be matched. A full-window verified screenshot supplies the geography. Keep the selected row in place as neighbouring rows recede. Slide the real detail view into the space beside it. Follow the same identifier into a verified resolution. Freeze long enough for the audience to read the audit trail. Pull back to the original list, with the updated state only if verified. Finish on the user's next action. A code repository can support implemented behaviour, but cannot prove user adoption. If there are no screenshots, build a clearly labelled process diagram and keep UI claims out.

**Case discussion.** Show one order at the proposed price. Spread it into a margin bridge with the original price held at the same height. Add only documented variable costs. Mark the break-even volume beside actual capacity. Invite a vote. Then test the one uncertain cost most likely to change the decision. Return to the original order with the decision condition visible. Present assumptions in the notes and beside any decisive number.

**Narrative.** Start with a closed letter on a desk. The stamp becomes the location on a map. Trace only evidenced travel. Let the map appear in the next setting as a physical wall map. Change the setting's light and depth to mark a shift in time. The closing shot returns to the desk with the opened letter. Keep direct quotes accurate and separate stylised reconstruction from historical evidence.

## 3. Prepare art that can move

Make a small continuity sheet. Record the recurring subject, distinguishing features, light direction, horizon, lens feel, material, colour references and what can change. Sketch where the title, foreground and destination will sit. Choose an image with a quiet space behind text. A synthetic background must never imply that a fabricated event was photographed.

For a layered shot, obtain separately usable elements. Reuse a reference when the tools allow. Check the edges at presentation scale, including hair, glass and shadows. For a cutout without transparency use a plausible physical frame, or crop to a verified detail. Do not claim independent movement inside a flattened image. For camera travel, allow enough image beyond the frame so no empty borders appear. Match grain and colour at normal size. Check the closing shot against the opening.

Reusable prompts to adapt before generating assets

- **Environment.** “Wide 16 by 9 establishing view of [specific place] during [time and weather]. Camera at [height], [lens feel], horizon at [fraction]. Light enters from [side]. Preserve an uninterrupted [dark or light] region across [percentage] for typography. Place [landmark] at [coordinate]. Leave foreground clear for [object]. Natural materials, no lettering or overlays.”
- **Subject.** “Using the same reference, isolate [specific object] at [angle], matching the [side] light, surface wear and proportions. Entire silhouette inside the frame. Transparent background if supported. No lettering, no extra props. Leave the contact shadow separate.”
- **Reverse angle.** “Same location and hour, facing [direction]. Preserve [two distinctive details]. Put the previous focal object at [position] and reveal [consequence] behind it. Keep [reading area] clear. No graphic overlays.”

Keep an asset list with file, creator or source, permitted use, whether generated or reconstructed, crop, alternate text and linked scene IDs. For a real product keep exact screenshots and technical diagrams separate from marketing art. If an asset is missing, redesign the shot around material you can actually deliver.

## 4. Compose, choreograph, then edit

- Allocate a primary reading area and protect it while the camera moves. Start around 6% from the edges. Use a single display family and a legible supporting face. Reserve a distinctive accent for the subject being tracked. Check projector contrast and avoid colour-only distinctions.
- Create depth with occlusion and a coherent vanishing point. Let an actual foreground object cross the frame when entering a new place. Keep document and chart text front-facing while read. A camera move should reveal something that the previous view could not explain.
- Alternate close, wide and detail views with still evidence. Try moving the object first, revealing the consequence second and letting the line of copy land last. Avoid asking viewers to chase moving paragraphs. Let a quiet cut mark an actual discontinuity.
- Optional sound should come from the world of the story. Cue a single event precisely, leave room for narration, include mute and stop on skip or replay. The whole argument must work in silence.
- The last shot answers the opening, tests the recommendation or leaves the class with a precise decision. Keep it visible for questions. Avoid an unrelated credit slide unless requested.

### Diagnose the middle

Hide headings and compare three consecutive slides. If only a wallpaper changes, replace one shot with an action. If all three share a left paragraph and right picture, decide what should fill the frame instead. If everything moves, hold the comparison still. If the motion carries no evidence, either connect a relevant object or cut. For a series of full-frame paintings, create a real map, physical book, timeline or other evidence layer outside the image. Never promise that a generic wipe is a morph.

## 5. Concrete implementation

Read resources/Motion.js. Inline it directly inside a script in the finished file. Use one integer for every landing, including intro shots. Define all geometry from the current fractional position. Build persistent nodes once. The same draw call must produce the same picture after a reverse or jump.

```js
// In this example mark is an existing SVG group containing a label and glyph.
const mark = document.getElementById('order-06')
function draw(x) {
  const lane = phase(x, 0, .38)
  const time = phase(x, .38, 1)
  const px = mix(1264, 704, time)
  const py = mix(502, 578, lane)
  mark.setAttribute('transform', 'translate(' + px + ' ' + py + ')')
}
const player = filmClock({draw, seconds:[1.6]})
window.review = {last:player.last, seek:player.seek}
document.getElementById('next').onclick = () => player.go(1)
document.getElementById('back').onclick = () => player.go(0)
```

In examples/Rush.html, positions 0–3 form the optional title sequence. Positions 3–9 are the presenter stops. The six ticket groups survive the change of layout and the schedule comparison. The wait line becomes the shorter comparison bar. The conclusion restores the room. Inspect the draw function rather than copying the café theme. The player has no runtime dependencies. Notes and buttons belong to the host deck. Use seek for instant jumps and go for timed moves. The drawing callback runs at construction, so avoid reading the unfinished player in it.

## 6. Quality checks before delivery

**Facts.** Reconcile the most consequential number independently. Check the counterexample, dates, product state, source notes, and whether a conclusion goes beyond evidence. Confirm privacy of embedded materials.

**Film.** View the opening, the hardest body transition and the close first. Inspect every landing and the quarter, half and three-quarter points of each complex move. Look for hidden or duplicated subjects, jumping anchors, blank frames, clipped shadows, changing units, tiny labels, repeating layouts and unintended text collisions. Check silently and with narration. Repair the underlying motion or composition. Render the changed shots again.

**Playback.** Open the saved HTML offline at a projector size and on a smaller landscape screen. Test fast next/back, reverse mid-move, notes, fullscreen, touch, skip, replay, reduced motion and end hold. For screen readers provide useful labels and readable equivalent values. Verify all fonts and images resolve without a network.

**Optional capture.** If Python Playwright and its Chromium are available, run `python resources/Review.py examples/Rush.html review-output` from the extracted folder. Use a fresh output folder. Run only on trusted files with the window.review interface above. This captures stills and checks some loading errors. Review the PNGs yourself. A successful run cannot establish editorial quality or real-time smoothness. With Node installed, `node resources/Clock-Test.cjs` checks the clock independently. Neither tool is required to present.

**Handoff.** Deliver the working HTML, how to open and edit it, what was verified, and any unavailable assets or untested behaviour. Avoid giving the user production homework when your tools can do it.
