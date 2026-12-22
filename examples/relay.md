---
title: Relay pilot
minutes: 12
---
# Hand over a shift in 90 seconds
@title
tag: Relay pilot
by: Operations review, warehouse group
art: icon:mic
One spoken minute becomes a list with owners.
> Goal today: a yes to a four week pilot in two sites. Source: operations team.

# The same handover risk returns 42 times a day
@loop
- Shift ends | | icon=clock
- Note and paper | | icon=doc
- Issue missed | | tone=bad
- Dock stops | | tone=bad
number: 61
label: open issues missed in October
detail: 9 of them stopped a dock, about $1,800 each
source: operations team, October
> 14 warehouses, 3 shifts a day, 42 handovers a day.

# Today the next lead spends 25 minutes searching
@pictures
- Voice note | in a chat app | art=voice
- Paper sheet | a second place to look | art=doc
- 25 minutes | to find what is open | art="clock:25 min" tone=bad
source: operations team

# One note got lost and 1,100 pallets were counted twice
@statement
number: 1,100
label: pallets counted again
The note about a damaged rack was not passed on. Site 4, night shift, 12 October.
source: operations team
> Pause here before showing the fix.

# Relay turns 90 seconds of talk into owned actions
@flow
- Talk | 90 seconds, outgoing lead | icon=mic
- List | owner and deadline | icon=list-checks
- Confirm | incoming lead, on a phone | icon=check tone=good
back: next shift
+ Daily summary | tone=good
+ Maintenance link | tone=planned
source: what Relay does today

# The incoming lead confirms each issue on a phone
@screen
![The list of open issues with owners and a confirm button](confirm.png)
- Owner and deadline | on each issue | mark="3 13.6 94 13.6"
- One tap confirms | on the phones they have | mark="3 71.6 94 8.4"
- Audio is deleted | after 24 hours
source: mock screen, made for this deck

# At Site 4 missed issues fell from 7 to 1 a week
@compare
columns: Before | With Relay
pick: With Relay
- Time to read | 25 min | 6 min
- Missed issues a week | 7 | 1
source: two week test, 84 handovers

# Relay costs less than a single dock stop
@compare
columns: Paper | Task app | Relay
- Price per user | Free | $9 | $4
- Used on the floor | Yes | No | Yes
- Issues with an owner | No | If typed | Yes
source: operations team

# Approve a four week pilot in two sites today
@people
- Dewi | operations, owns the pilot
- Marcus | IT, sets up phones
- Lena | leads Site 9
+ 6 Jan | Start at Site 4 and Site 9
+ 2 Feb | Review: under 2 missed a week
ask: Approve the pilot, 12 leads, $48 a month
source: operations team
