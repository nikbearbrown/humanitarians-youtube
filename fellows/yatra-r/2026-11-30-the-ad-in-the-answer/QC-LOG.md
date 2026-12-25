# VISUAL QC — The Ad in the Answer.

`yatra-the-ad-in-the-answer` · frame-level pass per VISUAL QC LAW. Every entry comes from reading rendered PNGs.

Masters:
- `yatra-the-ad-in-the-answer.mp4` · 3840×2160 · 152.46 s · 12/12 slots filled
- `short/yatra-the-ad-in-the-answer-short.mp4` · 2160×3840 · 156.96 s · 13/13 slots (incl. 4.5 s silent endcard, regenerated natively at 2160×3840)

Both native 4K via `--scale=2` — not upscaled (`_qc/crop4k.png`).

## Defects found at preview (stills) and fixed before the 4K render

| # | Beat | Aspect | Defect | Severity | Fix |
|---|---|---|---|---|---|
| 1 | B02 AnsReach | 16:9 | source line ran into the results-page card | MAJOR | page card shortened 720→630 |
| 2 | B04 AnsInside | 16:9 | sketch stamp overlapped the answer card's bottom | MAJOR | card 600→520; page ad slots 280→240 |
| 3 | B04 AnsInside916 | 9:16 | sketch stamp overlapped the "around the page" ad boxes | MAJOR | card 700→600, boxes 110→100, stamp moved |
| 4 | B05 AnsSpread916 | 9:16 | two-line title ran into the surface chips | MAJOR | chips and ring centre moved down; ring radius 300→260 |
| 5 | B07 AnsPrice | both | tag's hole touched the PRICE chip | MINOR | tag content padded down |

## Frames read
16:9: every beat at 15/50/90% (`_qc/sheet0-2.png`). 9:16: every beat at 50/93% + endcard (`short/_qc/sheetP0-2.png`).

| # | Check | Result |
|---|---|---|
| 1 | Edge bleed / clipping | PASS |
| 2 | Title-safe margins | PASS — all Ans* scenes positioned from `SAFE` / `SAFE916` |
| 3 | Container overflow | PASS — long labels wrap inside their boxes |
| 4 | Collision | PASS after fixes 1–5 |
| 5 | Offscreen anchors | PASS |
| 6 | Legibility | PASS — smallest type 20px chip, 24px per-item source at 1080p (×2 in 4K) |
| 7 | Brand bug | PASS — `@Yatra` on every Ans* beat (lower-right 16:9, lower-left 9:16), composer chip, outro, endcard |
| 8 | Aspect | PASS — native 3840×2160 and 2160×3840 |
| 9 | Canvas fill | PASS — open space right of B06's doors and under B08's ledger (portrait) judged acceptable; verdict card (B09) standard |

**Zero BLOCKER, zero MAJOR remaining.** No review markers visible in either master.

Citation audit: Peec AI, April 2026 on B02, B08 and verdict line 1; Read About AI, November 30, 2026 on B04, B05, B08 and verdict line 2. The two sources never share a line.

GATE T not shipped in this tree — substituted by the inspection above and the numeral sweep in FACTCHECK.md. Logged, not silently passed.
Advisory: compile.py `graphic` 12/12 over the ~40% pantry cap — same as every @Yatra episode.
