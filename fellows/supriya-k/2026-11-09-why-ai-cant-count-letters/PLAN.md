# PLAN — why-ai-cant-count-letters (cli-explainer)

**Status: APPROVED 2026-12-05.** Voice `af_bella` (Bella), persona none, narrator identity "Supriya".
Title "Why AI Can't Count Letters". Same depth standard as `from-rules-to-rag`.

## Decisions (Supriya, 2026-12-05)

1. **Demo (approved):** three methods on 38 words (plain · spaced letters · one letter at a time), keeping
   the "spaced letters made it worse" twist. Real tokenizer read from the model's own file (`tokens.py`).
2. **Intro:** "Hi, I am Supriya and this video is about why AI can't count the letters in a word, and what it
   sees instead."
3. **Precision:** on-screen title as written; narration says "often" and gives 14/38 and 31/38.
4. **Full-length 9:16**, 16:9 under ~175s. **Bitrate:** `--vbitrate 40M`, ffprobe, flag if low; no padding.
5. **Final filenames:** `2026-11-09-why-ai-cant-count-letters.mp4` (3840×2160) and
   `2026-11-09-why-ai-cant-count-letters-vertical.mp4` (2160×3840).

## Gates

1. Plan — **APPROVED** 2026-12-05.
2. Demo run (`py/*.out`, byte-identical re-run) — **done** 2026-12-05.
3. Narration + `FACTCHECK.md` + `PEDAGOGY.md` — **GATE P PASS** (Supriya, 2026-12-05; A, E on-screen lines added; others no change).
4. Audio → measure: **156.16s** (433 words, 15 beats) — under the ceiling first time, no tightening; 160.66s with the
   4.5s endcard → full-length 9:16.
5. `scenes.py` + test renders — done (`_sanity/`; Gates A/W/B clean; Gate A warnings on B01/B11, "no shapes", from
   the stand-in; warnings don't block). Gate W misreads `move_to(aligned_edge=…)`, so left-aligned text uses a centre
   position plus `align_to` (same layout). Tiles are outline-only: pale fills tripped Gate V's contrast check.
6. 16:9 — **done 2026-12-05:** `2026-11-09-why-ai-cant-count-letters.mp4` — 3840×2160, 24 fps, 156.16s, **1.32 Mbps
   video** at `--vbitrate 40M` — **flagged, not padded; accepted as-is by Supriya 2026-12-05.** Gate V 0/0 on the master.
   Outro scale 1.75.
7. 9:16 — **done 2026-12-05:** `2026-11-09-why-ai-cant-count-letters-vertical.mp4` — 2160×3840, 24 fps, 160.66s
   (full length + endcard), **1.38 Mbps video** — **flagged, not padded; accepted as-is by Supriya 2026-12-05.** Gate V 0/0
   on the clean master. Outro scale 1.8. END.png redrawn natively.

**Listen check: OK (Supriya, 2026-12-05):** "llama three point two" and "S-T-R, A-W, berry".
