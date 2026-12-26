# Never Breaks A Request — Beat Sheet

**Title:** Never Breaks A Request
**Slug:** research-assistant-part-15
**Stage:** AI Research Assistant — Stage 6A, tracing and logs (Dec 22–23)
**Channel:** claude-hai · **Persona:** Rishabh · **Register:** Plain · **Voice:** Kokoro `af_sarah`
**Format:** ai-explainer (16:9 long cut) + purpose-authored 9:16 Short (its own beat sheet, never a crop)

Source: `personal/Documentation/Stage 6 - Observability.md` (Part 6A) and commits `358c2d9`…`d263bfe`. Both cuts render from `beat_sheet.json` at true 4K. Durations are Kokoro-measured (`actual_duration_s`, including the 1 s hold between beats), not estimates.

## 16:9 — long cut (22 beats, 6:58 / 418.4s, 3840×2160)

| # | Act | Start | Dur | Pattern | What's on screen |
|---|---|---|---|---|---|
| B00 | OPEN | 0:00 | 18.2s | ClaudeComposerAsk | Cold open — composer ask, answered |
| B01 | OPEN | 0:18 | 17.7s | BrutalistHesitantWriter | Executive summary — written and corrected on screen |
| B02 | I — The Bigger Model | 0:35 | 22.9s | AgenticPatternDiagram | Citation support: 3B vs 8B vs the bar |
| B03 | I — The Bigger Model | 0:58 | 17.6s | AgenticPatternDiagram | The 8B's misses, by kind |
| B04 | I — The Bigger Model | 1:16 | 17.8s | AgenticPatternDiagram | The decision — keep the 3B; the passage check gets its own section |
| B05 | II — One ID Per Request | 1:34 | 19.6s | AgenticPatternDiagram | One request ID, fanned out to logs, header and trace |
| B06 | II — One ID Per Request | 1:53 | 19.9s | ClaudeCodeFile | The real middleware — the summary line in finally |
| B07 | II — One ID Per Request | 2:13 | 18.6s | AgenticPatternDiagram | Why the fallback flag rides on request.state |
| B08 | III — Langfuse, Measured | 2:32 | 21.0s | AgenticPatternDiagram | Langfuse's idle memory against a bar set first |
| B09 | III — Langfuse, Measured | 2:53 | 22.1s | AgenticPatternDiagram | Three collisions in the official compose file |
| B10 | III — Langfuse, Measured | 3:15 | 19.3s | AgenticPatternDiagram | ClickHouse logging itself; capped |
| B11 | III — Langfuse, Measured | 3:34 | 19.2s | AgenticPatternDiagram | Three health states for tracing |
| B12 | IV — The Trace | 3:53 | 18.9s | AgenticPatternDiagram | The trace tree of one /ask |
| B13 | IV — The Trace | 4:12 | 19.0s | AgenticPatternDiagram | Where a cold answer's time goes |
| B14 | IV — The Trace | 4:31 | 21.2s | AgenticPatternDiagram | The stream's three endings |
| B15 | V — Never Breaks | 4:52 | 20.5s | AgenticPatternDiagram | The test written first, and failing |
| B16 | V — Never Breaks | 5:13 | 19.6s | ClaudeCodeFile | The real guard — a failed start becomes a no-op step |
| B17 | V — Never Breaks | 5:33 | 20.4s | AgenticPatternDiagram | The second gap, closed |
| B18 | V — Never Breaks | 5:53 | 16.2s | AgenticPatternDiagram | When not to — the planned fallback |
| B19 | VI — Verdict | 6:09 | 13.1s | ClaudeVerdictArtifact | Verdict artifact page — seven rules |
| B20 | VI — Verdict | 6:22 | 30.2s | ClaudeComposerAsk | Handoff — the viewer's prompt |
| B21 | OUTRO | 6:52 | 5.5s | HaiTitleOutro | Title-restate outro |

## 9:16 — Short (7 beats, 0:58 / 58.9s, 2160×3840)

| # | Act | Start | Dur | Pattern | What's on screen |
|---|---|---|---|---|---|
| S00 | SHORT | 0:00 | 10.1s | ClaudeComposerAsk916 | composer ask; the answer lands |
| S01 | SHORT | 0:10 | 8.0s | AgenticPatternDiagram916 | bigger model, same score |
| S02 | SHORT | 0:18 | 7.3s | AgenticPatternDiagram916 | one ID everywhere |
| S03 | SHORT | 0:25 | 8.7s | AgenticPatternDiagram916 | idle isn't idle |
| S04 | SHORT | 0:34 | 7.7s | AgenticPatternDiagram916 | cold is mostly reading |
| S05 | SHORT | 0:41 | 8.5s | AgenticPatternDiagram916 | test the promise |
| S06 | SHORT | 0:50 | 8.6s | HaiTitleOutro916 | title restates; watch next |
