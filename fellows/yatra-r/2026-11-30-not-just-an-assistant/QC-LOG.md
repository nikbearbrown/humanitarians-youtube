# VISUAL QC — Not Just an Assistant.

`yatra-not-just-an-assistant` · frame-level pass per VISUAL QC LAW. Every entry comes from reading rendered PNGs.

Masters:
- `yatra-not-just-an-assistant.mp4` · 3840×2160 · 152.79 s · 12/12 slots filled
- `short/yatra-not-just-an-assistant-short.mp4` · 2160×3840 · 157.29 s · 13/13 slots (incl. 4.5 s silent endcard, regenerated natively at 2160×3840)

Both native 4K via `--scale=2` — not upscaled. Full-resolution crop (`_qc/crop4k.png`) confirms clean type and cell edges.

## Defects found at preview (stills) and fixed before the 4K render

| # | Beat | Aspect | Defect | Severity | Fix |
|---|---|---|---|---|---|
| 1 | B05 LaTopics916 | 9:16 | two-line title ran into the first topic card | MAJOR | cards moved down 80px, card height/step tightened |
| 2 | B01 LaBluf | 16:9 | dead space under undersized numbered lines | MINOR | lines enlarged 76→86px, step 190→220 |
| 3 | B05 LaTopics | 16:9 | questions filled only the top half of each card | MINOR | question type 54→64px |

## Frames read
16:9: every beat at 15/50/90% (`_qc/sheet0-2.png`). 9:16: every beat at 50/93% + endcard (`short/_qc/sheetP0-2.png`).

| # | Check | Result |
|---|---|---|
| 1 | Edge bleed / clipping | PASS |
| 2 | Title-safe margins | PASS — all La* scenes positioned from `SAFE` / `SAFE916` |
| 3 | Container overflow | PASS — long labels wrap inside their boxes |
| 4 | Collision | PASS after fix 1 |
| 5 | Offscreen anchors | PASS |
| 6 | Legibility | PASS — smallest type 22px eyebrow/chip, 25px source line at 1080p (×2 in 4K) |
| 7 | Brand bug | PASS — `@Yatra` on every La* beat (lower-right 16:9, lower-left 9:16), composer chip, outro, endcard |
| 8 | Aspect | PASS — native 3840×2160 and 2160×3840 |
| 9 | Canvas fill | PASS — open left side of B02's chat window is the window's own empty space (user bubbles sit right, as in a chat app); verdict card (B09) mid-frame, standard |

**Zero BLOCKER, zero MAJOR remaining.** No review markers visible in either master.

Citation audit: The New York Times, via Best Productivity Resources, November 30, 2026 on B04 and B08 and in the verdict (B09); named in the B00 result lines and narrated in B04. "Reported" / "internal OpenAI document" shown on B04 and B08.

GATE T not shipped in this tree — substituted by the inspection above and the numeral sweep in FACTCHECK.md. Logged, not silently passed.
Advisory: compile.py `graphic` 12/12 over the ~40% pantry cap — same as every @Yatra episode.
