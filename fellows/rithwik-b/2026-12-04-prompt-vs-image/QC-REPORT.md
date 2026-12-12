# VISUAL QC — Prompt vs Image

| Cut | Resolution | Duration | Slots |
|---|---|---|---|
| review cut | 3840×2160 @30 | 156.4 s (2:36) | 13/13, no slates |

**GATE V (final compile):** 26 frames sampled · BLOCKER 0 · MAJOR 0. Clean on the first
compile.

I also read frames by eye at 15 / 50 / 85% of every beat, and B01 at 50 / 70 / 90%
(`qc-contact-sheet.png`). That review found two defects the gate passed.

## Defects found and fixed — 2026-12-04

| What broke | How noticed | Change | Checked |
|---|---|---|---|
| B08 audit row ran off the card at "Template B (duplicate)", so the grade "Not useful" never showed | frame review, B08 at 15/50/85% | row 21 laid out one field per line (figure, expected, result, useful, note) | B08 re-rendered |
| B07 eyebrow read "FILM 1 BUILD", hardcoded in `build_films.py` | frame review, B07 | eyebrow set to "WORKED EXAMPLE" in the sheet and the generator | B07 re-rendered |

Remaining: 0 BLOCKER, 0 MAJOR. The SKIN LINT outro warning stands deliberately, as in
films 1–7.
