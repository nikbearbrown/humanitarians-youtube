# PLAN — from-rules-to-rag (cli-explainer)

**Status: APPROVED 2026-12-05.** Voice `af_bella` (Bella), persona none, narrator identity "Supriya".
Title "From Rules to RAG: A Short History". Third in the RAG run (after `what-is-rag-eli5`,
`why-rag-came-into-picture`).

## Decisions (Supriya, 2026-12-05)

1. **Depth brief:** no unexplained jargon, but each era's real mechanism and its specific failure; no
   "it got smarter". Six eras: rules (ELIZA 1966) → counts (IBM 1990) → word vectors (word2vec 2013) →
   attention (Transformer 2017) → scale (GPT-3 2020) → lookup (RAG 2020).
2. **Demos (approved):** one ELIZA rule rebuilt (`eliza_rule.py`); a bigram counter on NLTK's Treebank
   sample (`bigram.py`); real GloVe similarity (`vectors.py`, similarity only, no analogy); real BERT
   attention with disclosure (`attention.py`). No live demo for scale; RAG reuses the last reel's outputs.
3. **Length:** option (a): all six eras at full depth; tighten wording (not eras) if audio runs long.
4. **Intro:** "Hi, I am Supriya and this video is about how machines learned to choose the next word, from
   hand-written rules to rag."
5. **Full-length 9:16**, 16:9 under ~175s. **Bitrate:** `--vbitrate 40M`, ffprobe, flag if low; no padding.
6. **Final filenames:** `2026-11-02-from-rules-to-rag.mp4` (3840×2160) and
   `2026-11-02-from-rules-to-rag-vertical.mp4` (2160×3840).

## Gates

1. Plan — **APPROVED** 2026-12-05.
2. Demo run (`py/*.out`, byte-identical re-run) — **done** 2026-12-05.
3. Narration + `FACTCHECK.md` + `PEDAGOGY.md` — **GATE P PASS** (Supriya, 2026-12-05; D, E on-screen lines added; others no change).
4. Audio → measure. First pass 178.1s (over); tightened wording in B06, B07, B08, B10, B11, B12 (all eras kept)
   → **172.51s** (177.01s with the 4.5s endcard) → full-length 9:16.
5. `scenes.py` + test renders — done (`_sanity/`; Gates A/W/B clean; one Gate A warning on B04, "no shapes",
   from the stand-in not counting outline boxes; warnings don't block).
6. 16:9 — **done 2026-12-05:** `2026-11-02-from-rules-to-rag.mp4` — 3840×2160, 24 fps, 172.51s, **1.41 Mbps
   video** at `--vbitrate 40M` — **Flagged, not padded — ACCEPTED as-is by Supriya 2026-12-05.** Gate V 0/0 on the master.
7. 9:16 — **done 2026-12-05:** `2026-11-02-from-rules-to-rag-vertical.mp4` — 2160×3840, 24 fps, 177.01s
   (full length + endcard), **1.57 Mbps video** — **Flagged, not padded — ACCEPTED as-is by Supriya 2026-12-05.** Gate V 0/0 on the clean
   master. Outro scale 1.8 passed first time. END.png redrawn natively.

**Listen check (2026-12-05):** Supriya listened — "Eliza", "word to vec", "bert", "rag" and "López Obrador" all sound correct. No phonetic fix needed.
