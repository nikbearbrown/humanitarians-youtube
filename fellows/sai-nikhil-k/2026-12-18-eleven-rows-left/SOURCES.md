# SOURCES — Eleven Rows Left

## Provenance (what Sai supplied)

- 2026-12-18: "for the next video, lets discuss the plan to complete these testing of gavia, what is planned to
  do and why. do you remember the testing excel sheet given to you? use that, and also images from gavia too"
- **The workbook:** `Gavia-test-checklist-2026-12-14.xlsx` (sha256 `6dafce8c…`; same bytes as
  `~/Documents/Gavia-test-checklist-2026-12-14.xlsx` and the 12-11 reel's copy). Sheets: Summary, Checklist (67
  rows), Issues (6), Automated (15 suites).
- **The plan:** the "Next steps" Sai submitted with the 12-11 reel (`../2026-12-11-click-every-button/REPORT.md`):
  fix Issue #1; measure Vegnet on open-water photos, then retrain with negatives or raise its threshold; small
  fixes #3 and #5; try the six untested rows by hand ("the update banner after 0.7.1"). Each step's "why" is the
  workbook's Issues sheet (what happens, likely cause, suggested fix).

## Source table

| What | Where | Used for |
|---|---|---|
| The workbook's counts and rows | `evidence/tally.out` (from `tally.py`) | B00, B01, B02, B05–B08 |
| Gavia's source at the tested commit | `evidence/repo_state.out` (from `repo_state.sh`; `aba90fa`, 2026-12-08) | B03, B04, B06 (cutoff, empty-folder check, breakpoint) |
| Issue #1 diagram | `images/src/storage_nest.png` (12-11 reel, `render_cards.py`, reproduced in its `storage_nest.out`) | B03 |
| Gavia 0.7.0 Vegnet result on the drone photo | `images/src/app_drone_vegnet.png` (12-11 reel, `capture.py`, real Service output) | B04 |
| The drone sample photo | `images/src/drone_two_loons.jpg` (bundled with Gavia, `resources/tests/loons/`; Gavia drone survey, 22 Aug 2026) | B04 |
| Checklist rows 19–29 | `images/src/checklist_rows_19-29.png` (12-11 reel, `render_cards.py`) | B05 |
| The 15 suites re-run | `images/src/suites_rerun.png` (12-11 reel, from its `run_suites.out`) | B07 |
| Gavia's mark | `images/src/gavia_mark.png` (cropped from `desktop/assets/brand/icon.png`) | plate kickers |

## Week-scope commits

None since 2026-12-08 (`repo_state.out`: `commits_since_2026-12-14 0`, latest tag `v0.7.0`). This reel is the
plan; none of it is done yet, and the narration says nothing is.

## Honesty log

- **Two additions are mine, not Sai's submitted list.** (1) The third catch, Issue #4 (audio player after its
  file is deleted): the reel's arithmetic counts three catches, so B05 names all three; its fix is the sheet's
  own ("reword the message to 'the file has moved'"). (2) The final step, re-running all 67 checks and 15 suites
  on 0.7.1. Both flagged to Sai for approval.
- **"They ship … as 0.7.1"** follows his "the update banner after 0.7.1": the banner needs a release newer than
  0.7.0 (row 67). The Vegnet change is not promised for 0.7.1: the plan is to measure first.
- **Row 6** (narrow-window menu) can't be reached by hand: the window's minimum width (960 px) is above the menu's
  breakpoint (680 px). "Done means every row checked" counts it as checked by its unit test (the sheet's own
  note: "Covered by SiteHeader unit test").
- Issue #6 (broken-image icon for an unreadable photo, a Nit) has no failing row (row 19 passed) and is left out.
- The Vegnet screen is the browser preview build of Gavia 0.7.0's interface showing the real Service output
  (12-11 reel's capture note); the boxes and percentages are the model's.
