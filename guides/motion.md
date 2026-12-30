# Motion

Movement should explain something: what became what, where we went, what changed.

| You want to say | Use | How |
|---|---|---|
| "This is the same thing, seen differently" | morph | same `id`, new box, angle or colour |
| "This turns into that" | morph | same `id`, new `frame`, `art` or shape |
| "Step back: this is part of something bigger" | pullout | frame with `shows: "previous"` |
| "Look inside this" | dive | `{"type":"dive","into":"id"}` |
| "New chapter" | wipe | on the first scene of the chapter |
| "Contrast" | cut | use rarely |

## Recipes
- **Sun from a band:** a full-width rectangle gets a new x, y, w, h and `shape: "circle"`.
- **Screen becomes magazine becomes book:** one frame id, `frame` changing tv, cover, spread.
- **Title hands off:** small icon or bar keeps its id and moves to the corner of the next scene.
- **Zoom on a detail:** same image id, three or four times larger, partly off canvas.
- **Build a chart:** show it on a new scene; bars grow, lines draw and `count` numbers rise.
- **Reveal one item at a time:** duplicate the scene and add one layer per copy.

## Opening film
Give the first two or three scenes `auto` (2 to 5 seconds). End on a scene that waits, usually the
question. Use `enter: "letters"` once, on the first title.

## Restraint
Two pull-outs or dives a talk. One `letters`. Text being read stays still. If nothing connects two
scenes honestly, wipe or cut. The engine honours the system's reduced-motion setting.

## Charts
For repeated bar, hbar and line marks, follow the chart identity rules in engine/README.md. Preserve the plot box for a fair comparison. Use negatives as numbers. Never reverse their signs to make lengths positive. A motion between unlike measures must not imply a data match. Prefer a deliberate cut or reveal. Choose custom HTML when a task needs a different representation, such as a bar dividing into tracked purchases.
