# PROMPTS — It Arrives Still Wrong

The three composer beats, verbatim as they appear on screen.

## B00 — cold open

```
claude "build the ingest step — carry everything in unchanged, including the broken parts"
```

Answered:
- 5 of 5 listings carried identical
- the truncated file byte-identical
- a count that says 8 and holds 7, untouched

## B03 — the week's ask

```
claude "carry every listing in unchanged, and record what you are not allowed to call"
```

Answered:
- never recount, never repair
- record every outside connection
- and never read a credential's value

## B10 — your turn (the scaffolded task)

```
claude "what does our ingest stage silently fix — trims, coercions, defaults, dropped rows?"
```

With the discriminator on screen:
- **GOOD:** it carries, and records what it saw
- **BAD:** it tidies, and tells no one
- a helpful loader deletes your evidence

## Why the task is shaped this way

Loaders are where "helpfulness" is least visible and most expensive. Trimming
whitespace, coercing a string to a number, defaulting a missing field, skipping
a malformed row — each is a reasonable line of code, and each removes a test
the validation stage was going to run.

The discriminator separates the two honest designs from the dangerous one. A
stage that carries data untouched is fine. A stage that normalises and *records
what it changed* is also fine. The failure is the stage that fixes quietly, and
this episode's step avoids it by writing `recount_performed: false` into its own
output next to the count it refused to check.
