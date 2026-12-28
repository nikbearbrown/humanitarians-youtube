# FACTCHECK — Eleven Rows Left

| # | Claim | On screen | Verified by | Result |
|---|---|---|---|---|
| 1 | 67 hand checks; 56 passed, 3 worked with a catch, 2 failed, 6 not tested | B00, B01 rows | `tally.out` (Status column, 67 rows), asserted in `build_beats.py` | ✅ |
| 2 | Tested on December 14, on Gavia 0.7.0 | B01 title + narration | `tally.out`: `date_tested 14 December 2026`, `app Gavia 0.7.0` | ✅ |
| 3 | All 15 automated suites passed | B01, B07 | `tally.out`: `suites 15 pass 15` | ✅ |
| 4 | 67 − 56 = 11 = 2 + 3 + 6 | B02 rows | `check_figures()`: LEFT == FAIL + PARTIAL + UNTESTED | ✅ algebra |
| 5 | Finder leaves a hidden file; choosing the default again nests the library one level deeper | B03 | Issues #1 (what happens, steps, cause); `repo_state.out`: `is_empty` = "no entries at all", no `.DS_Store` exception | ✅ |
| 6 | The fix: ignore that file, add a test | B03 | Issues #1, suggested fix: "ignore .DS_Store … in is_empty and remove_library. Add a test with a .DS_Store" | ✅ |
| 7 | Vegnet finds common reed in open water at 43% and 30% | B04 | Checklist row 25 + Issues #2; the 12-11 capture's real output | ✅ |
| 8 | Its cutoff is 25% | B04 | `repo_state.out`: `veg_v1.json` `"confidence_threshold": 0.25` | ✅ |
| 9 | Measure on open-water photos first, then train with water as a negative or raise the cutoff | B04, B08 | Issues #2 fix + Sai's 12-11 next steps | ✅ (his plan) |
| 10 | Model menu ignores arrow keys after a click | B05 | Row 21 + Issues #3; `repo_state.out`: `show()` sets state, no `focus()` | ✅ |
| 11 | A new page keeps the old scroll position | B05 | Row 7 + Issues #5; `navigate()` has no `scrollTo` | ✅ |
| 12 | The audio player needs a clearer message when its file has moved | B05 | Row 46 + Issues #4, suggested fix "reword the message to 'the file has moved'" | ✅ (my addition, flagged) |
| 13 | Ship with the storage fix as 0.7.1; that release unlocks the update banner test | B05, B06 | Row 67: "Needs a newer release than 0.7.0"; Sai's 12-11 next steps "the update banner after 0.7.1" | ✅ |
| 14 | By hand: drag photos, drag a recording, empty-history button, storage locked at launch | B06 | Rows 36, 48, 54, 61 (all Not tested). Row 54 is "Empty-state button" on Previous checks (the button shown when history is empty); row 61 is "Storage locked by GAVIA_DATA_DIR" | ✅ |
| 15 | The narrow-window menu can't appear; its unit test covers it | B06 | Row 6: "Unreachable … min width 960 > 680 breakpoint. Covered by SiteHeader unit test"; `repo_state.out` | ✅ |
| 16 | Re-run all 67 checks and 15 suites on the new version | B07, B08 | The plan's last step (my addition, flagged) | — plan |

## Rendered-frame math review

- **16:9 master** (`1218-claude-sai-eleven-rows-left.mp4`, frames at 15/50/85 % of B02): row 1 `67 − 56 = 11`
  on screen from 15 %; row 2 `11 = 2 + 3 + 6` by 50 %; note "failed + with a catch + not tested" and the
  provenance line legible. Minus sign is a true minus (U+2212), not a hyphen. Algebra asserted in `check_figures()`.
- **9:16** (`vertical/media/B02.mp4` at 85 %): both rows large and legible; note and provenance line under them.

## Frame review (16:9 master, 15/50/85 % of every beat)

All 11 beats read as intended. B01's four rows are all on screen by 85 %; B06's six chips by 85 %; B08's four
plan lines from 15 %; B10 `@HumanitariansAI` by 50 %. Plates: the Gavia mark is legible on every kicker; credit
lines are readable at 1080p.
Known wording: B04's kicker reads "FIX FIRST · VEGNET", matching the verdict ("fix the two failures first"),
while the narration says "Second".

## Gates

- GATE V (16:9): first build had MAJOR=2 low-contrast on B05 (0.17, the checklist's pastel fills). Fixed with
  `qc.contrast_regions` on the plate's own text → **BLOCKER=0 MAJOR=0**.
- GATE T (16:9): **PASS** (`TYPECHECK.md`).
- Master: 3840 × 2160, 124.69 s, h264 + aac. Copy kept outside the repo.

## Vertical (9:16)

- Frames at 85 % of every portrait beat: all 11 read as intended; B01's four rows, B06's six chips and the
  outro handle all on screen.
- GATE V: first build MAJOR=1 (B05 caption box caught the table's pale last row after the push); box
  tightened in `fix_vertical.py` → **MAJOR=0**. 22 BLOCKERs = slate timecode burn-in.
- GATE T: **FAIL** §8.1 on stock portrait components (B01 36 px, B02 30 px, B06 48 px, B10 29 px < 72 px).
  Not exported; see PEDAGOGY.
