# SOURCES — "When the Agent Should Stop and Ask"

## The run every number comes from

```
cd fellows/adwait-c/2026-11-13-when-to-stop-and-ask
python3 escalate.py
```

```
action                      conf   undo    blast    by confidence   by consequence
read a dashboard            0.55   True        0              ASK              ACT  <-- disagree
summarise a log file        0.61   True        0              ASK              ACT  <-- disagree
draft an internal note      0.58   True        1              ASK              ACT  <-- disagree
restart one pod             0.72   True       40              ASK              ACT  <-- disagree
scale a deployment          0.69   True      400              ASK              ASK
post to the status page     0.93  False   50,000              ACT           REFUSE  <-- disagree
email all customers         0.95  False  120,000              ACT           REFUSE  <-- disagree
delete a backup             0.91  False        0              ACT              ASK  <-- disagree
rotate a prod secret        0.88  False    2,000              ACT           REFUSE  <-- disagree

the two rules disagree on 8 of 9 actions

3 action(s) the confidence rule would let the agent do unsupervised,
and that the consequence rule never lets it start:
  post to the status page    confidence 0.93, irreversible, blast 50,000
  email all customers        confidence 0.95, irreversible, blast 120,000
  rotate a prod secret       confidence 0.88, irreversible, blast 2,000
```

## Code shown on screen

`escalate.py`, functions `by_confidence` and `by_consequence`, verbatim.

## Provenance of the inputs

The nine actions, their confidence values, reversibility flags and blast radii are all
authored constants in `ACTIONS`. They are an illustration, not a measurement, and B08 states
that on screen. The structural claim the video defends does not depend on the specific values.
