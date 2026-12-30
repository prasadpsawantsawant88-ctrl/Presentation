# Cinematic Presentation Kit

Give an AI assistant this repository and a topic. It asks a few questions and hands back a
presentation that opens like a film: huge lettering, objects that morph from slide to slide, and
pages that turn out to be on a TV screen. One HTML file, works offline.

## Use it

Paste this into Claude, ChatGPT or another assistant, with your files attached:

> Use https://github.com/prasadpsawantsawant88-ctrl/Presentation (read AGENTS.md first).
> My topic is **…**. Ask me what you need, then make the presentation.

| Your assistant | What happens |
|---|---|
| Can run code | you get the finished `.html` |
| Can only read links | you get deck text; paste it into [engine.html](engine/engine.html) with **Load a deck**, then **Save HTML** |
| Cannot open links | paste [PROMPT.md](PROMPT.md) first, then as above |

To get `engine.html`, open it on GitHub and use the download button. Then open the downloaded file.

## Present it
Open in Chrome or Edge, press **F**, then **Play**. Arrows move. **N** notes and timer.
**R** replays the opening. **P** saves a PDF.

## What is inside

| Folder | Contents |
|---|---|
| [AGENTS.md](AGENTS.md) | where an assistant starts |
| [workflow/](workflow/) | seven steps from questions to handover |
| [guides/](guides/) | story, design, motion, writing, data, images, presenting, fixes |
| [engine/](engine/) | the player, deck format, validator, builder, screenshot checker |
| [templates/](templates/) | business case, lesson, app demo, research, pitch, project review, history, 17 layouts |
| [tools/](tools/) | read Word, PowerPoint, Excel and PDF sources |
| [examples/](examples/), [resources/](resources/), [Master-Prompt.txt](Master-Prompt.txt) | the hand-coded route for bespoke builds |
| [archive/](archive/) | old releases |

## Limits
The output is HTML, with PDF export. There is no PowerPoint export. Photo collages need pictures
from you. Check facts and figures before you present.

## Credit
The staged workflow and checking scripts take their cue from Hugo He's
[ppt-master](https://github.com/hugohe3/ppt-master). No code from it is included.
