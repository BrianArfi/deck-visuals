# Styles

Pick with `style: name` in the header, or `deck.py new --style name`. Every style has light and dark (`theme:`, or key `T`).

| style | use it for |
|---|---|
| `clean` | the default: any work meeting |
| `ink` | reviews and reports that read like a printed journal |
| `bold` | a talk on a stage or a weak projector |
| `soft` | workshops, team and people topics |
| `terminal` | engineering talks. Dark unless the header says `theme: light` |
| `blueprint` | architecture, plans, how a system is built |

Colours keep one meaning in every style: red pain, accent does the work, green good, dashed amber not built yet, grey neutral.

## Make it yours (header lines)

- `accent: #7a3ff2` replaces the accent. The check warns when text becomes hard to read.
- `logo: logo.svg` puts an SVG or PNG logo at the bottom of each slide. The path is relative to the deck file.
- `footer: Team name` puts small text at the bottom of each slide.
