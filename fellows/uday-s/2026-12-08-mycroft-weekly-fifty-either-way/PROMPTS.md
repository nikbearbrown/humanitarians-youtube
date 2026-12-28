# PROMPTS — Fifty Either Way

The three composer beats, verbatim as they appear on screen.

## B00 — cold open

```
claude "run the original's code nodes over my fixtures — what does it do when a source is missing?"
```

Answered:
- a subreddit with 0 posts scores 50
- a subreddit measured at 50 scores 50
- and the output cannot tell you which

## B03 — the week's ask

```
claude "record what the original does on invented data — do not assume, and do not edit it"
```

Answered:
- run its five deterministic nodes unchanged
- over a clean set and a defective set
- write down what it does, not what it should

## B10 — your turn (the scaffolded task)

```
claude "what does this metric display when its source returns nothing at all?"
```

With the discriminator on screen:
- **GOOD:** null, an error, or a visible gap
- **BAD:** a plausible middle number
- a default in range is indistinguishable

## Why the task is shaped this way

It is answerable in minutes against any dashboard, and the failure mode it
looks for is the one this episode found: a fallback that is inside the valid
range of the thing it replaces.

The discriminator is the whole lesson. `null` is honest and an error is honest,
because neither can be mistaken for a reading. A plausible middle value is the
dangerous one — and 50, on a 0–100 anxiety scale, is as plausible as a value
gets. A viewer who finds one has a number that cannot tell them it is broken.
