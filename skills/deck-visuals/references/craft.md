# From a document to a good deck

Read this when the source is long, or the first build reads like a report cut into pages.

## Find the story

Ask who is in the room and what they should do after the talk. Write one title per slide before anything else. A title is a sentence with a takeaway: "Payments are ready for launch", not "Payments status". Read only the titles, in order: they must tell the whole story.

For a deck that proposes something: problem, impact, why now, solution, why this one, what it looks like, end result, next step. The last slide asks one question that takes a yes or a no.

One idea per slide. Two ideas in a title means two slides.

## How many slides

About one slide per minute of talk, fewer when a slide has numbers people will discuss. 5 minutes: 4 to 6. 15 minutes: 8 to 12. 45 minutes: 18 to 25, with an `@agenda` between parts. Set `minutes:` in the header, and `time:` on slides that need more. Put extra material after `@end` as backup slides.

## Pick the scene

Ask: what does the audience have to see to believe this title?

| The title is about | Scene |
|---|---|
| One problem seen in separate moments | `@pictures` |
| A cost or habit that repeats | `@loop` |
| A load that grows | `@stack` |
| How something works | `@flow`, `@system`, `@code` |
| Ours against other choices | `@compare` |
| Many sources, one place, many users | `@hub` |
| Today and after | `@before-after` |
| Proof that it exists | `@screen`, with `mark=` on what to look at |
| Amounts, trends, parts, drop-off | `@bars`, `@lines`, `@share`, `@funnel` |
| Who, when, the ask | `@people`, `@timeline`, `@plan` |
| Choosing on two axes | `@matrix` |
| Words that must be exact | `@statement`, `@quote`, `@table` |

Choose text when a picture would only decorate. Test: cover the labels. If the shape still says something (a loop, a gap, a crowd, a before and after), draw it. If it is boxes around sentences, use `@points` or `@table`.

Do not use the same scene on three slides in a row. Do not bend the message to fit a scene.

## Words and notes

Labels of 1 to 4 words. A full sentence goes in the title or in a `> ` note. Notes hold what you say: the story, the caveat, the answer to the likely question. `deck.py notes` turns them into a script.

Give each colour one meaning with `tone=`: bad is the pain, accent does the work, good is the gain, planned is not built yet, mute is the old way.

## When no scene fits

Use `@custom` with a ``` block that holds your own SVG or HTML (see `deck.py scenes custom`).

- One thing the eye lands on first.
- Set the `viewBox` width near 1100, so `font-size` is near real pixels. Nothing under 18.
- At least 14px between a label and a line, 16px between text and the edge of its box.
- Use the CSS variables of the deck for colour, so light, dark and styles keep working.
- Move one thing at most, and only when movement is the message.

## Avoid

- A slide of bullets that you also read aloud.
- Icons that only decorate.
- Red for "our brand" on one slide and "the problem" on the next.
- A drawn mock of a product that exists. Ask for a screenshot.
- A number without a source, or a plan drawn as done.
