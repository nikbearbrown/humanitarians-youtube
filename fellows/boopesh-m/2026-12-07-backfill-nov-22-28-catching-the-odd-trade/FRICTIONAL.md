# FRICTIONAL — Catching the Odd Trade

_Drafted by Claude (Claude Code) from the build session on 7 Dec 2026, for Boopesh to read, correct and add his
own notes. Nothing here is Boopesh's first-person reflection unless he adds it._

**Backfill for the week of 22–28 Nov 2026, made on 7 Dec 2026.** No video was submitted for that week at the
time (Boopesh had an interview that week, by his own account in `../2026-11-28-weekly-report-backfill/`).

## 2026-12-07 — building the backfill STEM video (New York time)

- **What was being worked on:** a STEM / AI-in-finance explainer on anomaly detection with an Isolation Forest,
  as a 16:9 4K film and a native 9:16 4K Short. Code: [`code/isolation_forest.py`](code/isolation_forest.py) →
  [`code/results.json`](code/results.json); beat sheets: [16:9](beat_sheet.json), [9:16](short/beat_sheet.json).
- **What was tried, and what was expected:** 2,000 synthetic trades with 20 planted odd ones, scored by
  scikit-learn's Isolation Forest. The expectation was that off-price and odd-sized trades would get short
  paths and that some legitimate but rare trades would be flagged too.
- **Where it resisted, and what was done next:**
  - The paper (Liu, Ting & Zhou, ICDM 2008) could not be reached: every host tried was refused by the network
    proxy, and no copy was found on GitHub. It is cited as the origin of the method only, marked ⚠️ in
    FACTCHECK.md, and the on-screen formula is sourced from the scikit-learn code that was actually run.
  - NumPy 2 has no `ndarray.ptp()`; the scene used `np.ptp()` instead.
  - First draft layouts failed the fill pre-check: right-edge bleed on B20, B40 and B70, a label over the
    headline in B20, the 100-tree grid touching the B40 headline, and the cut counters over the B30 panel
    titles. All were moved or shortened. A text counter that morphed between numbers showed garbled glyphs
    mid-animation; it now swaps instantly.
  - The B30 timing was changed so all 14 cuts finish before the narration reaches "fourteen", and each scene
    now refuses to render if its animations run past its narration.
  - The narrator-voice approval is Boopesh's own; it was recorded in both beat sheets by the coordinator on
    7 Dec (19:05 New York time), not by Claude.
- **What Claude contributed, and what was accepted, changed or rejected:** Claude designed the synthetic data,
  wrote the experiment, the beat-sheet generator, the scenes, the narration script and this paperwork, and ran
  the gates and renders. Boopesh approved the narrator voice. *Boopesh: add what you checked, changed or rejected.*
- **What is understood now, and what is still open:**
  - Understood: with a budget equal to the number planted (20), 14 of 20 are caught; widening to 40 catches all
    16 off-cloud trades but 19 of the 24 false alarms are legitimate block trades; trades that look ordinary in
    the given columns are not found at all.
  - Open: the paper itself has not been read; the narration has not been listened to by a person in this build.

## 2026-12-07 (later, New York time) — render stage

- The Short failed GATE T twice before passing: serif labels inside the "different / wrong" circles were too small
  (now sans), and the cream letters on the terracotta SUBSCRIBE pill blended into the checker's "terracotta text"
  colour at portrait size (the Short's pill is now teal). Details in BUILD-LOG.md.
- Short pans of many quick cuts render slightly longer than planned (Manim rounds each step up to whole frames);
  the compiler retimed them by under 5 %.
