**Project:** Madison
**Project manager:** Komal

# Weekly Report: week of December 18, 2026

**Period covered:** December 12 – 18, 2026

## Eleven Rows Left

**Fellow:** Sai Nikhil Kunapareddy
**App:** [Gavia](https://github.com/nikhil-kunapareddy/gavia) 0.7.0, the free offline loon app ([release v0.7.0](https://github.com/nikhil-kunapareddy/gavia/releases/tag/v0.7.0)), at `aba90fa` (the build tested on December 14)

| | |
|---|---|
| This week's reel | *Eleven Rows Left*, ~2:05, 4K 16:9 · [DESCRIPTION.md](DESCRIPTION.md) · [beat_sheet.json](beat_sheet.json) |
| Fact check | [FACTCHECK.md](FACTCHECK.md) · [SOURCES.md](SOURCES.md) |
| Evidence | [evidence/](evidence/): the checklist, the tally, and the source lines behind each fix |
| Slides | [eleven-rows-left-2026-12-18-slides.html](eleven-rows-left-2026-12-18-slides.html) |
| Also this week | [One File, Four Services](../2026-12-18-one-file-four-services/) (Amazon S3, Lambda, SQS and Step Functions) |
| Last week | [Click Every Button](../2026-12-11-click-every-button/) (the hand test of Gavia 0.7.0) |

---

## Summary

Last week's hand test left 11 of Gavia's 67 checks unfinished. This week I put them in order, with a reason for each step:

- **Where it stands:** 56 passed, 3 worked with a catch, 2 failed, 6 not tested. All 15 automated suites pass ([tally.out](evidence/tally.out)).
- **First, the storage failure (Issue #1):** it moves people's data, so it goes first. Fix: ignore `.DS_Store` when deciding a folder is empty, and add a test.
- **Second, Vegnet on open water (Issue #2):** measure the model on open-water photos before changing it. Then either retrain with water as a negative or raise its 0.25 cutoff.
- **Then, the three catches (Issues #3, #4, #5) and the six untested rows:** the small fixes ship with the storage fix as 0.7.1, which also unlocks the update-banner test. Four rows are tried by hand. One (the narrow-window menu) can't happen, so its unit test covers it.
- **Last, a full re-run:** all 67 checks and all 15 suites on the new version, not just the rows that changed.

Nothing in the plan is done yet. Gavia has no commits since December 14 ([repo_state.out](evidence/repo_state.out)).

---

## The eleven rows

From [evidence/Gavia-test-checklist-2026-12-14.xlsx](evidence/Gavia-test-checklist-2026-12-14.xlsx), counted by [evidence/tally.py](evidence/tally.py).

| Row | Area | Check | Status | Plan step |
|---|---|---|---|---|
| 60 | Settings | Storage: Use default | Fail | 1. Fix Issue #1 |
| 25 | Invasive plants | Vegnet on open water | Fail | 2. Measure, then retrain or raise the cutoff |
| 21 | Check an image | Model menu keyboard | Partial | 3. Fix Issue #3, ship in 0.7.1 |
| 7 | App shell | Scroll resets on page change | Partial | 3. Fix Issue #5, ship in 0.7.1 |
| 46 | Check an audio | Player after leaving the page | Partial | 3. Fix Issue #4, ship in 0.7.1 |
| 67 | Updates | Update banner and restart | Not tested | 4. Test once 0.7.1 exists |
| 36 | Batch | Drag and drop photos | Not tested | 4. By hand |
| 48 | Check an audio | Drag and drop recording | Not tested | 4. By hand |
| 54 | Previous checks | Empty-state button | Not tested | 4. By hand |
| 61 | Settings | Storage locked by `GAVIA_DATA_DIR` | Not tested | 4. By hand |
| 6 | App shell | Narrow-window menu | Not tested | 4. Covered by its unit test |

Step 5 re-runs every row and every suite on 0.7.1.

---

## Why this order

| Step | Why | Source |
|---|---|---|
| 1. Storage first | Moving storage away and back nests the library in `~/Library/Gavia/Gavia`, and Settings then says it isn't the default. That touches people's data. | Issues #1; `is_empty` counts any entry ([repo_state.out](evidence/repo_state.out)) |
| 2. Measure Vegnet before changing it | It finds common reed at 43% and 30% on open water. The cutoff is 0.25, so weak boxes pass. Retraining blind could break the plants it gets right. | Issues #2; `veg_v1.json` `confidence_threshold: 0.25` |
| 3. Ship the small fixes together | Each is a line or two: focus the menu button on open, scroll to the top in `navigate()`, reword the audio message. Shipping them with step 1 needs one release, not four. | Issues #3, #4, #5; `show()` and `navigate()` in [repo_state.out](evidence/repo_state.out) |
| 4. The last six | The update banner needs a release newer than 0.7.0. Drag and drop, the empty-state button and the storage lock need a person. The window's 960 px minimum never reaches the menu's 680 px breakpoint. | Checklist rows 6, 36, 48, 54, 61, 67 |
| 5. Re-run everything | A fix in one place can break another. A pass on 0.7.0 says nothing about 0.7.1. | |

---

## The reel

*Eleven Rows Left*: 11 beats, ~2:05, 3840 × 2160, narrated with Kokoro TTS (`am_onyx`, local and free). It covers where testing stands, the arithmetic of what's left (67 − 56 = 11 = 2 + 3 + 6), the plan step by step with Gavia's own images (the Issue #1 diagram, the drone photo with Vegnet's real boxes, the checklist's rows, the 15 suites), a verdict and a Your Turn prompt. Every number is read from the evidence files and asserted by the build script before rendering ([FACTCHECK.md](FACTCHECK.md)).

---

## Next steps

| Item | Why |
|---|---|
| Fix Issue #1 and add the `.DS_Store` test | Data first |
| Measure Vegnet on open-water photos (`evaluate`) | Decide retrain vs. raise the cutoff from numbers |
| Fix Issues #3, #4, #5 and release 0.7.1 | One release for all the small fixes, and it unlocks row 67 |
| Test rows 36, 48, 54, 61, 67 by hand on 0.7.1 | The untested rows |
| Re-run all 67 checks and 15 suites on 0.7.1 | Make sure no fix broke something else |

---

## Links

- Gavia: https://github.com/nikhil-kunapareddy/gavia
- Gavia 0.7.0 release: https://github.com/nikhil-kunapareddy/gavia/releases/tag/v0.7.0
- Last week's test report: [../2026-12-11-click-every-button/REPORT.md](../2026-12-11-click-every-button/REPORT.md)
