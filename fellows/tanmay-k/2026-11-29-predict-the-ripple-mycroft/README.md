# Week 33 work video

*Predict the Ripple.* Tanmay K., for Humanitarians AI.
Text and code only. The two masters are uploaded to YouTube.

## The contribution

**[nikbearbrown/mycroft#97](https://github.com/nikbearbrown/mycroft/pull/97)**, merged 2026-11-30 as `ec0744c` (one commit `519b26c` from the fork branch `Tanmay-Kulk/mycroft` @ `portfolio-price-fetcher-run-audit`): a whole-run audit for the Portfolio Price Fetcher recipe, in sample mode.

- **The audit** reads the outputs of steps 1 to 6 and the frozen sample files, and for each of six folders of sample files makes **28 comparisons**: two things set side by side, both values shown, found to agree, to differ, or not available (an earlier step's output was never produced). It recomputes prices, products and totals (JavaScript's `toFixed(2)` rounding), and never says pass: a difference is a finding, not an exit code.
- **Evidence:** 19 files added, 0 edited, 0 removed; a self-test of 36 checks (23 of them attempts to break the audit); 13 audits committed beside the data. On the committed outputs: **168 comparisons, 105 agree, 3 differ, 60 cannot be made**; every row that involves a number agrees.
- **What it showed about the recipe:** the three that differ are in step 6's log and report, which take each step's status from the recipe's text; the recipe still marks steps 2, 4 and 6 as open to-dos although all six scripts exist. The recipe was not edited, and what editing it would change was not tested.

## The angle

**Before you break a check, write down which checks should react; the difference between your list and the result is the information.** The hook: one file taken out of a folder of five, four rows on my list, five rows moved, three on both. Then the method (the ripple table), two worked examples, and a tally: of 18 single changes in a scratch copy, 3 moved exactly one row, 15 moved more than one, 11 reached a step other than the one changed, the largest moved 9 rows, and **my first list was exactly right 7 times**. In every miss the audit was right and my list was wrong; each miss was a dependency I had not drawn. The film ends on the viewer's own ripple table.

## The files

| | Film | Format | Audio |
|---|---|---|---|
| **Long** | Predict the Ripple | 3840x2160 · 30 fps · 4:39 (278.77 s) | -14.7 LUFS, true peak -1.9 dBTP |
| **Short** | Predict the Ripple (Short) | 2160x3840 · 30 fps · 1:46 (106.13 s) | -14.6 LUFS, true peak -1.9 dBTP |

Narration is Kokoro `am_onyx` (`beat_sheet.json` records the voice). Visuals are original code-drawn animations; the type is Arial and Menlo (macOS system fonts). Every figure on screen comes from our own committed audit and its self-test results, or from the first list recorded in `FACTCHECK.md`.

**Structure:**
- **Long, "ONE GRID, TWO EXAMPLES":** a grid of the audit's 28 rows stays on screen from the first frame to the last; rows ring and fill as the narration reaches them; the film ends on the viewer's own check.
- **Short, one persistent scene:** the same grid cross-fades between states line by line; the setting comes before any result; the last frame returns to the first.

## How it was checked

| | Long | Short |
|---|---|---|
| Rubric | teaching rubric /12 + production gate | Shorts rubric /12 + measured compiled-file gate |
| Result | 12/12, every measured check passes (`PROOF-REVIEW.md`) | 12/12, every measured check passes (`PROOF-REVIEW.md`) |
| Gate P (narration) | signed 2026-11-30; two words changed and re-signed the same day (`PEDAGOGY.md`) | signed 2026-11-30 |
| Numbers | each figure traced to our committed files or the first list in `FACTCHECK.md` | same |

## Records in this folder

`ANGLE.md` (the contribution as the basis for the film, the uniqueness audit, the approved angle), `READ-ALOUD.md` and `READ-ALOUD-SHORT.md` (the signed narration), `beat_sheet.json` and `beat_sheet-short.json` (narration, picture plan and measured timing per beat), `FACTCHECK.md`, `PEDAGOGY.md`, `FRICTIONAL.md` (drafted after the fact, review by Tanmay pending), `PROOF-REVIEW.md`.

## Links

| | Link |
|---|---|
| Long film (YouTube) | <!-- YOUTUBE_LINK_LONG --> (when published on YouTube, this placeholder will be updated) |
| Short (YouTube) | <!-- YOUTUBE_LINK_SHORT --> (when published on YouTube, this placeholder will be updated) |
