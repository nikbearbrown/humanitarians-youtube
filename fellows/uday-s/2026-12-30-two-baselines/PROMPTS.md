# PROMPTS — Two Baselines

The two composer beats, verbatim as they appear on screen.

## B00 — cold open

```
claude "what does machine learning actually add to per-title video encoding?"
```

Answered:
- vs a one-size-fits-all ladder: a 5.58% gain
- vs exhaustive encoding: a 2.54% loss
- same method, same table, both true

## B10 — your turn (the scaffolded task)

```
claude "this optimisation claims X% — against the old method, or against the optimum?"
```

With the discriminator on screen:
- **GOOD:** both numbers, and the quality metric
- **BAD:** one number, no baseline named
- the same method can win and lose at once

## Why the task is shaped this way

This episode's whole result is a single row of a single table that reads two
opposite ways. Against the static ladder the model gains 5.58% on VMAF; against
exhaustive encoding it loses 2.54%. Neither number is wrong and neither is the
whole picture, and a vendor quoting either one alone is telling the truth
selectively.

So the question to carry away is not "is this number real" — usually it is — but
"what is it a percentage against". Two baselines are almost always available for
any optimisation: the thing it replaced, and the best achievable result. The
first produces the marketing figure. The second produces the engineering one.

The quality metric belongs in the same question, because "30% smaller" without
"at the same measured quality" is not a claim about compression at all.
