# What a Zero Means

**Slug:** `hai-what-a-zero-means` · **Voice:** Kokoro `am_onyx` · **Beats:** 11 · **Est. runtime:** ~2:55

A STEM AI explainer on null results and control arms, built on the zero I got in Part 4 and
had to work out how to read.

## The claim

A model scored 0 of 58 on the hard version of my task, and 0.000 in every one of five
codebases. On its own that number is unreadable — it is equally consistent with the task
being impossible and with the task being broken.

What makes it readable is the easy version: same model, same prompt, same codebases, one
thing changed. There it reaches F1 0.552 and notices something is absent 93.9% of the time.
And inside the hard version there is a second control — the other things I hid, which keep
signposts elsewhere, are found 13.1% of the time. So the system is working. It finds
everything still visible and nothing that is not.

## Why this is first-party

Every figure is from my own run, with all 131 model responses committed so they can be
recomputed. Provenance in [SOURCES.md](SOURCES.md), verdicts in [FACTCHECK.md](FACTCHECK.md).
