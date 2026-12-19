# FRICTIONAL — Full-library duplicate audit

The frictional log for this piece of work: short, dated, honest entries about what was
tried, where it resisted, what was done about it and what was learned. Appended as the
work goes, never rewritten. <https://www.humanitarians.ai/fellows#frictional-logs>.

## 2026-12-04 — Detector built, run and checked

> Written with Claude on 2026-12-04, the same day as the work.

**Working on.** The next-period plan: extend the September audit of 49 molecule figures to
all 234 figures, and build a duplicate detector checked against the hand audit.

**Tried, and expected.** Shrink each figure to 64×64 grey. Compare every pair. Pick the
threshold that best matches the hand audit's templates A–E. I expected the detector to
mostly reproduce the hand result, plus a few extras.

**Where it resisted, and what I did next.**

- First run: 0 clusters. Only 4 of the 49 hand labels matched an index key, because the
  audit names figures by short ids. So calibration picked t=0.5, which is below the
  closest pair in the library. Fixed by matching on the trailing Illustrae number. Now all
  49 match.
- Best F1 against the hand labels was only 0.47. I looked at the disagreeing pairs on
  contact sheets instead of tuning further. The hand labels were the inconsistent side:
  one drawing labelled B, D and "unique" in different rows, and templates B and C each
  holding more than one drawing.
- I fixed the threshold at 2/255, the strictest point of the F1 plateau, and checked every
  cluster by eye instead of trusting the number.

**What Claude contributed — accepted, changed, rejected.**

- Claude wrote `dupdetect.py` and the contact sheets, and found the id-mismatch bug.
- Accepted: reporting the low F1 as it is and explaining it, rather than picking a
  threshold that flatters agreement.
- Changed: the reel's "pixel-identical" wording. The detector proved it wrong.

**Understand now / still don't.**

- Now: a hand audit is a measurement too, and it can be the noisier one. 44 of 49, not
  31 of 49.
- Now: batches 001–003 have no repeats and 004–009 are 84% repeats.
- Still open: why the generator changed between batch 003 and batch 004. That needs the
  bio-art maintainers.

## 2026-12-14 — Re-run on current main

> Written with Claude on 2026-12-14, the same day as the work.

**Working on.** Film 9 quotes the audit's counts, and the outline said to confirm them
against current `main` before scripting.

**Where it resisted.** The local clone was 43 commits behind. The detector then crashed on
the fresh checkout: the hand audit file was never committed, only kept locally. After that,
the CSVs differed byte for byte. A first comparison script grouped on the wrong column and
reported 19 groups; corrected, the groups match exactly. The real difference: PNGs moved
out of their batch folders and `index.json` dropped `batch`. My own "no PNG changed" check
had compared old paths, so I re-checked by hash: same 234 files.

**Understand now / still don't.** The counts are stable. The batch finding now depends on
the July snapshot, because `main` no longer records batches.
