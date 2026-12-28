# Agreement Wins — Beat Sheet

**Title:** Agreement Wins
**Slug:** research-assistant-part-12
**Stage:** AI Research Assistant — Stage 4B, hybrid search (Nov 30 – Dec 2)
**Channel:** claude-hai · **Persona:** Rishabh · **Register:** Plain · **Voice:** Kokoro `af_sarah`
**Format:** ai-explainer (16:9 long cut) + purpose-authored 9:16 Short (its own beat sheet, never a crop)

Source: `personal/Documentation/Stage 4 - Hybrid Search.md` (Part 4B) and commits `ddb54fd`…`9000af0`. Both cuts render from `beat_sheet.json` at true 4K. Durations are Kokoro-measured (`actual_duration_s`, including the 1 s hold between beats), not estimates.

## 16:9 — long cut (19 beats, 5:01 / 301.4s, 3840×2160)

| # | Act | Start | Dur | Pattern | What's on screen |
|---|---|---|---|---|---|
| B00 | OPEN | 0:00 | 13.9s | ClaudeComposerAsk | Cold open — composer ask, answered |
| B01 | OPEN | 0:13 | 14.6s | BrutalistHesitantWriter | Executive summary — written and corrected on screen |
| B02 | I — Where Fusion Runs | 0:28 | 19.5s | AgenticPatternDiagram | Probes on the real chunk index |
| B03 | I — Where Fusion Runs | 0:48 | 16.8s | AgenticPatternDiagram | BM25 over papers + k-NN over chunks → RRF → papers |
| B04 | I — Where Fusion Runs | 1:04 | 14.4s | ClaudeCodeFile | The real reciprocal rank fusion |
| B05 | I — Where Fusion Runs | 1:19 | 16.2s | AgenticPatternDiagram | GNN: found by both → fused top 3 |
| B06 | II — The Endpoint | 1:35 | 18.1s | AgenticPatternDiagram | /search?mode=bm25|vector|hybrid |
| B07 | II — The Endpoint | 1:53 | 16.4s | AgenticPatternDiagram | Fixed window of 100, then page through it |
| B08 | II — The Endpoint | 2:09 | 17.1s | AgenticPatternDiagram | Ollama stopped: vector/hybrid 503 with a hint; bm25 200 |
| B09 | III — Tests | 2:26 | 17.1s | AgenticPatternDiagram | Three deliberate breakages → exactly one failing test each |
| B10 | IV — Let The Numbers Decide | 2:44 | 21.1s | AgenticPatternDiagram | Rule written before scoring |
| B11 | IV — Let The Numbers Decide | 3:05 | 13.4s | AgenticPatternDiagram | P@5: bm25 0.625 · vector 0.613 · hybrid 0.675 |
| B12 | IV — Let The Numbers Decide | 3:18 | 17.6s | AgenticPatternDiagram | Per-query: better on concepts, worse on exact topics |
| B13 | IV — Let The Numbers Decide | 3:36 | 17.8s | AgenticPatternDiagram | Hybrid default; two consequences handled |
| B14 | IV — Let The Numbers Decide | 3:54 | 15.0s | ClaudeCodeFile | The real default-only fallback |
| B15 | V — When Not To | 4:09 | 13.3s | AgenticPatternDiagram | One search clearly better → keep it; complementary + measured → fuse |
| B16 | VI — Verdict | 4:22 | 11.1s | ClaudeVerdictArtifact | Verdict artifact page — seven rules |
| B17 | VI — Verdict | 4:33 | 22.7s | ClaudeComposerAsk | Handoff — the viewer's prompt |
| B18 | OUTRO | 4:56 | 5.2s | HaiTitleOutro | Title-restate outro |

## 9:16 — Short (8 beats, 1:05 / 65.1s, 2160×3840)

| # | Start | Dur | Pattern | What's on screen |
|---|---|---|---|---|
| S00 | 0:00 | 10.6s | ClaudeComposerAsk916 | composer ask; the answer lands |
| S01 | 0:10 | 6.3s | AgenticPatternDiagram916 | two lists → fused by rank |
| S02 | 0:16 | 7.2s | AgenticPatternDiagram916 | agreement wins |
| S03 | 0:24 | 8.9s | AgenticPatternDiagram916 | fusion in the app |
| S04 | 0:33 | 5.9s | AgenticPatternDiagram916 | degrade, don't die |
| S05 | 0:38 | 7.8s | AgenticPatternDiagram916 | decide before you score |
| S06 | 0:46 | 9.2s | AgenticPatternDiagram916 | hybrid wins, modestly |
| S07 | 0:55 | 9.2s | HaiTitleOutro916 | title restates; watch next |
