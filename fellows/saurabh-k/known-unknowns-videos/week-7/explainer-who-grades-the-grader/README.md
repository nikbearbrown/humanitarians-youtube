# Who Grades the Grader?

**Slug:** `hai-who-grades-the-grader` · **Voice:** Kokoro `am_onyx` · **Beats:** 11 · **Est. runtime:** ~2:50

A STEM AI explainer on measurement validity: every benchmark score has two authors, and
almost nobody measures the second one.

## The claim

In Part 3 of Known Unknowns I built the grader that decides whether a system's answer names
the right thing, then tested the grader before letting it near a model. On one fixed set of
answers, strict marking gave F1 0.000 and loose marking gave 0.163. Nothing about the
answers changed.

No setting does both jobs. Strict rejects every wrong answer and also every correct answer
written in prose. Loose accepts the prose and also accepts a wrong thing that shares a name,
every time one exists — and names are not unique: in flask, a quarter of the right answers
share their short name with something else.

The fix is not a cleverer matcher. It is to constrain what the system may write, so strict
marking becomes usable. After that the two settings agree to three decimal places.

## Why this is first-party

The test statements are generated mechanically from the repositories, so no wording was
hand-picked to flatter the result. 4,815 definitions counted, not sampled. Provenance in
[SOURCES.md](SOURCES.md), verdicts in [FACTCHECK.md](FACTCHECK.md).
