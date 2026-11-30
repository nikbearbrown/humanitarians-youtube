# SHOTLIST — The Chat That Remembered What You Forgot
## Total: 172.694s measured Kokoro audio (B00 silent) · 9 beats · all Manim, no pantry/toolkit assets

| Beat | Act | Lane | Medium | Source/Pattern | Duration | Notes |
|---|---|---|---|---|---|---|
| B00 | TITLE | manim | GRAPHIC | B00_TitleCard (scenes.py) | 4.10s | Silent title card: "The Chat That Remembered What You Forgot" + @HumanitariansAI, no narration |
| B01 | EXEC-SUMMARY | manim | GRAPHIC | B01_ExecSummary (scenes.py) | 18.84s | Personal-intro card: name + role + one-line plain-language summary, spoken |
| B02 | HOOK | manim | GRAPHIC | B02_SharedClientHook (scenes.py) | 28.46s | The singleton + `persist_directory=None` + chromadb `SharedSystemClient` caching mechanism — the arithmetic that guarantees a shared collection |
| B03 | SETUP | manim | GRAPHIC | B03_SingletonAndCall (scenes.py) | 23.78s | The real pre-fix `build_vectorstore()` rebuild call, the real `_rag_engine`/`get_rag_engine()` singleton, and the real `routers/chat.py` `ask_question()` call sequence, all verbatim |
| B04 | DISCOVERY-FIX | manim | GRAPHIC | B04_TwoLineFix (scenes.py) | 25.01s | The real two-line diff adding the `delete_collection` guard; `create_documents()`/chunking/embeddings, `query()`'s prompt+Ollama call, E1's 10-feed cap, and D1/F1's severity queries shown as deliberately kept |
| B05 | VERIFICATION | manim | GRAPHIC | B05_LeakVerificationTable (scenes.py) | 30.98s | The real before/after table from this session's own live chromadb/langchain harness run: pre-fix turn-2 count 2 (leaked) vs. post-fix turn-2 count 1 (no leak), 8/8 assertions pass |
| B06 | HONEST-LIMITS | manim | GRAPHIC | B06_HonestLimits (scenes.py) | 25.32s | 2 honest-limit cards, full weight: (1) no live running backend/HTTP session this round; (2) `source_distribution`'s own unaddressed 30-day window (flagged in F1) |
| B07 | TAKEAWAY | manim | GRAPHIC | B07_Statement (scenes.py) | 14.69s | Statement card: a "fresh" rebuild is only as fresh as the client underneath it |
| B08 | SIGN-OFF | manim | GRAPHIC | B08_BrandOutro (scenes.py) | 1.51s | @HumanitariansAI brand card, "explained with Claude Code", "in for Sai Pranavi J." — very short beat |

## Lane summary
- MANIM: all 9 beats, self-contained in this reel's own `scenes.py` (landscape) and
  `vertical/scenes.py` (native-portrait companion). No pantry stills, no Remotion components, no
  `brutalist/` toolkit changes.
- Style/palette/helpers (PALETTE, `T()`, `fit()`, `panel()`, `box_around()`) copied from this
  fellow's closest siblings, the F1 ("Weekly STEM video Engineering work: Weekly work video") and
  D1 (`2026-11-03-the-dashboard-that-disagreed-with-its-own-alerts`) reels (same fellow, same
  voice, same series, same toolkit version), for house-style consistency.
- Every quoted code line (B02/B03's mechanism and real code, B04's diff) and every count/result
  (B05's live-harness table) is verbatim from the real source files cited in `SOURCES.md`. Nothing
  paraphrased except the B01/B02/B06/B07 on-screen summary/statement cards, which are intentionally
  shorter restatements of their own spoken narration (same convention as every sibling reel); the
  spoken VO itself paraphrases code identifiers into plain English (see `FACTCHECK.md`) while the
  on-screen code/diff/table text stays verbatim throughout.
- B05 shows the full real before/after live-harness table together, per `FACTCHECK.md` item #6 and
  the Legibility Contract — this session's own `verification/verify_vectorstore_leak.py` run,
  matching `G1-VERIFICATION.md`'s own reported pre-fix/post-fix narrative exactly (turn-2 count 2
  with a reproduced leak vs. turn-2 count 1 with no leak).
- B06's two honest limits are stated at full weight, neither softened, per `FACTCHECK.md` items
  #7/#8 and house style.

## Vertical companion
`vertical/scenes.py` holds the native-portrait redesign of all 9 beats, built for `./art vertical`
— see that file's module docstring for the per-beat side-by-side -> stacked notes.

## QC status
See `BUILD-LOG.md` for GATE A/B/V results and per-beat visual-inspection findings from the render
pipeline.
