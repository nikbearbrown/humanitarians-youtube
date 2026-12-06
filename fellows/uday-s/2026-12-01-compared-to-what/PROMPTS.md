# PROMPTS — Compared To What?

The two composer beats, verbatim as they appear on screen.

## B00 — cold open

```
claude "how well does AI actually predict wildfire spread?"
```

Answered:
- the public benchmark's best model: 28.4% AUC-PR
- an operational model, default settings: F1 0.259
- its best score needs tomorrow's wind

## B09 — your turn (the scaffolded task)

```
claude "this wildfire model reports a score — compared to what baseline, and was it available at forecast time?"
```

With the discriminator on screen:
- **GOOD:** persistence, or a named simple model
- **BAD:** no baseline, or itself with hindsight
- then ask if you'd have had it on the day

## Why the task is shaped this way

The two halves are the reel's two findings in miniature.

The first half — *compared to what* — is answerable from almost any paper's
results table, and it is how you discover that a benchmark's best model beats
"tomorrow looks like today" by seventeen points of AUC-PR and still scores 28.4.

The second half is the one that changes a decision. A score computed by choosing
the best of 204 candidate perimeters against the perimeter that actually
happened is an upper bound, not a forecast, and the paper that reports 0.539
says so in those words. A viewer who asks whether a baseline was available at
forecast time will catch that class of number everywhere, not just in wildfire
work.
