# VISUAL QC — Invisible, Not Removed.

`yatra-invisible-not-removed` · frame-level pass per VISUAL QC LAW. Every entry comes from reading rendered PNGs.

Masters:
- `yatra-invisible-not-removed.mp4` · 3840×2160 · 164.85 s · 12/12 slots filled
- `short/yatra-invisible-not-removed-short.mp4` · 2160×3840 · 169.35 s · 13/13 slots (incl. 4.5 s silent endcard, regenerated natively at 2160×3840)

Both native 4K via `--scale=2` — not upscaled (`_qc/crop4k.png`).

## Defects found and fixed before the 4K render

| # | Beat | Aspect | Defect | Severity | Fix |
|---|---|---|---|---|---|
| 1 | B04 InvReach | 16:9 | "not recommended" label under the rings would hit the source line | MAJOR (layout math) | rings re-centred (cy 560→530, R 290→280) |
| 2 | B01 InvBluf | both | headline would wrap into the lines / photo | MAJOR (layout math) | headline 140→120 (16:9), 120→100 (9:16) |
| 3 | B08 InvLimits | 9:16 | falsifier would run into the source line | MAJOR (layout math) | panels shortened; falsifier repositioned |
| 4 | B06 InvPage | 16:9 | second Page row touched the illustrative note | MINOR (layout math) | rows re-spaced |
| 5 | B04 InvReach | 9:16 | "Not recommended to new audiences" wrapped into the first step card | MAJOR (stills) | label full-width, single line |
| 6 | B07 InvCost | both | both cards left their lower halves empty | MINOR (canvas fill, stills) | thumbnails 260→350 (16:9), 200→270 (9:16) |
| 7 | B08 InvLimits | 16:9 | falsifier sat tight under the panels | MINOR (stills) | moved down 30px |

## Frames read
16:9: every beat at 15/50/92% (`_qc/m0-1.png`) + preview stills at 55/99%. 9:16: every beat at 50/93% + endcard (`_qc/mP.png`).

| # | Check | Result |
|---|---|---|
| 1 | Edge bleed / clipping | PASS |
| 2 | Title-safe margins | PASS — all Inv* scenes positioned from `SAFE` / `SAFE916` |
| 3 | Container overflow | PASS |
| 4 | Collision | PASS after fixes 1–7 |
| 5 | Offscreen anchors | PASS |
| 6 | Legibility | PASS — smallest type 22px chip / 25px source at 1080p (×2 in 4K) |
| 7 | Brand bug | PASS — `@Yatra` on every Inv* beat, composer chip, outro, endcard |
| 8 | Aspect | PASS — native 3840×2160 and 2160×3840 |
| 9 | Canvas fill | PASS — portrait keeps content above y≈1440 (platform-UI keep-out) by design |

**Zero BLOCKER, zero MAJOR remaining.** No review markers visible in either master.

Citation audit: TechCrunch, December 2, 2026 on B02, B04, B05, B06, B08 and every verdict line; named in B00's result lines.
B01 and B07 carry no source line (summary / the human's arc), as in earlier episodes.

GATE T not shipped in this tree — substituted by the inspection above and the numeral sweep in FACTCHECK.md. Logged, not silently passed.
Advisory: compile.py `graphic` 12/12 over the ~40% pantry cap — same as every @Yatra episode.
