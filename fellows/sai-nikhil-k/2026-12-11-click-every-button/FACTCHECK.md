# FACTCHECK — Click Every Button

Source of every claim: Sai's checklist `evidence/Gavia-test-checklist-2026-12-14.xlsx` (sha256
`6dafce8c…d11ce`), counted by `evidence/tally.py`, plus our own runs on Gavia at `aba90fa`
(0.7.0 + serde_json 1.0.157). `build_beats.py check_figures()` asserts each number before the sheet is written.

| # | Claim | On screen | Verified by | Result |
|---|---|---|---|---|
| 1 | Gavia is a free, offline Mac app for loons, invasive plants and loon calls | B01 | Gavia README; the app's three checks (Loonet, Vegnet, looncall) in `wire_json.out` | ✅ |
| 2 | The test drove the real app window (clicks, keys, the Mac's file dialogs) and checked what landed on disk | B01 narration | checklist Summary, Method: "Drove the real app window (clicks, keys, native dialogs) and checked files, database and logs on disk" | ✅ quoted |
| 3 | 67 features, 8 areas | B01, B04, B07 | `tally.out`: features 67, areas 8 | ✅ |
| 4 | 56 passed, 3 with a caveat, 2 failed, 6 not tested | B02, B07 | `tally.out` status counts (from the Status cells, not cached formulas) | ✅ |
| 5 | The three caveats: model-menu arrow keys, a page that kept the last page's scroll, an audio player that lost its file | B02 narration | checklist rows 21, 7, 46; Issues #3, #5, #4 | ✅ |
| 6 | Untestable by a tool: drag and drop; the update banner needs a newer release | B02 narration | rows 36, 48 ("Not possible with my tools"), 67 ("Needs a newer release than 0.7.0") | ✅ |
| 7 | Four photos at once: loons in 3 of 4, as the readme says | B03 | row 27; `wire_json.out` Loonet: nest 1 (75%), drone 2 (84%), shoreline 0, lily pads 1 (85%) | ✅ re-measured |
| 8 | Twenty-six photos turned away, one over the limit; a stopped batch picked up where it left off | B03 narration | rows 32 ("That's 26 images. You can check up to 25 at a time."), 34–35 (stopped after 3, "25 of 25") | ✅ |
| 9 | Both loon calls in the sample recording (0:00, 0:12) | B03 | row 38; `wire_json.out` looncall: windows 0–3 0.836, 3–6 0.544, 12–15 0.887, 15–18 0.517 over threshold 0.5 → 4 of 8, two calls | ✅ re-measured |
| 10 | Every invasive plant named; yellow flag iris 95% and 48% | B03 | row 22; `wire_json.out` Vegnet: each of the 4 plant photos gets its own class; iris 0.952, 0.476 | ✅ re-measured |
| 11 | Ticked off = 61 / 67 ≈ 91% (61 = 56 + 3 + 2, in the conditions line); passed = 56 / 67 ≈ 84% | B04 rows | Summary sheet formula `(B11+B12+B13)/B15`; `tally.out`: tested 61 0.9104, passed 56 0.8358 | ✅ algebra |
| 12 | Vegnet called open water "common reed", 43% and 30% | B05 | row 25, Issue #2; `wire_json.out` Vegnet on drone_two_loons.jpg: Common reed 0.427, 0.296 | ✅ re-measured |
| 13 | Moving storage back to its default put the library one folder too deep, because of a hidden file Finder left | B05 | row 60, Issue #1; `storage_nest.out`: empty → `Empty(clean/Gavia)`, only a .DS_Store → `Empty(finder/Gavia/Gavia) nested=true`; service.rs `set_data_dir(None)` → `resolve_destination` | ✅ reproduced |
| 14 | All 15 suites re-run on a fresh copy; 340 interface tests, 165 Rust tests, 0 failures, parity included | B06, B07 | `run_suites.out`: 15 × PASS; vitest 340/340; cargo 111+9+13+18+4+5+3+1+1 = 165, 0 failed; no "skipping" line | ✅ re-measured |

## Rendered-frame math review (16:9 master, 2026-12-14)

B04 (`TypesetMath`, 2 rows), read on the master at 15/50/85% of the beat and at each reveal:
- Row 1 `ticked off = 61 / 67 ≈ 91%` lands on "The sheet's headline"; row 2 `passed = 56 / 67 ≈ 84%` on
  "Passed alone". True "≈", upright digits, no tofu, no clipping; both rows span most of the frame width.
- First version typeset the rows as stacked fractions (`\dfrac{56 + 3 + 2}{67}`). GATE T §8.1 measured the
  "≈" strokes at 39 px (floor 41): a wide stacked row scales down. Inline `61 / 67` renders at ≥ 42 px and is
  simpler to read ("less equations"); the 56 + 3 + 2 breakdown moved to the conditions line.
- Note and conditions each fit one line.

B02 and B06 (`ExecutedData`): 56 / 3 / 2 / 6 and 15 / 340 / 165 / 0 appear on the words that name them;
titles on screen from 0 s.

## Gates

- `./art run`: GATE V frames=20 BLOCKER=0 MAJOR=0, after B01 declared `qc.contrast_regions` (the checklist
  panel's pastel status fills pulled the whole-frame ink average to 0.19; first run MAJOR=2).
- `./art final --out`: GATE T PASS (after the B04 fix above); GATE V on the master: BLOCKER=0 MAJOR=0.
- Master: `1211-claude-sai-click-every-button.mp4`, 3840×2160, 113.5 s.
- 9:16 (`vertical/`, from `shorts.py --vertical`): all 10 beats rendered at 2160×3840, durations match the
  audio; B01 carries portrait `contrast_regions` (kicker, app caption, credit). Slate: GATE V BLOCKER=20, all
  `edge-bleed` from the slate's own burned-in timestamp and beat label (frames reviewed, content clean).
  `./art final --height 3840`: GATE T BLOCKED, §8.1 72 px floor: B02 36 px, B04 31 px, B06 (no run above
  noise), B09 29 px, all stock `*916` components. Not bypassed; export waits on Sai.
