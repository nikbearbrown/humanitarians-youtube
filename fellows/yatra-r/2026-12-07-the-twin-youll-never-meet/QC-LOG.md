# VISUAL QC — The Twin You'll Never Meet.

`yatra-the-twin-youll-never-meet` · frame-level pass per VISUAL QC LAW. Every entry comes from reading rendered PNGs.

Masters:
- `yatra-the-twin-youll-never-meet.mp4` · 3840×2160 · 161.17 s · 12/12 slots filled
- `short/yatra-the-twin-youll-never-meet-short.mp4` · 2160×3840 · 165.67 s · 13/13 slots (incl. 4.5 s silent endcard, regenerated natively at 2160×3840)

Both native 4K via `--scale=2` (every portrait beat probed at 2160×3840 before compile) — not upscaled (`_qc/crop4k.png`).

## Defects found at preview (stills) and fixed before the 4K render

| # | Beat | Aspect | Defect | Severity | Fix |
|---|---|---|---|---|---|
| 1 | B04 TwnMatch | both | "same music taste" label sat on the arc and a note glyph | MAJOR | label anchored to the arc's true apex, lifted clear |
| 2 | B08 TwnLimits | 16:9 | wrapped "reported" rows nearly touched the next row's source line | MAJOR | column widened 900→1000, type 42→40 so every row is one line |
| 3 | B07 TwnLesson | 16:9 | dead space under the two idea cards | MINOR (canvas fill) | cards enlarged (padding, 56px type, wider gap) |
| 4 | B02 TwnLaunch | 9:16 | feed label wrapped to two lines, misaligning the two columns | MINOR | label shortened to "Feeds, within hours" |
| 5 | B04 TwnMatch | 16:9 | name tags would cross the left SAFE edge | MAJOR (caught in layout math) | nodes inset 130px; tags 260px wide |

## Frames read
16:9: every beat at 15/50/90% (`_qc/sheet0-1.png`) + preview stills at 50/98% (`_qc/stills/`). 9:16: every beat at 50/93% + endcard (`short/_qc/sheetP.png`).

| # | Check | Result |
|---|---|---|
| 1 | Edge bleed / clipping | PASS |
| 2 | Title-safe margins | PASS — all Twn* scenes positioned from `SAFE` / `SAFE916` |
| 3 | Container overflow | PASS — long labels wrap inside their boxes |
| 4 | Collision | PASS after fixes 1–5 |
| 5 | Offscreen anchors | PASS |
| 6 | Legibility | PASS — smallest type 22px chip / 24px source at 1080p (×2 in 4K) |
| 7 | Brand bug | PASS — `@Yatra` on every Twn* beat (lower-right 16:9, lower-left 9:16), composer chip, outro, endcard |
| 8 | Aspect | PASS — native 3840×2160 and 2160×3840 |
| 9 | Canvas fill | PASS — portrait keeps content above y≈1440 (platform-UI keep-out) by design |

**Zero BLOCKER, zero MAJOR remaining.** No review markers visible in either master.

Citation audit: Under30CEO on B02, B07, B08 rows 1+4, verdict lines 1+4; Quartz on B04, B08 row 2, verdict line 2;
Technology Brief (paraphrased) on B05, B08 row 3, verdict line 3. B06 (from the human's arc, no source supplied) names no one and carries an illustrative note.

GATE T not shipped in this tree — substituted by the inspection above and the numeral sweep in FACTCHECK.md. Logged, not silently passed.
Advisory: compile.py `graphic` 12/12 over the ~40% pantry cap — same as every @Yatra episode.
