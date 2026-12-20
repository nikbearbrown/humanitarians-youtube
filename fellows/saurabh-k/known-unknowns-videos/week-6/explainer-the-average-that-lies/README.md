# The Average That Lies

**Slug:** `hai-the-average-that-lies` · **Voice:** Kokoro `am_onyx` · **Beats:** 11 · **Est. runtime:** ~2:45

A STEM AI explainer on pooling: why an average can report the opposite of what is in the
data, using a measurement from my own benchmark that nearly went out wrong.

## The claim

In Part 2 of Known Unknowns I measured whether my quality filter was selecting the easy
cases. Pooled across five codebases the effect came out at +0.115, which is negligible by
any standard threshold. Split by codebase it was +0.616 in one and −0.549 in another. Two
large effects in opposite directions, cancelling.

A bias in one direction can be corrected. A bias that flips sign cannot be corrected by any
single adjustment, which makes the pooled figure worse than a uniform bias would have been.

## Why this is first-party

The census is mine: 3,263 dependency closures, every definition in all five repositories,
not a sample. Provenance in [SOURCES.md](SOURCES.md), claim verdicts in
[FACTCHECK.md](FACTCHECK.md).

## Files

| File | What it is |
|---|---|
| `beat_sheet.json` | The reel. 11 beats, Remotion patterns, narration |
| `PEDAGOGY.md` | What a viewer should leave with, and how the order builds it |
| `SOURCES.md` | Where every on-screen artifact came from |
| `FACTCHECK.md` | Claim-level verdicts before publishing |
| `description.txt` | YouTube description |
| `README-RUN-THIS.md` | The build commands |
