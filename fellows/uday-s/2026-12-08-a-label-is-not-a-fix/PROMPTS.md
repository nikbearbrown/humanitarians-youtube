# PROMPTS — A Label Is Not A Fix

The two composer beats, verbatim as they appear on screen.

## B00 — cold open

```
claude "can an AI run on-call and resolve incidents automatically?"
```

Answered:
- 0.766 — at labelling a category, not fixing
- 39% — at naming the actual root cause
- and 25% of incidents were a category never seen

## B09 — your turn (the scaffolded task)

```
claude "of our last 10 incidents, how many had a cause this tool had seen before — and what did it do on the rest?"
```

With the discriminator on screen:
- **GOOD:** it said it did not know
- **BAD:** it produced a confident wrong cause
- the novel incident is the one you page for

## Why the task is shaped this way

The first half makes the base rate local. A vendor's accuracy figure is computed
on their distribution; what matters is yours, and the one number that predicts
how a history-based system will do on your incidents is how many of them have a
precedent. RCACopilot's own dataset says a quarter did not.

The second half is the discriminator this reel exists for. In the Roy et al.
evaluation the agent with the lowest hallucination rate — 4% against 40% — gets
there partly by answering less often, with 66% of its errors being "insufficient
evidence". So "it said it did not know" is the GOOD outcome, not a failure. A
viewer whose tool never says that has a tool whose silence they cannot buy.
