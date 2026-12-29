# VISUAL QC — The Model Who Isn't There.

`yatra-the-model-who-isnt-there` · frame-level pass per VISUAL QC LAW. Every entry comes from reading rendered PNGs.

Masters:
- `yatra-the-model-who-isnt-there.mp4` · 3840×2160 · 156.16 s · 12/12 slots filled
- `short/yatra-the-model-who-isnt-there-short.mp4` · 2160×3840 · 160.66 s · 13/13 slots (incl. silent endcard regenerated natively at 2160×3840)

Both native 4K via `--scale=2`, not upscaled.

## Defects found and fixed before the 4K render (preview stills)
| # | Beat | Aspect | Defect | Severity | Fix |
|---|---|---|---|---|---|
| 1 | B01 MdlBluf | 16:9 | model cards left the lower third empty | MINOR (canvas fill) | cards 520→640 tall |
| 2 | B02 MdlFeed | 16:9 | feed grid undersized; test panel figures small | MINOR (canvas fill) | cards 220×270→245×300; panel figures 150×180→200×250 |
| 3 | B02 MdlFeed | 16:9 | source line touched the QC label | MAJOR (collision) | source moved to SAFE.b−42 |
| 4 | B05 MdlDemand | 16:9 | flow figures small; dead space under demand cards | MINOR (canvas fill) | figures 260×330→300×390; cards re-spaced |

## Render incidents
- 9:16 B08, B10, B11 hit Remotion's 120 s frame timeout while the machine was under heavy load (load avg ~45–60 on 8 cores, ~300 MB free RAM). Re-rendered one at a time; all OK. No scene code change.

## Frames read
16:9: every beat at 15/50/92% (`_qc/m0.png`, `_qc/m1.png`). 9:16: every beat at 50/93% + endcard (`_qc/mP.png`).

| # | Check | Result |
|---|---|---|
| 1 | Edge bleed / clipping | PASS |
| 2 | Title-safe margins | PASS — Mdl* scenes positioned from `SAFE` / `SAFE916` |
| 3 | Container overflow | PASS |
| 4 | Collision | PASS (after fix 3) |
| 5 | Offscreen anchors | PASS |
| 6 | Legibility | PASS |
| 7 | Brand bug (@Yatra) | PASS — lower-right 16:9, lower-left under content 9:16 |
| 8 | Aspect | PASS — 3840×2160 / 2160×3840 |
| 9 | Canvas fill | PASS (after fixes 1, 2, 4) |

0 BLOCKER · 0 MAJOR remaining.
