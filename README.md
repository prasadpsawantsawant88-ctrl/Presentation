# Cinematic Presentation Kit · V8

Give an assistant a topic and optional source files. It chooses between a reusable Morph engine and a custom HTML presentation based on the hardest moment in your talk. Both routes aim to produce one presentation that opens offline.

**[Download the V8 upload ZIP](https://raw.githubusercontent.com/prasadpsawantsawant88-ctrl/Presentation/main/Cinematic-HTML-Kit-v8.zip)**

![Crossing Zero · widescreen book cover](examples/Crossing-Zero.jpg)

The default cover takes its cue from a single business book. In **Crossing Zero**, the title word ZERO moves onto the chart axis as a loss becomes a gain. The live typography remains editable. Open **examples/Signed-Chart.html** in the extracted ZIP or load [the JSON](templates/signed-chart.json) in the engine.

## Freight · layered poster cover

![Freight with the ship in front of the live title](examples/Freight-Cover.jpg)

Open **examples/Freight.html** in the ZIP. The ship passes in front of the editable title, then moves aside to reveal a supply chain case. The story and numbers are fictional. Both images are original AI-generated illustrations.

Ask for a “layered poster cover” on any suitable topic. To edit this example, load [freight.json](templates/freight.json) together with [cargo.webp](templates/cargo.webp) and [sea.webp](templates/sea.webp) in the engine. See [cover directions](resources/Cover.md).

## Reel · a vintage cinema theme

![After Dark and Honeycomb in terracotta, charcoal and cream](examples/Reel-Preview.jpg)

Open **examples/After-Dark.html** for an eight-scene film workshop with a projector opening, monitor pull-out, watch close-up and an editable ten-second timeline. Open **examples/Honeycomb.html** for a nine-scene operations case with six expanding cells. Both are in the ZIP. The case data are fictional.

Select the theme by asking for “Reel” or set `"theme":{"name":"reel"}`. Edit the [film sequence](templates/after-dark.json) or the [honeycomb](templates/honeycomb.json). Use the current engine for the projector beam and hexagons.

## Three more cinematic examples

![Selected scenes from The Cherry Effect, Ticket 42 and Five Minutes](examples/Cinematic-Preview.jpg)

Extract the ZIP and open a file in **examples**. Each talk has seven scenes, an automatic opening, speaker notes and reversible camera moves. Use arrows after the opening. The case and app are fictional. The classroom example uses a probability model.

| Play offline | What to watch | Edit |
|---|---|---|
| The-Cherry-Effect.html | Two cherries become sales bars. Follow 20 new flavour sales to find the five that actually grew volume. | [MBA case](templates/cherry-effect.json) |
| Ticket-42.html | A paper ticket moves into a kitchen monitor. A moving clock shows when to start cooking for a 12:30 pickup. | [Product demo](templates/ticket-42.json) |
| Five-Minutes.html | A café clock becomes a probability question. Compare waiting five minutes with waiting ten. | [Classroom lesson](templates/five-minutes.json) |

To request a similar talk, give your topic or name a specific example. See the [full template index](templates/README.md).

## Start a talk

Upload the ZIP to an assistant that can open archives and send your topic. If the assistant needs a starting instruction, use this.

> Read AGENTS.md in the kit. My topic is ____. Ask only essential questions, choose the best route for the visuals, and deliver the finished offline HTML.

For a repository-aware assistant, use [AGENTS.md](AGENTS.md) directly. For a text-only assistant, paste [PROMPT.md](PROMPT.md) for engine JSON or [Master-Prompt.txt](Master-Prompt.txt) for custom HTML.

## What changed

- A case comparing options or a documentary using camera pull-outs can use the engine. A product simulation, a camera travelling inside real data or a sequence where individual purchases form a chart can use custom HTML. Request either route explicitly whenever you want.
- Engine bar charts support gains and losses on opposite sides of zero. Shared keys keep bars, labels and line points attached to the right observations. The engine keeps a common scale for compatible states.
- Default engine headings use embedded Oswald Bold. Body fonts and overrides still depend on the presenting device. Test non-Latin headings on that device.
- Browser checks fail on detected text overflow. [Automated checks](https://github.com/prasadpsawantsawant88-ctrl/Presentation/actions/workflows/engine.yml) also test forward and reverse chart motion. A passing run cannot assess the story, visual quality or every overlap.

## Try it offline

1. Extract the ZIP. Open **examples/Signed-Chart.html** for a ready-to-play chart example. Watch North cross zero, then move in the ranking.
2. To edit or try another deck, open **engine/engine.html** and select **Load a deck**. Choose a [template JSON](templates/README.md) or paste the assistant's JSON. Add any required pictures. Use **Build deck**, then **Save HTML**.
3. In engine decks press **F** for fullscreen, arrows for navigation, **N** for notes, **R** to replay and **P** for the print dialog. Choose Save as PDF for a static backup. Notes appear on the same screen. Custom examples can have different controls. Neither route exports native PowerPoint.

## Explore the examples

[![Three treatments of the same product launch](examples/Shelf-Shift.jpg)](examples/Shelf-Shift.html)

Open **examples/Shelf-Shift.html** to compare Poster, Blueprint and Editorial treatments. **examples/Rush.html** follows café tickets into a staffing decision. **examples/Price-War.html** turns a poster into a pricing case.

## Resources

[Engine format](engine/README.md) · [Story](guides/story.md) · [Design](guides/design.md) · [Motion](guides/motion.md) · [Charts](resources/Chart-Direction.md) · [Cover](resources/Cover.md) · [Sources](workflow/2-sources.md)

Run `python tools/package.py` in a clean checkout to rebuild the upload ZIP. The bundle excludes archived releases, CI configuration and local checks. Use only trusted files and keep private inputs outside the public source folders.

The staged workflow and validation approach draw inspiration from [Hugo He's PPT Master](https://github.com/hugohe3/ppt-master). This independent implementation targets interactive HTML.
