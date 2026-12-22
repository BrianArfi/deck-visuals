# Scenes

Made from `assets/scenes.json` by `deck.py scenes --write`. Do not edit by hand.

**Header keys:** `type` deck (may be left out; ai-prototype-kit reads the same file). `title` name of the deck. `author` who presents. `style` clean (default), ink, bold, soft, terminal or blueprint. `theme` light (default) or dark. `accent` #hex colour that replaces the blue. `logo` path of an SVG or PNG logo. `footer` small text on every slide. `lang` language code (en id ms es pt fr de it nl tr ar he hi ja ko zh have built-in words); ar and he turn the deck right to left. `words` replace built-in words: before=Sebelum, after=Sesudah (also planned, lower, higher, step with {p}, week, now, na, notes, slide). `minutes` planned talk length.

**Every block:** `tag:` small label above the title. `source:` where the facts come from, small at the bottom. `reveal:` yes: items enter one after the other. `time:` seconds for this slide.

**Every item:** `tone=` bad (pain, cost), accent (does the work), good (live today), planned (not built yet), mute (old way).

### @title
the first slide. a plain line is the text under the title. `by:` speaker, team or date line. `art:` one illustration at the side, see art values.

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
one sentence that must land. a plain line is the text under the title. `number:` big number beside the sentence. `label:` what the number counts. `tone:` colour of the number.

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

### @numbers
1 to 4 big numbers, alone or as a change. `-` 1 to 4 label | detail. `value=` the number, like 61 or $4. `from=` the number before. `to=` the number after. `good=` down or up: which direction is good.

```
- Minutes to read a handover | at Site 4 | from=25 to=6 good=down
- Issues with an owner | two week test | from=40% to=96% good=up
```

### @bars
amounts against each other, to scale from zero. `-` 2 to 10 bar name | number. `unit:` printed with every number, like min or $. `mark:` name of the one bar that matters.

```
unit: min
mark: Relay
- Voice note | 25
- Paper sheet | 18
- Task app | 11
- Relay | 6
```

### @lines
how numbers move over time. `-` 1 to 4 series name | numbers split by spaces. `x:` 2 to 12 labels along the bottom, split by | (required). `unit:` printed with the numbers. `mark:` name of the series that matters, default the first.

```
x: Week 1 | Week 2 | Week 3 | Week 4
- Site 4 | 7 6 3 1
- Site 9 | 6 7 6 6
```

### @share
parts of one whole. `-` 2 to 6 part name | number | detail. `as:` bar (default) or dots, a grid of 100. `total:` what the parts must add up to, without it they are percent and add up to 100. `unit:` printed with every number. `mark:` name of the part that matters, default the first.

```
- Not passed on | 54 | said nowhere
- Passed on late | 31 | after the shift began
- Passed on in time | 15
```

### @steps
numbered steps to follow, each with a picture. `-` 2 to 6 step | detail. `icon=` a name from the icon list. `art=` see art values. `image=` a picture file.

```
- Say what is open | one minute, into the phone | icon=mic
- Check the list | fix a name or a date | icon=list-checks
- Confirm together | before leaving the floor | icon=check
```

### @timeline
dates in order, what is done and what is planned. `-` 3 to 7 date | what happens | detail. `now:` the date in the list that is today: earlier ones are done, later ones planned. Without it, tone=planned marks what is not done.

```
- 6 Jan | Start at Site 4 | 12 leads
- 20 Jan | Add Site 9
- 2 Feb | Review | under 2 missed a week
- 2 Mar | All sites
now: 20 Jan
```

### @plan
work in rows over weeks or months. `-` 2 to 7 row name | first-last column | detail. `over:` column names split by |, without it the columns are numbered. `unit:` name of the numbered columns, default week. `now:` column name or number that is today.

```
over: Jan | Feb | Mar | Apr
now: Feb
- Set up phones | 1
- Pilot at two sites | 1-2
- Review | 3 | go or stop
- Roll out | 3-4
```

### @table
several values for several rows, when the exact numbers matter. `-` 2 to 7 row name | cell | cell. `columns:` 2 to 6 column names split by |, the first one names the rows (required). `pick:` a column name or a row name to mark.

```
columns: Site | Handovers | Missed | Minutes
pick: Site 4
- Site 4 | 84 | 1 | 6
- Site 7 | 80 | 9 | 24
- Site 9 | 76 | 7 | 22
```

### @stack
a load that grows step by step, order only, not to scale. `-` 3 to 6 block | detail, the first one is at the bottom. `icon=` a name from the icon list, shown in place of the number.

```
- Run the shift | 8 hours on the floor
- Write the handover | from memory, at the end
- Chase open issues | by phone, after hours
- Cover a missing lead | twice a week | tone=bad
```

### @hub
many sources feed one thing that feeds a few outputs. `-` 1 to 6 source | detail. `+` 1 to 4 output | detail. `center:` the name of the thing in the middle (required). `rows:` up to 4 things it does, split by |. `icon=` a name from the icon list.

```
center: Relay
rows: Sorts by dock | Finds the owner | Keeps history
- Voice notes | from each lead | icon=mic
- Scanner alerts | from the dock
- Shift roster | from HR | icon=users
+ Handover list | at shift change | icon=list-checks
+ Weekly report | for the site manager
```

### @system
parts joined by arrows, with an optional terminal panel (a ``` block, at most 7 lines). `-` 2 to 5 part | detail. `icon=` a name from the icon list. `via=` a short word on the arrow to the next part.

~~~
- Phone | records 60 s | icon=mic via=audio
- Relay server | makes the list | icon=list-checks via=list
- Lead tablet | confirms it | icon=check
```terminal
relay send --site 4 --shift night
7 issues, 6 with an owner
```
~~~

### @matrix
points placed on two axes, one of them marked. `-` 3 to 8 point | detail. `across:` the two ends of the horizontal axis: left | right (required). `up:` the two ends of the vertical axis: low | high (required). `mark:` the name of the point to mark. `x=` 0 to 100, left to right. `y=` 0 to 100, low to high.

```
across: Easy to fix | Hard to fix
up: Rare | Every shift
mark: Lost handover
- Lost handover | x=25 y=85
- Flat battery | x=20 y=45
- Damaged rack | x=75 y=30
- Wrong count | x=65 y=70
```

### @funnel
how many are left after each stage, bars to scale. `-` 2 to 6 stage | count | detail. `unit:` printed with every count.

```
- Issues seen | 120 | on the floor
- Said at handover | 66
- Given an owner | 41
- Closed in a day | 18
```

### @layers
layers on top of each other, the first one on top. `-` 2 to 6 layer | detail. `mark:` the name of the layer to mark. `icon=` a name from the icon list.

```
mark: Relay
- Site manager | reads the weekly report
- Relay | keeps issues and owners
- Scanners and phones | send what happens
```

### @tree
who or what belongs under what: indent items by two spaces, up to 3 levels and 12 nodes. `-` 1 to 12 node | detail.

```
- Site 4 | 12 leads
  - Inbound | docks 1 to 3
    - Unloading
    - Checking
  - Outbound | docks 4 to 6
    - Picking
    - Loading
```

### @quote
one sentence somebody said, the # title is the quote. `by:` who said it (required). `role:` their job.

```
by: Dewi Lestari
role: shift lead, Site 4
```

### @agenda
the parts of the talk, and where we are now. `-` 2 to 7 part | detail. `now:` the name of the current part, earlier ones get a tick.

```
now: The pilot
- The problem | 5 min
- How Relay works | 10 min
- The pilot | 8 min
- Decision | 5 min
```

### @image
one picture over the whole slide with the title on it. `![alt](file)`. a plain line is the text under the title.

```
![A shift lead at dock 3](dock.jpg)
Dock 3 at shift change
```

### @split
a few words on one side, a picture or drawing on the other. `-` 0 to 4 point | detail. a plain line is the text under the title. `art:` see art values, when there is no image. `icon=` a name from the icon list.

```
art: clock:25 min
- One lead reads for 25 minutes | every shift
- Two docks wait | until the reading ends
- Nobody owns the list
```

### @code
a few lines of code or a terminal, with the lines that matter lit. ``` block. `lines:` lines to light, like 2-4 or 2,5-7; the others dim.

~~~
lines: 2-3
```python
def handover(notes):
    issues = [n for n in notes if n.open]
    return sorted(issues, key=lambda n: n.owner or "")
```
~~~

### @end
the last slide: what you ask for, how to reach you, a QR code. `-` 0 to 4 contact line | detail. a plain line is the text under the title. `qr:` a link drawn as a QR code, at most 213 bytes. `icon=` a name from the icon list.

```
- Join the pilot | two docks, four weeks | icon=check
- hello@example.com | replies in one day
qr: https://example.com/pilot
```

### @custom
your own SVG or HTML for the one drawing no other scene covers. ``` block.

~~~
```svg
<svg viewBox="0 0 1000 400">
  <circle cx="300" cy="200" r="150" fill="none" stroke="var(--mute)" stroke-width="6"/>
  <circle cx="700" cy="200" r="150" fill="none" stroke="var(--accent)" stroke-width="6"/>
  <text x="300" y="210" text-anchor="middle" font-size="34">Day shift</text>
  <text x="700" y="210" text-anchor="middle" font-size="34">Night shift</text>
</svg>
```
~~~
