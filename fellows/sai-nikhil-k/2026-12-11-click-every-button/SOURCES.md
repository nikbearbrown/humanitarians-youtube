# SOURCES — Click Every Button

## Provenance (what Sai supplied)

- 2026-12-14: "for the second video. I have extensively tested gavia app.
  ~/Documents/Gavia-test-checklist-2026-12-14.xlsx use the above file to look at all
  the test, use imaes and less equations and ina quick 2 min video explain what is done in terms of testing".
- The workbook is the content. Copied unchanged to `evidence/Gavia-test-checklist-2026-12-14.xlsx`
  (sha256 `6dafce8cb2231028651dcb0c6e17ff50b092bfa384deb9c6f4ccc9d84ccd11ce`). Four sheets: Summary,
  Checklist (67 rows), Issues (6), Automated (15 suites). Nothing in the reel comes from git history.

## Source table

| What | Where | Used for |
|---|---|---|
| The checklist | `evidence/Gavia-test-checklist-2026-12-14.xlsx` → `tally.py` → `tally.out` | B01, B02, B04, B07 and the caveats, failures and untested rows named in narration |
| Gavia at `aba90fa` (= v0.7.0 `54c8fdd` + serde_json 1.0.157, PR #44); the sheet says the installed app is that code | https://github.com/nikhil-kunapareddy/gavia, cloned from `~/Documents/gavia` into scratch | everything we ran |
| 15 suites re-run, the sheet's own commands | `evidence/run_suites.sh` → `run_suites.out` | B06, B07 line 3 |
| Gavia's real `Service` output for every sample file (Loonet, Vegnet, looncall; `Config::default()`) | `evidence/wire_json.rs` → `wire_json.out` | every number on the screens in B01, B03, B05 |
| Issue #1 reproduced (`storage::resolve_destination` on throwaway folders) | `evidence/storage_nest.rs` → `storage_nest.out` | B05 right panel, narration |
| The 0.7.0 interface, preview patched to show that real output, shot at 2x (light theme, app CSP) | `evidence/patch_preview.py`, `capture.py`, `crop_screens.py`; records in `evidence/capture/capture.json` | `images/src/app_*.png` |
| Checklist rows 19–29 (workbook colours), Issue #1 diagram, suite re-run terminal | `evidence/render_cards.py` | B01, B05, slides |
| Sample files and their credits | `~/Library/Gavia/tests/README.txt` (shipped by 0.7.0) | plate credits, DESCRIPTION |

## Honesty log

- **Preview, not the installed app.** The screens come from 0.7.0's own React interface in a browser, with
  the Tauri core replaced by the JSON Gavia's real Rust `Service` returned for the same file. The layout,
  wording and boxes are the app's own; the window chrome is not shown. Credit lines say "browser preview
  build". The sheet's hand test was run on the installed app in Dark mode; the screens are in Light
  mode to sit on the reel's cream.
- **"We".** The narration says "we drove the real app window" and "we re-ran". The re-run is ours. The
  hand test is the checklist's, whose wording suggests an assistant did the clicking for Sai; flagged
  in PEDAGOGY for him to change to "I" if he did it himself.
- **"Every invasive plant, named"** = row 22 (each of the four plant photos got its own class), shown
  with one of them (yellow flag iris).
- **"Twenty-six photos turned away, one over the limit"** = row 32 (a zip of 26; "You can check up to 25 at a time").
- **The B05 diagram is a diagram.** The folder listings are drawn from Issue #1's text and the
  reproduction, not a Finder screenshot; its caption and the credit say so.
