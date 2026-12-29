# Direct the viewer’s attention

Write the sentence the audience should be able to finish. “The busiest branch slips to second because ___.” Work backwards from the missing evidence. Choose a stable visual reference, decide what may move, then choose a chart. A static exhibit can be the best answer.

## Worked rehearsal

Open examples/Chart-Morph.html. These are fictional orders in one period. Every order is either fulfilled or cancelled.

| Click | Speaker cue | Fixed | Change | Check |
|---|---|---|---|---|
| Start | Which branch looks busiest? | Common zero and 0–120 axis | None | North has 120 orders |
| 1 | Watch North move to the top. | Bar lengths, labels and IDs | Rows sort by orders | No value changes |
| 2 | How many reached customers? | Total outlines | Reveal cancelled portions from the right | North splits into 72 and 48 |
| 3 | Compare the solid lengths. | Order and total outlines | Suppress cancellations and expose fulfilled counts | West has 90 to North’s 72 |
| 4 | Who leads now? | Scale and fulfilled counts | Reorder by fulfilled count | West moves above North |

Do not infer why a customer cancelled. A count comparison cannot by itself establish service quality. For a rate question, show a separate percentage view with numerator and denominator explicitly identified.

## Six ways to continue a chart

1. **Line to event.** Mark the actual date on the full series. Move the viewport around that date. Keep a small overview with a range bracket. Extract the dated record with the same marker. A future outcome must stay hidden until the decision has been made. Never smooth across missing dates.
2. **Forecast to actual.** Hold the forecast and interval in view. Draw observed values along their actual dates. At a selected date connect forecast and observation with a measured difference. A revised forecast gets a new vintage label.
3. **Unit economics.** Hold a revenue column. Peel off verified costs into a waterfall with labelled starts and ends. Confirm that revenue minus costs equals contribution. Mixed signs require a visible zero. Never stack negative contributions as positive shares.
4. **Histogram to cohort.** Preserve bin boundaries. Highlight one bin and expand verified members into a strip plot. With aggregate data only, show a count and range. Never generate fake individual records.
5. **Scatter to record.** Keep axes fixed. Follow the selected entity into an adjacent detail view with its x and y values. If identities are unknown across years, compare distributions with separate panels.
6. **App to evidence.** Select an actual row, keep its identifier highlighted and reveal its series. A screenshot can supply a crop. A trustworthy plotted series needs actual values. Return to the original UI before taking a second action.

## Implementation decisions

Use one chart owner for the sequence. Allocate mark groups once, store geometry by key, compute target coordinates, then animate from the currently rendered geometry on a single clock. For many crossing ranks, isolate the focus row or reserve a side lane. Keep text upright. Avoid rolling counters through fictional values. Reveal final labels when the marks land. Use short moves for corrections, longer moves for changes of spatial context. Skip decorative motion during dense reading.

Keep the original IDs on reverse. Draw missing categories separately from zeroes. Verify the displayed result from source values independent of the animation. Stop at several fractions of a move, especially where ranks cross. If the viewer can briefly associate a label with the wrong number, simplify the move. A line turning into a pie or two unrelated curves melting into each other rarely preserves a meaningful mapping.
