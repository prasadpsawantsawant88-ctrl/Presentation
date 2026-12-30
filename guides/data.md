# Data and charts

| The point is about | Use |
|---|---|
| one value | big number with `count` |
| comparing a few categories | `bar` |
| ranking, long labels | `hbar` |
| change over time | `line` |
| parts of one whole, up to 4 | `donut` |
| exact values | `table`, 5 rows at most |

- Set `highlight` to the item you are talking about. Everything else stays grey.
- Give `display` with units: "₹30", "68%".
- Bars start at zero. If a line's axis does not, set `min` and say so.
- Name the source, period and sample size in small type or in the notes.
- Mark illustrative numbers on screen.
- To compare two states, keep the chart's `id` and position on both scenes and change one thing.
- Correlation is not cause. Say which you have.

See templates/signed-chart.json for the sequence of comparing two months and then ranking the second month. Keep the id and unit stable and supply unique keys or labels. Use the same explicit scale for direct comparisons. In hand-coded presentations use resources/Chart-Direction.md.
