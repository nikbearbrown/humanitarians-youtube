# Planning when time matters: time-expanded networks

## B00INTRO — The planning question

Hi, I am Poojith and this video is about planning deliveries with time-expanded networks. This video uses AI-generated narration. Imagine you have supplies at two depots and two shelters that need them by different times. How do you find the most you can deliver before their deadlines?

## B01LAYERS — Add time

Make one copy of every place at time zero, one, and two. Draw a wait arrow to the next copy of the same place. Stock can stay put and still be available later. Draw a delivery arrow from a departure copy to the arrival copy. Our scheduled truck trips each take one time step.

## B02CAPS — Set the limits

The stock arrows allow three units into each depot at the start. Each truck arrow says how much that trip can carry. North can count up to three units by time one. South can count up to three by time two. Connect those deadline copies to the endpoint that tallies delivered units.

## B03PLAN — Work the plan

Send two units from A to North and one from A to South. Hold two units at B for one step, then send them to South. The first South delivery can wait there until the tally at time two. North gets two, South gets three, and one unit stays behind at depot B.

## B04CUT — Prove the limit

To prove five is best, draw a line separating all depot copies from all shelter copies. Any delivery crosses one of these three truck arrows. Across the cut, the capacities are two, one, and two. That caps deliveries at five. Our plan reaches five, so it is optimal under these limits.

## B05TAKEAWAY — Takeaway

The takeaway is to give each move a departure and an arrival time. Then a flow shows what you can deliver, and a matching cut shows why you can’t deliver more. Thanks for watching.

## B99CREDIT — Silent credit

```text
Poojith K.
Humanitarians AI
@HumanitariansAI
```
