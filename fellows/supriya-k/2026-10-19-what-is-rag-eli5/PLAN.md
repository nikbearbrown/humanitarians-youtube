# PLAN — what-is-rag-eli5 (cli-explainer)

**Status: APPROVED 2026-12-03.** Voice `af_bella` (Bella), persona none, narrator identity "Supriya".

## Decisions (Supriya, 2026-12-03)

1. **Metaphor:** a friend who answers from memory vs a librarian who looks it up first; pages on a
   shelf; an open-book test. No jargon in the narration.
2. **Toy demo:** four made-up pages; word-count page finder (stdlib); answers by the local
   `llama3.2` via ollama (free, temperature 0, seed 6). Real generation, so the proof beat is genuine.
   Revision = skip little words (changed from "bring two pages" before any code ran: raw counts tie).
3. **Title:** "What Is RAG?" · **Intro:** "…what RAG really is, explained like you're six."
4. **Pronunciation:** narration writes lowercase "rag" (Kokoro says the word); on screen "RAG".
5. **Full-length 9:16.** The 16:9 stays under ~175s. If measured audio exceeds ~170s, re-tighten.
6. **Bitrate:** `compile.py --vbitrate`, then ffprobe both masters. If low, **flag for Supriya** —
   no padding.
7. **Final filenames:** `2026-10-19-what-is-rag-eli5.mp4` (3840×2160) and
   `2026-10-19-what-is-rag-eli5-vertical.mp4` (2160×3840).

## Gates

1. Plan — **APPROVED** 2026-12-03.
2. Demo run (`py/*.out`, byte-identical re-run) — **done** 2026-12-03.
3. Narration + `FACTCHECK.md` + `PEDAGOGY.md` — **GATE P PASS** (Supriya, 2026-12-03; flags A–E no change).
4. Audio → measure. **Done 2026-12-03: 132.25s** (136.75s with the 4.5s endcard) → full-length 9:16.
   "rag" checked by Kokoro's own phonemes (/ɹæɡ/, the word) — **not yet listened to by a person**
   (local whisper is broken: numpy 2.3 vs numba).
5. `scenes.py` + test renders — done (`_sanity/`, 480p + native-res crops).
6. 16:9 — **done 2026-12-03:** `2026-10-19-what-is-rag-eli5.mp4` — 3840×2160, 132.25s, 24 fps,
   **1.62 Mbps video** — **Flagged, not padded — ACCEPTED as-is by Supriya 2026-12-03.** Gate B caught B01's stamp past the
   safe edge; Gate V caught B08/B09 edge-bleed and B11 outro underfill — all fixed. Outro scale
   **2.13** (2.0 = 49% fill, 2.1 = just under 55%, 2.15 bleeds the bottom). Gate V on the clean
   master: 0 BLOCKER / 0 MAJOR; every beat looked at.
7. 9:16 — **done 2026-12-03:** `2026-10-19-what-is-rag-eli5-vertical.mp4` — 2160×3840, 136.75s
   (full-length + 4.5s endcard; `shorts.py`: "under the cap → full reformat, no beats cut"), 24 fps,
   **1.74 Mbps video** — **Flagged, not padded — ACCEPTED as-is by Supriya 2026-12-03.** Portrait Manim in `short/scenes.py`
   (data/timing imported from `../scenes.py`); layout edge pulled to ±1.9 so strict Gate B passes.
   **Found by looking at native-res frames:** portrait small Text had broken Pango kerning
   ("H amsters", "ty p ically") → every portrait Text now built at 3× and scaled down (stand-in
   aware so Gate A still measures true size). Outro scale **1.8** (1.6 = 47% fill). END.png redrawn
   natively at 2160×3840 (shorts.py's 1080×1920 card held only a small handle; original kept as
   `short/media/END-1080x1920.orig.png`). Gate V on the clean master 0/0 (run.sh's Gate V on the
   `-slate` cut false-flags every portrait frame — known). Slate cuts and `mp4/` removed.

**Listen check (2026-12-03):** Supriya listened to the B00 intro — "rag" sounds correct and natural. No phonetic fix needed.
