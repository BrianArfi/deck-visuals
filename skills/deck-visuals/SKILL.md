---
name: deck-visuals
description: Build an HTML slide deck that shows ideas as pictures where a picture helps and keeps text where exact words matter. Suggests a treatment for every slide, asks once, then builds from a starter with 14 ready scenes. Use when making or restyling a deck, slides or a presentation, or when someone says "more visual" or "too much text". Not for PowerPoint or Google Slides files.
license: Apache-2.0
---

# deck-visuals

You make one self-contained HTML deck that the user presents from a browser. Not every slide gets a picture. You suggest, the user decides once, then you build.

The starter is `assets/starter.html`, next to this file: a keyboard-driven deck engine plus 14 scenes. Open it with `?grid` to see them all.

Answer in the user's language, and write the deck in the language its audience reads.

## Stage 1. Write the argument first

Ask who is in the room if you do not know. Then write one line per slide, where each line is the slide's title and states the takeaway. "Payments are ready for launch" works. "Payments status" does not.

For a deck that proposes something, use this order: problem, impact, why now, solution, why this solution, what it looks like, end result, next step. The last slide asks one question that takes a yes or a no.

Check: reading only the titles, in order, tells the whole story.

## Stage 2. Suggest a treatment for each slide

For each title ask: **what does the audience have to see to believe this?**

| The title is about | Treatment | Scene in the starter |
| :--- | :--- | :--- |
| One problem seen in separate moments | Picture | `three-pictures` |
| A cost or habit that repeats | Picture | `loop` |
| Several changes landing together | Picture | `stacking-up` |
| How an idea or process works | Picture | `flow-with-return` |
| Ours against the alternatives | Picture | `compare-rows` |
| Many sources, one place, many users | Picture | `hub` |
| The result, today and after | Picture | `before-after` |
| How the parts run, for a technical room | Picture | `system-and-run` |
| Proof that something exists or works | Real screen | `real-screen` |
| How to do it, click by click | Real screen | `marked-steps` |
| Amounts, trends, shares | Chart | none, draw a real chart to scale |
| Who, when, and the ask | Mixed | `people-dates-ask` |
| A decision, policy or quote where the exact words matter | Text | `text-statement` |
| Exact values people check or compare | Text | `text-table` |
| Separate points with no link between them | Text | `text-points` |

Choose **text** when a picture would only decorate. Test: cover the labels. If the shape still says something (a loop, a gap, a crowd, a before and after), draw it. If it is boxes around sentences, use text.

No scene fits: draw a new one under the rules in Stage 4. Do not bend the message to fit a scene.

Output: a table with one row per slide: number, title, treatment, the picture in one line, why.

Check: every slide has a row, and every "Text" row has a reason.

## Stage 3. Ask once, with your suggestion filled in

Ask before you write any HTML. The answer also approves the titles.

1. **How visual should this deck be?** As suggested (recommended), more visual, or more text. Show what each option changes, slide by slide.
2. **Up to three toss-up slides**, only where two treatments are both good. Show a small ASCII sketch of each, the recommended one first.

How to ask:

- **Claude Code:** one `AskUserQuestion` call. Put the slide list and the sketches in each option's `preview`.
- **Codex and other agents:** use the question tool if there is one. If not, write the questions as a short numbered list, end your turn and wait for the answer.

Skip the question when the user already named the treatment, asked you to just build it, or is changing one slide. Nobody is there to answer: build as suggested and say so.

## Stage 4. Build from the starter

Copy `assets/starter.html` to the user's folder. Never edit the original. Keep the scenes you need (each starts at `<!-- SCENE name`), delete the rest, and replace every example name, number, date and tag.

The starter already has arrow keys, `Esc` overview, `F` full screen, `N` speaker notes, `T` light or dark, slide numbers, a progress bar and reduced motion. Keep them. Put the talk track in the notes, not on the slide.

**Each colour has one meaning in the whole deck**

| Colour | Class | Means |
| :--- | :--- | :--- |
| Red | `cr` `lr` `red` | The pain, the cost, what is lost |
| Blue | `ca` `la` | The thing doing the work |
| Green | `cg` `lg` `grn` | The good state, live today, the person who gains |
| Dashed amber | `dash` `wrn` | Not built yet |
| Grey | `c` `l` `mut` | Neutral, the old way |

For brand colours, change the variables in `:root` and `[data-theme="dark"]`. Keep the meanings.

**Drawing rules**

- One scene per slide, and one thing in it that the eye lands on first.
- Labels of 1 to 4 words. A full sentence goes in the title or the notes.
- People, AI and comments always use the same symbols: `#p`, `#ai`, `#pin`.
- Draw with inline SVG. Set the `viewBox` width close to the real pixel width, so `font-size` is close to real pixels. Nothing under 18.
- Keep 14px or more between a label and any line, and 16px between text and the edge of its box.
- At most one moving element per slide (`.run`), and only where movement is the message.
- The `tlr` timeline line is set for four points. With another count, change `right` to `calc(100% / count - 24px)`.
- Never put `display` in the style of a `<section class="slide">`. It breaks the rule that hides the other slides.

**Honesty rules**

- A product that exists is shown as a real screenshot, never a drawn mock. Ask the user for it. Inline it as a data URI.
- Step heights in `stacking-up` show order only. Real amounts need a chart.
- Example rows say "example rows". Unbuilt parts carry the dashed amber tag.
- Never invent a number, a quote or a dated moment. Each one has its source in the notes. No source: leave it out and tell the user.

## Stage 5. Look at it

With Chrome, Chromium or Edge, screenshot the overview in both themes, then every slide, and look at each image. `#4` is slide 4.

```bash
chrome --headless=new --hide-scrollbars --virtual-time-budget=3000 --window-size=1920,1780 --screenshot=grid.png "file:///<deck>.html?grid&theme=dark"
chrome --headless=new --hide-scrollbars --virtual-time-budget=3000 --window-size=1280,720 --screenshot=s4.png "file:///<deck>.html?theme=light#4"
```

Check, all must hold:

- No text touches a line, a box edge or other text. No empty bottom third.
- With the title covered, each picture still hints at the message.
- No starter content is left. Search the file for `Ana`, `Ben`, `Cara`, `example number`, `goes here`, `Put the real` and `data-scene`.
- The file loads nothing from the network: no external font, script, style or image.
- The deck matches what the user chose in Stage 3. Name any slide that changed, and why.

No browser you can run: say that you did not check the slides by eye, and ask the user to open the overview with `Esc`.

Hand over the absolute path and the key map.

When the user asks to change one slide later, edit only that slide and look at it again. Leave the others as they are.
