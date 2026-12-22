---
title: Booking app, week 12
minutes: 6
words: planned=planned
---
# Online booking is live in two of five clinics
@title
tag: Status update, sample data
by: Booking team, week 12
art: icon:calendar
Two clinics live, one blocked, two planned.
> Everything here is made up, for the example.

# Phone calls fell from 180 to 95 a day in the live clinics
@numbers
- Calls to the front desk | per day, two clinics | from=180 to=95 good=down
- Bookings made online | share of all bookings | from=0% to=46% good=up
source: sample data for this example

# Clinic 2 passed Clinic 1 in its second week
@lines
x: Week 9 | Week 10 | Week 11 | Week 12
unit: %
- Clinic 1 | 12 27 35 41
- Clinic 2 | 0 8 33 52
source: sample data for this example

# Clinic 3 waits for one thing, the payment contract
@flow
- Setup | rooms and hours loaded | icon=check tone=good
- Staff | trained on 4 March | icon=users tone=good
- Payments | contract not signed | icon=lock tone=bad
- Live | planned for April | icon=calendar tone=planned
source: booking team

# The last two clinics go live in May
@timeline
- 3 Mar | Clinic 1 live
- 10 Mar | Clinic 2 live
- 14 Apr | Clinic 3 live
- 5 May | Clinics 4 and 5
now: 10 Mar
source: rollout plan

# Sign the payment contract by 28 March to keep April
@people
- Nadia | owns the contract
- Tomas | trains Clinic 3
+ 28 Mar | Contract signed
+ 14 Apr | Clinic 3 live
ask: Sign by 28 March
source: rollout plan
