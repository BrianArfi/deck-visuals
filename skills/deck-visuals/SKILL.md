---
name: deck-visuals
description: Build a self-contained HTML slide deck from a short text file, with ideas drawn as pictures and exact words kept as text, then check it. Exports PNG, PDF and PowerPoint. Use when asked to make slides, a deck, a presentation or a pitch, or "too much text", "more visual". Not for editing an existing .pptx or Google Slides file.
license: Apache-2.0
---

# deck-visuals

Write one text file, get one HTML deck. `SKILL_DIR` is the folder that holds this SKILL.md.

## Fast path

1. Read the source. Write the titles first, one sentence each. Read in order, they tell the whole story.
2. Pick one scene per title from the list below.
3. Write the whole `deck.md` in one go, in the audience's language.
4. `python SKILL_DIR/scripts/deck.py build deck.md`
5. Fix the lines it lists, in `deck.md`. Build again until `check: clean`.
6. Look at the contact sheet it names, once.
7. Hand over the path of the HTML and the keys: arrows, `Esc` overview, `F` full screen, `N` notes, `T` light or dark, `P` presenter window.

Ask one question only if the person did not say "just build it" and something is a real toss-up: how visual, or two good scenes for one slide. Recommend one.

## The text

A header, then one `# Title` per slide: `@scene`, items `- label | detail | key=value`, `key: value` lines, `> ` speaker notes.

```
---
title: Relay pilot
lang: en
---
# Hand over a shift in 90 seconds
@title
by: Operations
art: icon:mic

# The next lead spends 25 minutes searching
@pictures
- Voice note | in a chat app | art=voice
- Paper sheet | a second place | art=doc
- 25 minutes | to find the work | art="clock:25 min" tone=bad
source: operations team

# Relay turns talk into owned actions
@flow
- Talk | 90 seconds | icon=mic
- List | owner and deadline | icon=list-checks
- Confirm | next lead | icon=check tone=good
> Say who does each step.

# We ask for a four week pilot
@people
- Dewi | owns the pilot
+ 6 Jan | start
ask: Approve the pilot today
```

Header: `title author lang theme: dark style accent logo footer minutes`.
`tone=` bad, accent, good, planned (not built), mute.

| Scene | For |
|---|---|
| `@title` | first slide: `by:`, `art:` |
| `@pictures` | 2 to 4 things side by side, `art=` |
| `@loop` | a cost that repeats, `number:` `label:` |
| `@flow` | steps in a chain, `back:`, `+` status |
| `@compare` | options, `columns:` `pick:` |
| `@before-after` | `-` before, `+` after |
| `@screen` | real screenshot `![alt](file)`, `mark=` |
| `@numbers` | 1 to 4 big numbers, `value=` or `from= to=` |
| `@bars` | amounts, `- name \| number`, `unit:` |
| `@timeline` | `- date \| what`, `now:` |
| `@table` | exact values, `columns:` |
| `@statement` | one sentence, `number:` |
| `@points` | separate facts, when no drawing fits |
| `@end` | `- the ask \| detail`, `- contact`, `qr:` |

18 more (chart, plan, system, matrix, funnel, tree, quote, agenda, image, code, custom...): `deck.py scenes`. Fields: `deck.py scenes <name>`. Do not read the references first.

## Other jobs

Run as `python SKILL_DIR/scripts/deck.py ...`

| Job | Command |
|---|---|
| Start from a story | `new --for pitch` (update, teaching, decision) |
| Change a style | header `style:` ink, bold, soft, terminal, blueprint |
| PDF, PowerPoint, pictures | `pdf deck.html`, `pptx deck.html`, `png deck.html` |
| Speaker script | `notes deck.html` |
| Check again | `check deck.html` |
| Lost the text | `unpack deck.html` |

Exit codes: 0 done, 1 problems found, 2 bad input, 3 no browser. No browser: say you did not check by eye.

## Never

- A later change: edit that slide's lines in `deck.md` and build again. Never open or edit the HTML.
- Never invent a number, quote or date. Put `source:` on it, or leave it out and say so.
- Charts are to scale from zero. `@stack` shows order only.
- Not built yet: `tone=planned`. Sample data says it is sample data.
- A product that exists is a real screenshot (ask for it), not a drawn one.

## Read only when needed

- `references/craft.md`: turning a long document into a deck, slide count, notes, custom drawings.
- `references/scenes.md`: every field of every scene.
- `references/styles.md`: styles and brand colours.
