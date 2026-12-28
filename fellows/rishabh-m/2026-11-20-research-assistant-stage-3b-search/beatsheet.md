# Measure Before You Tune — Beat Sheet

**Title:** Measure Before You Tune
**Slug:** research-assistant-part-10
**Stage:** AI Research Assistant — Stage 3B: keyword search, tested and measured (Nov 16–20)
**Channel:** claude-hai · **Persona:** Rishabh · **Register:** Plain · **Voice:** Kokoro `af_sarah`
**Format:** ai-explainer (16:9 long cut) + purpose-authored 9:16 Short (its own beat sheet, never a crop)

Source: `personal/Documentation/Stage 3 - Keyword Search.md` (Part 3B, Steps 7–12; Stage 3 Wrap-Up) and commits `57ef997`…`578d8cd`. Both cuts render from `beat_sheet.json` at true 4K. Durations are Kokoro-measured (`actual_duration_s`, including the 1 s hold between beats), not estimates.

## 16:9 — long cut (19 beats, 5:28 / 328.9s, 3840×2160)

| # | Act | Start | Dur | Pattern | What's on screen |
|---|---|---|---|---|---|
| B00 | OPEN | 0:00 | 15.8s | ClaudeComposerAsk | Cold open — composer ask, answered |
| B01 | OPEN | 0:15 | 14.5s | BrutalistHesitantWriter | Executive summary — written and corrected on screen |
| B02 | I — The Query | 0:30 | 17.7s | AgenticPatternDiagram | Request → validate → build → OpenSearch → parse |
| B03 | I — The Query | 0:48 | 16.8s | ClaudeCodeFile | The real query builder: weighted fields, must vs. filter |
| B04 | I — The Query | 1:04 | 18.5s | AgenticPatternDiagram | Three ways to write Sep 4 → all count 198 |
| B05 | II — The Reply | 1:23 | 18.1s | AgenticPatternDiagram | Title match → highlights; author-only match → none; date sort keeps _score |
| B06 | III — The Endpoint | 1:41 | 17.0s | ClaudeCodeFile | The real /search route: two 503s, everything else a 500 |
| B07 | III — The Endpoint | 1:58 | 22.0s | AgenticPatternDiagram | Bad input → 422; alias removed → 503; OpenSearch stopped → 503 |
| B08 | III — The Endpoint | 2:20 | 19.9s | ClaudeCodeFile | The real search API test: 422 and search never called |
| B09 | IV — The Measurement | 2:40 | 19.4s | AgenticPatternDiagram | 16 queries → 5 variants → pool top 5 → judge → P@5 · MRR |
| B10 | IV — The Measurement | 2:59 | 19.5s | ClaudeCodeFile | The real judgments file: judged_by says Claude |
| B11 | IV — The Measurement | 3:19 | 18.1s | AgenticPatternDiagram | Five variants scored: P@5 · MRR |
| B12 | IV — The Measurement | 3:37 | 19.8s | AgenticPatternDiagram | Fuzzy, title ×5, all terms: each rejected with its number |
| B13 | V — Stage 3, Done | 3:56 | 20.0s | AgenticPatternDiagram | Acronyms and concepts: keyword search's limits |
| B14 | V — Stage 3, Done | 4:17 | 17.3s | AgenticPatternDiagram | End state of Stage 3 |
| B15 | VI — When Not To | 4:34 | 15.0s | AgenticPatternDiagram | A clear loss → reject; a 0.03 lead → not evidence yet |
| B16 | VII — Verdict | 4:49 | 9.0s | ClaudeVerdictArtifact | Verdict artifact page — seven rules |
| B17 | VII — Verdict | 4:58 | 25.9s | ClaudeComposerAsk | Handoff — the viewer's prompt |
| B18 | OUTRO | 5:24 | 4.7s | HaiTitleOutro | Title-restate outro |

## 9:16 — Short (8 beats, 1:12 / 72.9s, 2160×3840)

| # | Start | Dur | Pattern | What's on screen |
|---|---|---|---|---|
| S00 | 0:00 | 10.2s | ClaudeComposerAsk916 | composer ask; the answer lands |
| S01 | 0:10 | 9.3s | AgenticPatternDiagram916 | pure at both ends |
| S02 | 0:19 | 9.9s | AgenticPatternDiagram916 | 16 queries → 5 variants → pool 115 → P@5 · MRR |
| S03 | 0:29 | 8.5s | AgenticPatternDiagram916 | need → title + abstract → blind → Claude judges |
| S04 | 0:37 | 9.4s | AgenticPatternDiagram916 | five variants scored |
| S05 | 0:47 | 7.5s | AgenticPatternDiagram916 | fuzzy → RAG fell to 0.4 → rejected |
| S06 | 0:54 | 9.6s | AgenticPatternDiagram916 | acronyms · concepts |
| S07 | 1:04 | 8.5s | HaiTitleOutro916 | title restates; watch next |
