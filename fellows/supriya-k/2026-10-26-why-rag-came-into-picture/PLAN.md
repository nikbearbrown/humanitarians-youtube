# PLAN — why-rag-came-into-picture (cli-explainer)

**Status: APPROVED 2026-12-04.** Voice `af_bella` (Bella), persona none, narrator identity "Supriya".
Companion to `what-is-rag-eli5` (that reel: how RAG works; this one: why it needed to exist).

## Decisions (Supriya, 2026-12-04)

1. **Motivation:** the original RAG paper's own stated problems (Lewis et al. 2020): memory can't easily
   be updated, answers can't show their source, and models may make things up. Its index hot-swap test
   (82 world leaders, 2016 vs 2018 Wikipedia) is the template for our demo.
2. **Demo:** a new small real demo (the hamster pages can't go out of date). Local `llama3.2` (training
   data ends Dec 2023, released Sept 25, 2024): "Who is the President of Mexico?" from memory → López
   Obrador (out of date); with a dated page + the rule → Claudia Sheinbaum; with the 2018 page →
   López Obrador again. Same code shape as last reel (`ask`, `RULE`).
3. **Page-wording sensitivity:** disclosed in `FACTCHECK.md` only, not in the narration.
4. **Hallucination:** cited from the paper only; the demo shows stale confidence, not invention.
5. **Title:** "Why RAG?" · **Intro:** "…why rag was invented, the problem with AI that only answers from
   memory." · narration writes lowercase "rag".
6. **Full-length 9:16.** The 16:9 stays under ~175s. If measured audio exceeds ~170s, re-tighten.
7. **Bitrate:** `compile.py --vbitrate`, then ffprobe both masters. If low, **flag for Supriya**; no
   padding.
8. **Final filenames:** `2026-10-26-why-rag-came-into-picture.mp4` (3840×2160) and
   `2026-10-26-why-rag-came-into-picture-vertical.mp4` (2160×3840).

## Gates

1. Plan — **APPROVED** 2026-12-04.
2. Demo run (`py/*.out`, byte-identical re-run) — **done** 2026-12-04.
3. Narration + `FACTCHECK.md` + `PEDAGOGY.md` — **GATE P PASS** (Supriya, 2026-12-04; flags A–H no change).
4. Audio → measure. **Done 2026-12-04: 155.28s** (159.78s with the 4.5s endcard) → full-length 9:16.
5. `scenes.py` + test renders — done (`_sanity/`, low-res + native-res crops; Gates A/W/B clean).
6. 16:9 — **done 2026-12-04:** `2026-10-26-why-rag-came-into-picture.mp4` — 3840×2160, 24 fps, 155.28s,
   **1.80 Mbps video** at `--vbitrate 40M` — **Flagged, not padded — ACCEPTED as-is by Supriya 2026-12-04.** Gate V 0/0 on the master.
   Fixes found by looking: B06 code card clipped (25 lines) → `rag.py` constants reordered so the excerpt is
   16 contiguous lines (outputs re-run, byte-identical); B01 small captions mis-spaced at 4K → built at 3×.
7. 9:16 — **done 2026-12-04:** `2026-10-26-why-rag-came-into-picture-vertical.mp4` — 2160×3840, 24 fps,
   159.78s (full length + 4.5s endcard), **1.92 Mbps video** — **Flagged, not padded — ACCEPTED as-is by Supriya 2026-12-04.** Gate V 0/0
   on the clean master (the `-slate` cut false-flags every portrait frame — known). Outro scale 2.3 (1.8
   underfilled at 43%: "Why RAG?" is shorter than last reel's title). END.png redrawn natively.

**Listen check (2026-12-04):** Supriya listened — "rag" and "López Obrador" both sound fine. No phonetic fix needed.
