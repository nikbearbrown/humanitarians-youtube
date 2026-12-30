# PROMPTS — Post For Post

The three composer beats, verbatim as they appear on screen.

## B00 — cold open

```
claude "port the original's cleaning nodes — and prove the output matches"
```

Answered:
- 24 of 24 and 10 of 10, in order
- every field the original emits
- with a hashed reference to re-prove it

## B03 — the week's ask

```
claude "port nodes 1A and 1B faithfully — reproduce what they do, and report it too"
```

Answered:
- same posts, same order, same fields
- flag what the original does silently
- and hash the reference it is checked against

## B10 — your turn (the scaffolded task)

```
claude "capture what the old implementation outputs on fixed inputs, and hash the inputs"
```

With the discriminator on screen:
- **GOOD:** a recorded output you can diff against
- **BAD:** "it looked the same when I tried it"
- hash the inputs, or the baseline drifts

## Why the task is shaped this way

It is the cheap half of this week's work, and the half most rewrites skip.

Recording the old implementation's output on fixed inputs costs an afternoon and
turns "does the rewrite match?" from an opinion into a diff. Hashing the inputs
costs minutes and closes the gap that opinion leaves open: a baseline nobody
hashed will quietly drift when someone edits a fixture or the original, and the
parity check will keep passing against the wrong thing.

That is why this commit's reference records the SHA-256 of the workflow and of
every fixture, and why the self-test insists the workflow hash still equals the
one step 1 recorded weeks earlier.
