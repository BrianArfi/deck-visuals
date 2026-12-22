# Scenes

Made from `assets/scenes.json` by `deck.py scenes --write`. Do not edit by hand.

**Header keys:** `title` name of the deck. `author` who presents. `style` clean. `theme` light (default) or dark. `accent` #hex colour that replaces the blue. `logo` path of an SVG or PNG logo. `footer` small text on every slide. `lang` language code, ar and he turn the deck right to left. `minutes` planned talk length.

**Every block:** `tag:` small label above the title. `source:` where the facts come from, small at the bottom. `reveal:` yes: items enter one after the other. `time:` seconds for this slide.

**Every item:** `tone=` bad (pain, cost), accent (does the work), good (live today), planned (not built yet), mute (old way).

### @title
the first slide. `by:` speaker, team or date line. `art:` one illustration at the side, see art values.

```
# Relay: hand over a shift in 90 seconds
@title
by: Operations, January
art: icon:mic
One spoken minute becomes a list with owners.
```

### @pictures
2 to 4 things side by side, each with an illustration. `-` 2 to 4 label | detail. `art=` icon:NAME, clock:25 min, dots:9/61, crowd:7, bubble:text, list:3/6, bar:76%, number:61, doc, phone, window, voice. `icon=` short for art=icon:NAME.

```
- Voice note | the story, spoken | art=voice
- Paper sheet | a second place to look | icon=doc
- 25 minutes | to find what is open | art="clock:25 min" tone=bad
```

### @loop
a cost or habit that repeats. `-` 3 to 6 one step of the circle. `number:` big number on the right. `label:` what the number counts. `detail:` one line under the label. `tone:` colour of the circle, default bad. `icon=` a name from the icon list.

```
- Shift ends
- Note and paper
- Issue missed | | tone=bad
- Dock stops | | tone=bad
number: 42
label: handovers every day
```

### @flow
steps that lead to each other. `-` 2 to 6 step | detail. `+` 0 to 6 status chip under the flow: label | detail. `back:` text on a return arrow from the last step to the first. `icon=` a name from the icon list. `art=` icon:NAME or number:12.

```
- Talk | 90 seconds | icon=mic
- List | owner and deadline | icon=list-checks
- Confirm | on the phone | icon=check tone=good
+ Maintenance link | tone=planned
```

### @compare
options against each other. `-` 2 to 4 row name | cell | cell. `columns:` 2 to 4 column names split by | (required). `pick:` the column to mark green, default the last, none for no mark.

```
columns: Paper | Task app | Relay
- Price per user | Free | $9 | $4
- Used on the floor | Yes | No | Yes
```

### @before-after
what changes. `-` 1 to 7 before: a line, or a person when kind: network. `+` 1 to 6 after: a line, or the one hub when kind: network. `kind:` list (default) or network. `before:` heading of the left side. `after:` heading of the right side. `icon=` a name from the icon list.

```
before: Today
after: With Relay
- Listen to a voice note
- Read a paper sheet
+ Read one list
+ Confirm each issue
```

### @screen
the real product. `-` 0 to 4 fact beside the screen: label | detail. `![alt](file)`. `frame:` phone or browser, default by the shape of the picture. `value=` big number for the fact. `mark=` red box "x y w h" in percent of the picture.

```
![The confirm screen on a phone](confirm.png)
- Each issue has an owner | and a deadline | mark="6 20 88 14"
- From 25 to 6 | minutes of reading | value=6
```

### @people
who does what, when, and the ask. `-` 1 to 6 name | role. `+` 0 to 6 date | what happens. `ask:` the one thing you want, in a bar at the bottom. `icon=` a name from the icon list instead of initials.

```
- Dewi | owns the pilot
- Marcus | sets up phones
+ 6 Jan | Start
+ 2 Feb | Decide
ask: Approve the pilot today
```

### @statement
one sentence that must land. `number:` big number beside the sentence. `label:` what the number counts. `tone:` colour of the number.

```
# The night shift counted 1,100 pallets twice
@statement
One note about a damaged rack was not passed on.
```

### @points
a few separate facts, when no drawing fits. `-` 2 to 6 label | detail. `icon=` a name from the icon list.

```
- Runs on the phones they have | nothing to buy | icon=phone
- Audio is deleted | after 24 hours | icon=lock
```
