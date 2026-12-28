# A Cache Needs No Migrations — Beat Sheet

**Title:** A Cache Needs No Migrations
**Slug:** research-assistant-part-7
**Stage:** AI Research Assistant — Stage 2 redo, 2A + 2B: ingestion and PDF processing without Alembic (Oct 26–30)
**Channel:** claude-hai · **Persona:** Rishabh · **Register:** Plain · **Voice:** Kokoro `af_sarah`
**Format:** ai-explainer (16:9 long cut) + purpose-authored 9:16 Short (its own beat sheet, never a crop)

Source: `personal/Documentation/Stage 2 - Data Pipeline.md` (Why Redo; Part 2A + 2B) and commits `f8ba3c7`…`707d8a1`. Both cuts render from `beat_sheet.json` at true 4K. Durations are Kokoro-measured (`actual_duration_s`, including the 1 s hold between beats), not estimates.

## 16:9 — long cut (18 beats, 4:50 / 290.2s, 3840×2160)

| # | Act | Start | Dur | Pattern | What's on screen |
|---|---|---|---|---|---|
| B00 | OPEN | 0:00 | 15.3s | ClaudeComposerAsk | Cold open — composer ask, answered |
| B01 | OPEN | 0:15 | 13.2s | BrutalistHesitantWriter | Executive summary — written and corrected on screen |
| B02 | I — Why Redo | 0:28 | 13.3s | AgenticPatternDiagram | arXiv → Postgres (a copy) → drop → re-ingest in minutes |
| B03 | I — Why Redo | 0:41 | 19.3s | AgenticPatternDiagram | Alembic's costs vs. create_all |
| B04 | I — Why Redo | 1:01 | 17.9s | ClaudeCodeFile | The real create_tables call in the ingest script |
| B05 | II — Built Twice | 1:19 | 17.3s | AgenticPatternDiagram | explore_alembic kept; main reset → each step rebuilt by hand |
| B06 | II — Built Twice | 1:36 | 17.3s | AgenticPatternDiagram | Two Stage 1 fixes the reset removed |
| B07 | III — Ingestion, Again | 1:53 | 16.2s | AgenticPatternDiagram | settings → parser → client → upsert → DAG |
| B08 | III — Ingestion, Again | 2:09 | 19.1s | ClaudeCodeFile | The real client test with arXiv's Content-Type header |
| B09 | III — Ingestion, Again | 2:28 | 18.9s | ClaudeCodeFile | The real version-aware upsert |
| B10 | IV — PDFs, Again | 2:47 | 20.1s | AgenticPatternDiagram | Docling in Airflow only; API image 416 MB |
| B11 | IV — PDFs, Again | 3:07 | 19.6s | AgenticPatternDiagram | restart vs. --build after DROP TABLE |
| B12 | IV — PDFs, Again | 3:27 | 16.6s | AgenticPatternDiagram | pending → parse → parsed / failed → retry |
| B13 | V — The Second Pass | 3:44 | 13.4s | AgenticPatternDiagram | First pass vs. redo |
| B14 | VI — When Not To | 3:57 | 12.8s | AgenticPatternDiagram | Copy of a source → drop it; anything you can't re-fetch → keep migrations |
| B15 | VII — Verdict | 4:10 | 10.3s | ClaudeVerdictArtifact | Verdict artifact page — seven rules |
| B16 | VII — Verdict | 4:20 | 24.3s | ClaudeComposerAsk | Handoff — the viewer's prompt |
| B17 | OUTRO | 4:44 | 5.3s | HaiTitleOutro | Title-restate outro |

## 9:16 — Short (9 beats, 1:24 / 84.1s, 2160×3840)

| # | Start | Dur | Pattern | What's on screen |
|---|---|---|---|---|
| S00 | 0:00 | 10.5s | ClaudeComposerAsk916 | composer ask; the answer lands |
| S01 | 0:10 | 7.9s | AgenticPatternDiagram916 | arXiv → Postgres → drop → re-ingest |
| S02 | 0:18 | 7.8s | AgenticPatternDiagram916 | Alembic's costs |
| S03 | 0:26 | 11.9s | AgenticPatternDiagram916 | create_all at every entry point |
| S04 | 0:38 | 7.1s | AgenticPatternDiagram916 | the reset found two bugs |
| S05 | 0:45 | 10.7s | AgenticPatternDiagram916 | a fake copies the real thing |
| S06 | 0:55 | 10.6s | AgenticPatternDiagram916 | Docling in Airflow only; API 416 MB |
| S07 | 1:06 | 9.2s | AgenticPatternDiagram916 | restart vs. rebuild |
| S08 | 1:15 | 8.4s | HaiTitleOutro916 | title restates; watch next |
