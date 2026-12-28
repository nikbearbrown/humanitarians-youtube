# Grounded Or Silent — Beat Sheet

**Title:** Grounded Or Silent
**Slug:** research-assistant-part-13
**Stage:** AI Research Assistant — Stage 5A, generation and /ask (Dec 7–8)
**Channel:** claude-hai · **Persona:** Rishabh · **Register:** Plain · **Voice:** Kokoro `af_sarah`
**Format:** ai-explainer (16:9 long cut) + purpose-authored 9:16 Short (its own beat sheet, never a crop)

Source: `personal/Documentation/Stage 5 - Question Answering.md` (Part 5A) and commits `7d0d56b`…`6ccae24`. Both cuts render from `beat_sheet.json` at true 4K. Durations are Kokoro-measured (`actual_duration_s`, including the 1 s hold between beats), not estimates.

## 16:9 — long cut (19 beats, 5:23 / 323.8s, 3840×2160)

| # | Act | Start | Dur | Pattern | What's on screen |
|---|---|---|---|---|---|
| B00 | OPEN | 0:00 | 16.3s | ClaudeComposerAsk | Cold open — composer ask, answered |
| B01 | OPEN | 0:16 | 15.5s | BrutalistHesitantWriter | Executive summary — written and corrected on screen |
| B02 | I — Measure First | 0:31 | 21.5s | AgenticPatternDiagram | Code word hidden at the start of an 8,452-token prompt |
| B03 | I — Measure First | 0:53 | 21.9s | AgenticPatternDiagram | Three models on real RAG prompts |
| B04 | I — Measure First | 1:15 | 18.5s | AgenticPatternDiagram | CPU in Docker vs native Metal GPU |
| B05 | I — Measure First | 1:33 | 16.5s | AgenticPatternDiagram | Decisions from Step 1 |
| B06 | II — The Client | 1:50 | 18.5s | ClaudeCodeFile | The real cut-prompt safety net |
| B07 | II — The Client | 2:08 | 13.6s | AgenticPatternDiagram | Stream closed after 5 pieces → cancelled at the server |
| B08 | III — The Cold Load | 2:22 | 20.5s | AgenticPatternDiagram | 9.7 s cold load > 10 s timeout → load aborted, forever |
| B09 | IV — Prompt And Citations | 2:42 | 17.1s | AgenticPatternDiagram | Real token counts → budget at chars ÷ 3 |
| B10 | IV — Prompt And Citations | 3:00 | 20.1s | AgenticPatternDiagram | Three prompt variants, measured |
| B11 | IV — Prompt And Citations | 3:20 | 17.4s | ClaudeCodeFile | The real system prompt |
| B12 | V — The Real /ask | 3:37 | 15.0s | AgenticPatternDiagram | question → hybrid top 5 → prompt → generate → citations → answer |
| B13 | V — The Real /ask | 3:52 | 16.7s | AgenticPatternDiagram | Four live questions through POST /ask |
| B14 | V — The Real /ask | 4:09 | 17.7s | AgenticPatternDiagram | 503 · 502 · 504 · 500 |
| B15 | VI — When Not To | 4:26 | 15.8s | AgenticPatternDiagram | No usable GPU, or large-model reasoning → hosted; private + fast enough → local |
| B16 | VII — Verdict | 4:42 | 12.1s | ClaudeVerdictArtifact | Verdict artifact page — seven rules |
| B17 | VII — Verdict | 4:54 | 24.2s | ClaudeComposerAsk | Handoff — the viewer's prompt |
| B18 | OUTRO | 5:18 | 4.9s | HaiTitleOutro | Title-restate outro |

## 9:16 — Short (8 beats, 1:02 / 62.3s, 2160×3840)

| # | Start | Dur | Pattern | What's on screen |
|---|---|---|---|---|
| S00 | 0:00 | 10.2s | ClaudeComposerAsk916 | composer ask; the answer lands |
| S01 | 0:10 | 7.7s | AgenticPatternDiagram916 | the context trap |
| S02 | 0:17 | 7.5s | AgenticPatternDiagram916 | grounded or silent |
| S03 | 0:25 | 6.8s | AgenticPatternDiagram916 | move it to the GPU |
| S04 | 0:32 | 7.0s | AgenticPatternDiagram916 | a timeout shorter than a start |
| S05 | 0:39 | 7.1s | AgenticPatternDiagram916 | no example with content |
| S06 | 0:46 | 7.5s | AgenticPatternDiagram916 | answer or refuse |
| S07 | 0:53 | 8.5s | HaiTitleOutro916 | title restates; watch next |
