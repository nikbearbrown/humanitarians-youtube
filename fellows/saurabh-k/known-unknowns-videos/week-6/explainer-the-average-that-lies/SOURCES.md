# SOURCES — hai-the-average-that-lies

Every on-screen artifact with how it was obtained. Claim-level verdicts are in
[FACTCHECK.md](FACTCHECK.md); this file records provenance.

## Primary sources — first-party, my own measurement

**1. The census, behind B05**
`tools/census.py` computes the dependency closure of every definition in a repository and
writes one row per seed. Run across flask, requests, click, jinja and black at pinned
commits: 3,263 non-trivial closures. This is a census, not a sample — every definition is
included, and the figure on screen is a count rather than an estimate.

**2. The per-repository effect sizes, shown in B06**
`tools/bias.py` compares the closures the coverage bar keeps against the ones it discards,
on size, depth, module spread and seed type. The reported statistic is Cliff's delta, signed
kept-minus-discarded. Rank-based, so it assumes nothing about the shape of the distribution,
which mattered here because the distributions are bimodal.

**3. The pooled figure, shown in B07**
The same statistic computed over all 3,263 closures at once, which is what would have been
reported had the split not been run.

## Where this sits in the project

Part 2 of Known Unknowns, written up in `PART_2_RESULTS.md`, merged 24 November 2026. That
repository is private to the Nenyax organisation, which is why the figures are repeated on
screen rather than pointed at.

## What is not sourced

- The definitions in B02 and B04 are standard and are not quoted from a named reference in
  this session. Marked TEXTBOOK.
- The correctability argument in B03 is reasoning. Marked ARGUMENT, with no numbers attached.
