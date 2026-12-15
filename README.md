# deck-visuals

**Slides that show the idea, not a wall of text.**

A free skill for Claude and Codex. Your AI suggests a picture, a real screen, a chart or plain text for every slide, asks you once, then builds the deck as one HTML file you present from a browser.

[![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](LICENSE)
[![Version 1.0.0](https://img.shields.io/badge/version-1.0.0-green.svg)](CHANGELOG.md)

![Animated. On the left, the headline "Slides that show the idea, not a wall of text". On the right, a terminal types "Make a deck to pitch the new onboarding flow.", then writes one takeaway per slide, suggests picture, screen, chart or text for each, asks one question and builds from 14 ready scenes. A card lands: deck ready for your review, with one HTML file that presents from a browser, pictures where they help and text where words matter, and one slide flagged because it needs a real screenshot.](docs/hero.gif)

**[Install it](#install)** in one line.

## Sound familiar?

- You ask AI for a deck. You get twelve slides with a title and five bullets each.
- You present, and the room reads ahead while you are still on bullet two.
- You say "make it more visual". Now there is an icon next to every bullet.
- You say it again. Now the price table is a picture, and nobody can read the prices.

![Animated before and after. Before: six cards pile up about a typical AI-made deck. Every slide is five bullets. People read ahead and stop listening. Icons decorate and say nothing. Red means bad on one slide and brand on the next. A feature that is not built looks finished. You say more visual and every slide gets a picture. A wipe turns the label to After: a terminal runs "Make this deck more visual." and five outcomes appear: each slide gets the treatment its message needs, you approve the plan before anything is built, each colour keeps one meaning, unbuilt parts carry a dashed tag, and decisions and exact values stay as text.](docs/before-after.gif)

<sub>Illustration of a typical AI-made deck.</sub>

## What you get

These are the 14 scenes in the starter, recorded from the real file. The names and numbers in them are examples.

![Animated tour of the starter deck, one slide at a time in the dark theme: three pictures of one problem, a loop with a cost, four steps stacking up, a flow with a return arrow, three rows compared, a screenshot frame with three numbers, three marked steps, a system diagram with commands, a hub between sources and people, a before and after network, people with dates and a question, a one-sentence statement, a table of three options, and three numbered points.](docs/scenes.gif)

- **11 visual or mixed scenes**: three pictures, loop, stacking up, flow, comparison, real screen, marked steps, system, hub, before and after, people with dates and the ask.
- **3 text scenes**: one statement, one table, separate points.
- **A deck engine**: arrow keys, `Esc` for the overview, `F` for full screen, `N` for speaker notes, `T` for light or dark.
- **One file.** No external fonts, scripts or images, so it works without Wi-Fi.

## Install

### Claude Code

```
/plugin marketplace add BrianArfi/deck-visuals
/plugin install deck-visuals@deck-visuals
```

### Codex

```bash
npx skills add BrianArfi/deck-visuals -g -a codex
```

Restart Codex if the skill does not show up in `/skills`.

### Claude on the web or desktop app

Download [`deck-visuals.zip`](https://github.com/BrianArfi/deck-visuals/releases/latest/download/deck-visuals.zip) and upload it at [claude.ai/customize/skills](https://claude.ai/customize/skills).

### By hand

Copy the folder `skills/deck-visuals` to `~/.claude/skills/` for Claude Code, or to `~/.agents/skills/` for Codex.

## Use it

Ask in your own words, in any language:

> Make a deck to pitch the new onboarding flow to our leadership team.

> Make this deck more visual: ./quarterly-review.html

To call it by name: `/deck-visuals:deck-visuals` with the Claude Code plugin, `/deck-visuals` if you copied the folder, `$deck-visuals` in Codex.

## How it works

![Animated diagram of four steps, left to right. 1, write the titles: one takeaway per slide, and the titles alone tell the story. 2, suggest: picture, real screen, chart or text, with a reason for each slide. 3, highlighted, you choose once: as suggested, more visual or more text, plus up to three toss-up slides. 4, build and look: copy scenes from starter.html, screenshot every slide, light and dark. Below, a loop line: want a slide changed? Say which one, and only that slide is redrawn.](docs/how-it-works.gif)

1. **It writes the titles first.** Each one states a takeaway. Read in order, they tell the whole story.
2. **It suggests a treatment per slide**, with the reason. If a picture would only decorate, it suggests text.
3. **You choose once**: as suggested, more visual, or more text. Slides that could go either way come with a small sketch of both.
4. **It builds and looks.** It copies scenes from the starter, then screenshots the slides and checks them when it can run a browser.

It also keeps the deck honest. Real products are shown as real screenshots, parts that are not built carry a dashed tag, and a number without a source is left out.

## Good to know

- It makes HTML decks. It does not make PowerPoint or Google Slides files.
- For a PDF, take screenshots of the slides. There is no print layout yet.
- Chrome, Chromium or Edge is needed only for the screenshot check.

## Files

| File | What it is |
| :--- | :--- |
| [`SKILL.md`](skills/deck-visuals/SKILL.md) | The steps and rules your AI follows |
| [`starter.html`](skills/deck-visuals/assets/starter.html) | The deck engine and the 14 scenes. Download it and press `Esc` to see them all |
| [`CHANGELOG.md`](CHANGELOG.md) | What changed |

## Licence

Apache-2.0. See [LICENSE](LICENSE) and [NOTICE](NOTICE). Made by [Brian Arfi](https://brianarfi.com/skills). The animations in this README are made with [animated-readme](https://github.com/BrianArfi/animated-readme).
