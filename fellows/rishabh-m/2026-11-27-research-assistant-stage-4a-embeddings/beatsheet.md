# Words Aren't Tokens — Beat Sheet

**Title:** Words Aren't Tokens
**Slug:** research-assistant-part-11
**Stage:** AI Research Assistant — Stage 4A, chunks and embeddings (Nov 23–27)
**Channel:** claude-hai · **Persona:** Rishabh · **Register:** Plain · **Voice:** Kokoro `af_sarah`
**Format:** ai-explainer (16:9 long cut) + purpose-authored 9:16 Short (its own beat sheet, never a crop)

Source: `personal/Documentation/Stage 4 - Hybrid Search.md` (Part 4A) and commits `233b7b2`…`c0e8dda`. Both cuts render from `beat_sheet.json` at true 4K. Durations are Kokoro-measured (`actual_duration_s`, including the 1 s hold between beats), not estimates.

## 16:9 — long cut (20 beats, 5:31 / 331.6s, 3840×2160)

| # | Act | Start | Dur | Pattern | What's on screen |
|---|---|---|---|---|---|
| B00 | OPEN | 0:00 | 15.1s | ClaudeComposerAsk | Cold open — composer ask, answered |
| B01 | OPEN | 0:15 | 14.1s | BrutalistHesitantWriter | Executive summary — written and corrected on screen |
| B02 | I — The Plan | 0:29 | 18.1s | AgenticPatternDiagram | Paper → chunks → local embeddings → vector index → search by meaning |
| B03 | II — Chunks | 0:47 | 19.7s | AgenticPatternDiagram | 56 Docling sections → 19 chunks |
| B04 | II — Chunks | 1:07 | 15.3s | ClaudeCodeFile | The real chunker body loop |
| B05 | III — The Model | 1:22 | 18.0s | AgenticPatternDiagram | nomic-embed-text vs mxbai-embed-large |
| B06 | III — The Model | 1:40 | 21.1s | AgenticPatternDiagram | Vectors vs BM25, per query |
| B07 | III — The Model | 2:01 | 14.7s | ClaudeCodeFile | The real embedding client guard |
| B08 | IV — Index And Indexer | 2:16 | 20.3s | AgenticPatternDiagram | Chunk index: one doc per chunk, lucene HNSW, cosine |
| B09 | IV — Index And Indexer | 2:36 | 19.2s | AgenticPatternDiagram | Indexer decisions |
| B10 | IV — Index And Indexer | 2:55 | 16.0s | AgenticPatternDiagram | First fill and real vector searches |
| B11 | V — Words Aren't Tokens | 3:11 | 18.4s | AgenticPatternDiagram | 40 PDFs: parse ~37 s each; embed 3.7 chunks/s |
| B12 | V — Words Aren't Tokens | 3:29 | 20.6s | AgenticPatternDiagram | |------| = 1 word, hundreds of tokens → red runs, blocked rebuilds |
| B13 | V — Words Aren't Tokens | 3:50 | 11.8s | ClaudeCodeFile | The real _TABLE_RULE filter |
| B14 | V — Words Aren't Tokens | 4:02 | 18.3s | ClaudeCodeFile | The real WriteResult: failed vs rejected |
| B15 | V — Words Aren't Tokens | 4:20 | 16.4s | AgenticPatternDiagram | Decision: no Alembic, no extra week |
| B16 | VI — When Not To | 4:37 | 12.3s | AgenticPatternDiagram | Short documents → embed whole; long ones → chunk |
| B17 | VII — Verdict | 4:49 | 11.6s | ClaudeVerdictArtifact | Verdict artifact page — seven rules |
| B18 | VII — Verdict | 5:01 | 25.7s | ClaudeComposerAsk | Handoff — the viewer's prompt |
| B19 | OUTRO | 5:26 | 4.8s | HaiTitleOutro | Title-restate outro |

## 9:16 — Short (8 beats, 1:06 / 66.2s, 2160×3840)

| # | Start | Dur | Pattern | What's on screen |
|---|---|---|---|---|
| S00 | 0:00 | 9.5s | ClaudeComposerAsk916 | composer ask; the answer lands |
| S01 | 0:09 | 7.4s | AgenticPatternDiagram916 | paper → chunks → embeddings → index |
| S02 | 0:16 | 6.7s | AgenticPatternDiagram916 | smaller won |
| S03 | 0:23 | 9.3s | AgenticPatternDiagram916 | they fail differently |
| S04 | 0:32 | 7.8s | AgenticPatternDiagram916 | words aren't tokens |
| S05 | 0:40 | 8.4s | AgenticPatternDiagram916 | rejected, not failed |
| S06 | 0:49 | 8.7s | AgenticPatternDiagram916 | time everything |
| S07 | 0:57 | 8.3s | HaiTitleOutro916 | title restates; watch next |
