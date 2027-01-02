# FACTCHECK — Walker: The Playtester, Proposed

Every record, number, file name and code line on screen is read from the files below by `make_sheet.py` (with asserts)
and re-checked by `make_docs.py`. Paths are relative to this folder. `evidence/walker-8318d70/` holds Walker files at `8318d70` (`main` on 2027-01-02). `evidence/games/` holds my game records from `nikbearbrown/humanitarians-youtube`, at the commit in `evidence/FELLOWS_COMMIT.txt`.

**Verbatim check:** 60 on-screen code lines and table cells (16:9 and 9:16 sheets) each occur exactly in a cited file. The B08 example table is the one exception (see below).

| Beat | On screen | Source | Status |
|---|---|---|---|
| B02 | Walker's six-step loop | `evidence/walker-8318d70/README.md:4` | resolves |
| B02 | judge progress from the running game | `evidence/walker-8318d70/prompts/runtime.md:10` | resolves |
| B02 | the playtest is done by a person today | `evidence/walker-8318d70/README.md:27-28` | resolves |
| B03 | 56 checks passed; a person pressed a key; nothing happened; no check had pressed a key | `evidence/games/2026-09-22-what-an-ai-actually-built/script.md:53` | resolves |
| B04 | Delta: the pause menu ignores mouse clicks; the keyboard works | `evidence/games/2026-11-17-delta/README.md:35` | resolves |
| B04 | Night Yard: after Options, the pause key stops pausing and the game keeps running | `evidence/games/2026-11-22-night-yard/README.md:36` | resolves |
| B05 | 7 games, 6,197 lines, 11 shared functions | `evidence/driver_count.txt:8-10` | resolves |
| B06 | the proposed command | `evidence/issue-7.md:34` | resolves |
| B06 | any Godot game, no setup | `evidence/issue-7.md:1-20` | resolves |
| B07 | edge cases get a T-xx ID in Walker today | `evidence/walker-8318d70/gdd/commands/s4.md:11` | resolves |
| B07 | the T-04 script | `evidence/issue-7.md:51-54` | resolves |
| B08 | columns: ID, result, what happened, screenshot; "not run" is never "passed" | `evidence/issue-7.md:59` | resolves |
| B08 | the report says it was a scripted run | `evidence/issue-7.md:65` | resolves |
| B09 | real input only | `evidence/issue-7.md:63` | resolves |
| B09 | runs on a copy | `evidence/issue-7.md:64` | resolves |
| B09 | no new dependencies, no paid calls | `evidence/issue-7.md:77` | resolves |
| B10 | same sweep on seven games, target 6 of 7 | `evidence/issue-7.md:89` | resolves |
| B10 | misses and false alarms are published | `evidence/issue-7.md:90` | resolves |
| B12 | Issue #7 is open | `evidence/github_status.txt:1-2` | resolves |
| all | Walker files shown are `main` commit `8318d70` | `evidence/walker-8318d70/` | resolves (each equals `git show 8318d70:<path>`) |

## Notes on what is shown

- **Narration** is `script.md`, word for word as given.
- **A proposal.** The playtester is not built. Chips read OBSERVED, PROPOSED, CONTEXT or NEXT; the proposed beats also say
  "not built yet" or "not run yet" in the source line.
- **The B08 report is an example.** Its rows are made up to show the layout, and the screen says "example layout, not real
  results" ("Example, not real results" in 9:16).
- **56 checks** (B03) is the number that passed when the keyboard was found not to respond. Nine keyboard checks were added
  later, so the Tower Defense record says 65. The keyboard has since been fixed, and the screen says so.
- **6,197 lines** (B05) counts each game's `capture_driver.gd`, the script that ran. Helper files that were merged into it
  are not counted twice. The 11 functions are those present in all seven, leaving out names that start with `_`
  (`evidence/count_drivers.py`).
- **"Seven things it should find"** (B10) are the seven rows in Issue #7. Six are still in the games; for Tower Defense the
  key bindings will be removed on a copy. They are known in advance, so finding them does not show that the sweep finds everything.
- **"Any Godot game"** (B06) is the aim. Issue #7 lists the limits: menus not built from Godot's button controls need a
  short script, and the sweep only reaches screens it can get to without skill.
- **Names:** Yeshwanth (first name only) on screen and in the audio.
