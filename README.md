# Cinematic HTML Presentation Kit

Turn a topic, business case or application walkthrough into an offline HTML presentation. The assistant plans the story, writes speaker notes and designs Morph-style transitions around the subject.

**[Download the ready-to-upload ZIP](https://raw.githubusercontent.com/prasadpsawantsawant88-ctrl/Presentation/main/Cinematic-HTML-Kit-v7.zip)** · [Master prompt](Master-Prompt.txt) · [Examples](examples/)

## V7 · One case, three visual directions

[![Shelf Shift in poster, blueprint and editorial treatments](examples/Shelf-Shift.jpg)](examples/Shelf-Shift.html)

Extract the ZIP and open **examples/Shelf-Shift.html**. Switch between Poster, Blueprint and Editorial at any point. Follow three groups of buyers as they change flavours, then decide whether a fictional launch pays for itself.

The shorter [entry guide](00-START-HERE.md) points the assistant to the relevant resources for each task. The [source guide](resources/Source-to-Scene.md) covers documents, spreadsheets, applications, references and narrow revisions. Send a topic for a direct build or request an outline checkpoint for guided review.

The workflow draws inspiration from [Hugo He’s PPT Master](https://github.com/hugohe3/ppt-master), especially selective guidance, editable SVG composition and rendered checks. This independent kit produces offline HTML and does not include the native PowerPoint exporter.

## Open with a film poster

[![Price War · a cracked marble chess king divides the headline](examples/Price-War.webp)](examples/Price-War.html)

This preview loops at a shortened reading pace. The interactive version waits for you. Extract the ZIP and open **examples/Price-War.html**. Click or press the right arrow twice to go from a film poster to a pricing decision and its calculation. Use the left arrow to reverse. The [cover guide](resources/Cover.md) explains how to adapt the composition to another topic, a longer title or a formal assignment.

## A complete presentation from the opening shot to the decision

Extract the ZIP and open **[The 8:10 Rush](examples/Rush.html)** locally. Press **R** for the opening and use the arrows to follow six tickets from a rainy café counter into two service schedules. Press **N** for notes. The case is fictional and plays offline.

- [Production guide](resources/Production.md) includes story structures, image prompts, shot planning, detailed examples, timing and a review procedure.
- [Motion.js](resources/Motion.js) drives reversible custom sequences. [Clock tests](resources/Clock-Test.cjs) and [optional browser captures](resources/Review.py) support implementation and review.
- Paste the master prompt if your assistant cannot extract the ZIP. For a repository-aware assistant, ask it to read 00-START-HERE.md on main and use the current sources. Earlier ZIPs are archived versions.

## Direct every transition

Start with [the chart example](examples/Chart-Morph.html) after extraction. Use the arrow keys. The same branches change rank twice while the axis stays fixed. [Chart direction](resources/Chart-Direction.md) explains the design choices.

For an older ten-scene chapter deck with the matching HTML structure, open [Chapter-Upgrade.html](Chapter-Upgrade.html) locally and choose the original file. Save the updated copy. This tool adds spatial transitions between existing illustrations. It cannot separate objects inside a finished picture.

## Movie openings

Open **examples/One-Trade.html** after extracting the ZIP. Choose **Play** for original synthesized sound or **Silent** for visuals alone. Press **Esc** to skip and **R** to replay. The opening settles on a question and waits for you. Reduced motion starts there automatically.

The default custom HTML prompt now directs a short film around your subject. It plans the shots, reveals the title in the scene and carries an object into the talk. The optional Studio player retains its existing controls.

## Start with a topic

1. Upload the linked ZIP to an AI assistant that can read archives. Attach any relevant case files, redacted screenshots, data or assessment rubric.
2. Send your topic. For a reliable start, try the message below.
3. Answer any questions about the audience, timing or content. Say “you decide” for creative choices.
4. Download the finished HTML file, open it in a browser and rehearse offline.

> Read 00-START-HERE.md inside the attached ZIP and follow it. My topic is how our application works. Ask only necessary questions, then create the finished offline HTML presentation.

If your assistant cannot open archives, paste [Master-Prompt.txt](Master-Prompt.txt) and add your topic. [SKILL.md](SKILL.md) provides an alternative for tools that accept skill files. File creation and image generation depend on the assistant.

## Try a demo

Extract the ZIP and open an HTML example locally. GitHub’s file view shows the source. Use the arrow keys to advance, **N** for notes and **F** for fullscreen.

| Presentation | What to look for |
| --- | --- |
| [One Trade](examples/One-Trade.html) | Follow a simulated trade from a price chart to a receipt showing how costs reduce a ₹600 gain. |
| [Café probability](examples/Cafe-Demo.html) | See how the chance of a quiet café changes with the length of the wait. |
| [Cherry Cola](examples/Case-Demo.html) | Decide whether incremental sales cover launch costs in a fictional MBA case. |
| [Statplay](examples/App-Demo.html) | Follow a student through a probability lesson using illustrative interface mockups. |

## Resources

- [Guide.html](Guide.html) contains copyable prompts and troubleshooting. Open it after extraction so local links work.
- [Direction playbook](resources/Direction-Playbook.md) covers storytelling, camera moves, artwork and app demos.
- [Revision prompts](resources/Revision-Prompts.txt) help refine pacing, evidence and transitions.
- [Studio.html](Studio.html) is an optional offline builder for [Studio JSON](resources/Studio-Schema.md). Click **Build**, load an example JSON and any referenced images, then select **Preview deck** and **Save HTML**.

Custom HTML is the default. For a command-line Studio build, run this from the extracted folder with Python 3.9 or later. Choose a new output filename.

```sh
python3 resources/pack.py examples/Cafe.json My-Talk.html
```

Review generated code and check the claims before presenting. Embedded speaker notes and images are visible to anyone who receives the file.

## Playback checks

[Offline presentation playback](https://github.com/prasadpsawantsawant88-ctrl/Presentation/actions/workflows/playback.yml) runs the three SVG examples in Chrome at 1440 × 810 and 844 × 390 when their files or the browser test change on main. The workflow can also run manually. The test covers visible text bounds, navigation, interrupted transitions, notes and reduced motion. It does not assess the quality of the design or a particular projector. Opening the HTML examples requires no test setup.


For a local contact sheet of a trusted deck with the review hook, run `python resources/Review.py examples/Shelf-Shift.html review-output` with Python Playwright and Chrome or Playwright Chromium installed. Open **review-output/index.html**. Inspect final frames, quarter steps and reverse order at both sizes. The interactive examples themselves require only a modern browser.
