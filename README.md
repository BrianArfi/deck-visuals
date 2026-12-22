# deck-visuals

**Slides that show the idea, not a wall of text.**

For people who have to present something and get twelve slides of bullets back when they ask their AI for a deck.

[![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](LICENSE)
[![Version 2.0.0](https://img.shields.io/badge/version-2.0.0-green.svg)](CHANGELOG.md)
[![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-blue.svg)](#60-second-start)

![On the left, a short text file: a title, a scene name such as @loop or @flow, and a few lines of items. On the right, the real slide each block becomes: a loop of steps with a big number, a chain of three steps with a return arrow, and a comparison table with one column picked.](docs/hero.gif)

## Sound familiar?

- You ask AI for a deck. You get twelve slides with a title and five bullets each.
- You present, and the room reads ahead while you are still on bullet two.
- You say "make it more visual". Now there is an icon next to every bullet.
- You say it again. Now the price table is a picture, and nobody can read the prices.

**deck-visuals has your AI write one short text file, and builds from it a deck where ideas are drawn and exact words stay text.** The result is one HTML file that you present from a browser.

## Install

<!-- install:start -->
```text
Claude Code                   claude plugin install deck-visuals --marketplace BrianArfi/deck-visuals
Codex, Cursor and 40+ agents  npx skills add BrianArfi/deck-visuals
claude.ai                     download deck-visuals.zip from https://github.com/BrianArfi/deck-visuals/releases/latest and upload it at claude.ai/customize/skills
```
<!-- install:end -->

By hand: copy the folder `skills/deck-visuals` to the skills folder of your agent. It needs Python 3.9 or newer. The layout check and the exports also need Chrome or Edge.

Then say:

- "Make slides to pitch a four week pilot to the operations lead. Facts are in notes.md."
- "This deck has too much text. Turn quarterly-review.md into something more visual."
- "Export the deck as a PowerPoint."

## 60 second start

No account and no packages. Build one of the example decks:

```bash
git clone https://github.com/BrianArfi/deck-visuals
cd deck-visuals
python skills/deck-visuals/scripts/deck.py build examples/relay.md --open
```

It writes `examples/relay.html`, checks every slide in light and dark, writes one picture with all slides on it, and opens the deck. To start your own: `deck.py new --for pitch`, then edit `deck.md`.

A slide in the text file is a title, a scene and a few lines:

```text
# Relay turns 90 seconds of talk into owned actions
@flow
- Talk | 90 seconds, outgoing lead | icon=mic
- List | owner and deadline | icon=list-checks
- Confirm | incoming lead, on a phone | icon=check tone=good
back: next shift
```

## What you can make

Say the sentence to your agent. The right column names the scene it has for that job.

| Your situation | What to say | It draws |
| :-- | :-- | :-- |
| You ask for approval of a pilot | "Make a decision deck: approve a four week pilot." | `@loop` for the cost, `@people` for who does what by when |
| A weekly or monthly status | "Turn this status note into five slides." | `@numbers`, `@lines`, `@timeline` |
| Two or three options | "Compare the three options and mark our pick." | `@compare` |
| A new process for a team | "Teach the warehouse team the new handover, 15 minutes." | `@flow`, `@steps`, `@before-after` |
| A product demo | "Show these screenshots and point at what matters." | `@screen` with a red box on the part |
| An architecture review | "Explain how the order system fits together." | `@system`, `@layers`, `@hub` |
| Numbers that must stay exact | "Keep the price table readable." | `@table` |
| A talk in another language | "Bikin slide ngajar serah terima shift, bahasa Indonesia." | the same scenes, with the built-in words in Indonesian |
| A client wants PowerPoint | "Export the deck as PowerPoint." | `deck.py pptx deck.html` |
| You lost the text of a finished deck | "Get the text back from deck.html." | `deck.py unpack deck.html` |

There are 32 scenes and 6 styles, each in light and dark. `deck.py scenes` lists the scenes, and [styles](skills/deck-visuals/references/styles.md) shows what each style is for. A deck can also use your accent colour, logo and footer.

![Eight real slides from the example decks, one after the other: a product screen with a marked spot, big numbers, a line chart in the blueprint style, a timeline in the terminal style, pictures in the soft style in Indonesian, a before and after, one sentence in the bold style, and the slide that asks for approval in the dark theme.](docs/tour.gif)

While you present: arrows to move, `Esc` for the overview, `F` for full screen, `N` for notes, `T` for light or dark, `P` for the presenter window with a timer and the next slide.

## Measured

The same one page brief, turned into nine slides by the same agent (Claude Sonnet 5.5 in Claude Code):

| | 1.0.0, one run | 2.0.0, two runs |
| :--- | :--- | :--- |
| Text the agent writes | 15,976 tokens | 2,923 and 3,071 tokens |
| Cost of the whole run | $0.44 | $0.12 and $0.14 |
| Time | 162 s | 79 and 81 s |

One brief on one busy computer, so your numbers will differ. [Repeat the run](evals/measured.md). The build itself, with the check in both themes and the contact sheet, takes 1.0 s for 7 slides on a quiet computer.

## How it works

1. **The titles come first.** Your agent writes one takeaway per slide. Read in order, they tell the story.
2. **One text file.** Each title gets a scene and its few lines, in `deck.md`.
3. **Build and check.** `deck.py build` makes the HTML and measures it in the browser. It lists what does not fit or cannot be read, with the line to fix.
4. **Change the text, not the HTML.** Edit the lines of one slide and build again.

## What it runs, sends and keeps

- **Runs:** Python scripts on your computer, standard library only. For the check and the exports, the Chrome or Edge that is already installed, without a window and with a throwaway profile. `--open` uses your default browser.
- **Sends:** nothing. No server, no telemetry, no downloads. A built deck loads nothing from the network, unless you write a web address into a `@custom` drawing yourself.
- **Keeps:** only the files it writes, by default next to your text file: the HTML, the contact sheet and your exports.
- **Note before you share:** the HTML holds your whole text file, speaker notes included. That is what `unpack` reads.

Details: [SECURITY.md](SECURITY.md).

## Limits

- **In the PowerPoint export every slide is one picture.** You cannot edit its text in PowerPoint. The speaker notes are real text. Motion is gone.
- It does not open or edit an existing `.pptx` or Google Slides file.
- The check finds layout and contrast problems. It does not check that your facts are right.
- You do not drag boxes around. A drawing that no scene covers needs `@custom`, your own SVG or HTML.
- It uses the fonts of the computer that shows the deck, so line breaks can differ on another computer.
- Built-in words come in 16 languages. The presenter window speaks English or Indonesian only.

## FAQ

**Do I need to code?**
No. You ask your agent in plain words, and you can edit the text file in any editor.

**Does it work without Wi-Fi?**
Yes. Pictures, icons and drawings are inside the one HTML file.

**And without Chrome or Edge?**
The deck is still built. The layout is not checked, the line says so, and the exports do not work.

**Can I use my own screenshots?**
Yes. Put the file next to the text and name it on a `@screen` slide. Web addresses are refused, because the deck must work offline.

**Can I get the PDF with my notes?**
Yes: `deck.py pdf deck.html --notes`. A note too long for its page is cut, and the command says which slide.

## Coming from 1.0

You no longer edit a starter HTML file: you write `deck.md`. Decks made with 1.0 still open and present. See the [CHANGELOG](CHANGELOG.md).

## Related skills

- [ai-prototype-kit](https://github.com/BrianArfi/ai-prototype-kit): describe screens in plain text, get a clickable prototype or a page to share
- [artifact-comments](https://github.com/BrianArfi/artifact-comments): pin comments to the exact spot on any HTML page
- [animated-readme](https://github.com/BrianArfi/animated-readme): a README people get in ten seconds, with GIFs rendered from HTML
- [gdoc-surgical](https://github.com/BrianArfi/gdoc-surgical): edit a live Google Doc without wiping other people's edits
- [voiceprint](https://github.com/BrianArfi/voiceprint): measure how you really write, hold every AI draft to it
- [id-voice-gate](https://github.com/BrianArfi/id-voice-gate): catch AI Indonesian that reads like a translation

All seven: https://github.com/BrianArfi/skills

## Licence

Apache-2.0. See [LICENSE](LICENSE) and [NOTICE](NOTICE). Icons: see [their licence](skills/deck-visuals/assets/icons-LICENSE.txt). Made by [Brian Arfi](https://brianarfi.com/skills). The animations in this README are made with [animated-readme](https://github.com/BrianArfi/animated-readme).
