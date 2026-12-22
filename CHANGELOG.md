# Changelog

## [2.0.0] - 2026-12-22

### Added
- You write a short text file (`deck.md`) and `deck.py build` makes one self-contained HTML deck, checks it in light and dark, and writes one contact sheet.
- 32 scenes and six styles (`clean`, `ink`, `bold`, `soft`, `terminal`, `blueprint`), each in light and dark.
- Built-in words for 16 languages; Arabic and Hebrew decks run right to left.
- A check that answers in text, with the line to fix.
- Nothing you write can vanish: a field too many, an indented line, a plain line, a picture or a code block under a scene that does not draw it is refused, with the scenes that do.
- A scene name from another tool gets the right one as the suggestion: `@cards` leads to `points`, `@stats` to `numbers`, `@cta` to `end`.
- An attribute is read wherever it is clear: before the words (`- 40% | value=40 | of people`) or with spaces and no quotes (`via=sends data`).
- Exports: `png`, `pdf`, `pptx` (pictures with notes), `notes`.
- Presenter window on `P`, with a timer and the next slide. Its words are English or Indonesian, after `lang:`.
- Commands `new`, `scenes`, `unpack`.
- `references/craft.md` and three example decks in `examples/`.

### Changed
- The agent no longer copies and edits `assets/starter.html`. The file is removed. Write `deck.md` instead, then run `python SKILL_DIR/scripts/deck.py build deck.md`.
- A deck made with 1.0 is a plain HTML file and still opens and presents as before. To restyle it, ask the agent to rewrite it as `deck.md`.
- To change a slide: edit its lines in `deck.md` and build again, not the HTML.
- Needs Python 3.9 or newer. The check and the exports also need Chrome or Edge.

### Fixed
- In the overview, text in drawings could be drawn outside its box.
- A long word could leave its box, because text was placed by hand. The browser now measures it.
- The agent had to look at screenshots of every slide. It now looks at one contact sheet.

## [1.0.0] - 2026-12-15

### Added
- The `deck-visuals` skill: writes the slide titles first, suggests a picture, real screen, chart or text for each slide, asks once, builds, then looks at every slide.
- `starter.html`: a keyboard-driven deck engine with 14 scenes to copy, 11 visual or mixed and 3 text, in light and dark.
- Install as a Claude Code plugin, as a Codex skill, or as a ZIP for Claude on the web.
