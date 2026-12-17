# FRICTIONAL — Near-Identical Isn't Identical

## 2026-12-14 — Film 9 built from the outline

> Written with Claude on 2026-12-14, the same day as the work.

**Working on.** Film 9 from `FILM-9-OUTLINE.md`: three tests for "is this a copy?", using
the reel's own "pixel-identical" mistake as the example.

**Tried, and expected.** Confirm the outline's facts on current `main`, script to the
series template, render, check. I expected the facts to hold and the build to be routine.

**Where it resisted, and what I did next.**

- The bio-art clone was 43 commits behind. Re-ran the hash and the detector on `main`
  (`c3387a9`): same 234 files, same 184 figures in 33 groups. Batches no longer appear in
  `index.json`, so the film doesn't use the batch finding.
- The outline's spine didn't match the series template one to one (the template has a
  search card at B09 and a verdict at B10). I kept the template and fitted the outline to it.
- GATE V passed the first cut, but B03's chart only labelled its last point. The film's
  key contrast, 234 files and 234 hashes, was invisible. Replaced it with a focus card.

**What Claude contributed — accepted, changed, rejected.**

- Claude wrote the script, the builder and the fact-check draft, and re-ran the checks.
- Changed: the B08 code card's md5 line is illustrative. The fact-check says so.

**Understand now / still don't.**

- Now: a chart that labels one point can hide the number the narration is about.
- Still open: whether "three of every four matches are wrong" at t=8 reads fairly. It's
  precision 0.25 against the hand labels, which this series has shown are noisy.
