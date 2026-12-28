# SHOTLIST (vertical) — Floor Effects: When a Measurement's Minimum Erases the Category Below It
## Full-length 9:16 companion, built via `./art vertical` (NOT a Shorts-style crop/cut)
## Total: ~173s (same measured Kokoro af_bella audio, copied verbatim from ../mp3/) · 10 beats · all Manim

| Beat | Act | Lane | Medium | Source/Pattern | Duration | Notes |
|---|---|---|---|---|---|---|
| B00 | TITLE | manim | GRAPHIC | B00_TitleCard (scenes.py) | 4.13s | Portrait-stacked 4-line title + @HumanitariansAI, silent |
| B01 | EXEC-SUMMARY | manim | GRAPHIC | B01_ExecSummary (scenes.py) | 20.76s | Name badge/role/summary stacked (no side-by-side header, unlike landscape) |
| B02 | HOOK | manim | GRAPHIC | B02_TheImpossibleZero (scenes.py) | 22.34s | Four-tier distribution, label-over-value stat rows (portrait idiom), overlay teaser |
| B03 | FRAMEWORK | manim | GRAPHIC | B03_FloorCeilingDefined (scenes.py) | 20.59s | FLOOR EFFECT / CEILING EFFECT cards STACKED (DOWN), not side-by-side as in landscape |
| B04 | WORKED-EXAMPLE | manim | GRAPHIC | B04_FloorMeetsBoundary (scenes.py) | 22.22s | Real K1 code, narrower code lines wrapped for portrait width |
| B05 | FALSIFIABILITY | manim | GRAPHIC | B05_RareVsImpossible (scenes.py) | 26.42s | Real demo results, two scenario panels stacked (same arrangement as landscape, narrower) |
| B06 | REAL-WORLD-NOTE | manim | GRAPHIC | B06_RealWorldNote (scenes.py) | 25.78s | Three citation cards stacked (same arrangement as landscape, narrower) |
| B07 | SCAFFOLDED-TASK | manim | GRAPHIC | B07_AuditChecklist (scenes.py) | 20.18s | 3-step checklist, narrower checkboxes |
| B08 | TAKEAWAY | manim | GRAPHIC | B08_Statement (scenes.py) | 9.07s | Statement card, lines re-wrapped for portrait width |
| B09 | SIGN-OFF | manim | GRAPHIC | B09_BrandOutro (scenes.py) | 1.51s | @HumanitariansAI brand card, narrower frame |

## Portrait-specific build note
`vertical/scenes.py` sets `config.frame_height = 8.0; config.frame_width = config.frame_height *
(config.pixel_width / config.pixel_height)` at import time whenever a portrait pixel resolution is
detected — Manim does NOT auto-derive `config.frame_width` from a portrait `-r` resolution on its
own, and this was checked explicitly before rendering, per this project's house rule (see that
file's own module docstring and `BUILD-LOG.md`).

## Lane summary
Same house-style helpers (`PALETTE`, `T()`, `fit()`, `panel()`, `box_around()`, `stat_row()`,
`metric_panel()`, `code_block()`) as `../scenes.py`, re-tuned for a narrower, taller canvas
(`MAX_W = 3.4`, stacked label-over-value rows instead of label-beside-value, side-by-side cards
turned into a stacked DOWN list). Same sourcing, same claims, same `verification/floor_effect_demo.py`
real demo as the landscape master — only the composition differs per aspect. See `../SHOTLIST.md`
for the full per-beat content rationale (not repeated here).

## QC status
GATE V run directly against the real vertical deliverable
(`../deliverables/vertical/FloorEffects_SaiPranaviJ.mp4`), never a review slate — see
`../BUILD-LOG.md` for the full numbers and the explicit review-slate-vs-true-master distinction.
