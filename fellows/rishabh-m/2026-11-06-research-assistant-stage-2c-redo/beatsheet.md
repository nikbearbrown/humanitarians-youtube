# Make The Checks Agree — Beat Sheet

**Title:** Make The Checks Agree
**Slug:** research-assistant-part-8
**Stage:** AI Research Assistant — Stage 2 redo, 2C: orchestration and operations, rebuilt (Nov 2–6)
**Channel:** claude-hai · **Persona:** Rishabh · **Register:** Plain · **Voice:** Kokoro `af_sarah`
**Format:** ai-explainer (16:9 long cut) + purpose-authored 9:16 Short (its own beat sheet, never a crop)

Source: `personal/Documentation/Stage 2 - Data Pipeline.md` (Part 2C; Wrap-Up) and commits `237659a`…`36fac5e`. Both cuts render from `beat_sheet.json` at true 4K. Durations are Kokoro-measured (`actual_duration_s`, including the 1 s hold between beats), not estimates.

## 16:9 — long cut (17 beats, 4:22 / 262.9s, 3840×2160)

| # | Act | Start | Dur | Pattern | What's on screen |
|---|---|---|---|---|---|
| B00 | OPEN | 0:00 | 15.3s | ClaudeComposerAsk | Cold open — composer ask, answered |
| B01 | OPEN | 0:15 | 13.2s | BrutalistHesitantWriter | Executive summary — written and corrected on screen |
| B02 | I — The Same Run, Again | 0:28 | 15.7s | AgenticPatternDiagram | 06:00 UTC → fetch 5 days → parse → prune → report |
| B03 | I — The Same Run, Again | 0:44 | 14.6s | ClaudeCodeFile | The real DAG params, pdf_limit nullable |
| B04 | II — The Red Path | 0:58 | 15.6s | AgenticPatternDiagram | Seems to hang → 30-min retry → Ctrl+Z suspends → kill by PID |
| B05 | II — The Red Path | 1:14 | 16.7s | AgenticPatternDiagram | Green run vs. red run |
| B06 | III — The API | 1:31 | 19.8s | ClaudeCodeFile | The real papers API test fixture |
| B07 | III — The API | 1:50 | 17.7s | AgenticPatternDiagram | Restarting API → JSONDecodeError; wait for /ping → real answers |
| B08 | IV — The Checks | 2:08 | 16.9s | AgenticPatternDiagram | pre-commit vs. make lint: different tools, same file |
| B09 | IV — The Checks | 2:25 | 15.1s | ClaudeCodeFile | The real .pre-commit-config.yaml |
| B10 | IV — The Checks | 2:40 | 17.5s | AgenticPatternDiagram | ruff · mypy · check-dags · tests · live request |
| B11 | V — Stage 2, Closed Again | 2:58 | 18.2s | ClaudeCodeFile | The real README section |
| B12 | V — Stage 2, Closed Again | 3:16 | 14.3s | AgenticPatternDiagram | End state of the Stage 2 redo |
| B13 | VI — When Not To | 3:30 | 12.3s | AgenticPatternDiagram | No original → just a rewrite; an original to compare → finds dropped fixes |
| B14 | VII — Verdict | 3:43 | 10.7s | ClaudeVerdictArtifact | Verdict artifact page — seven rules |
| B15 | VII — Verdict | 3:53 | 23.7s | ClaudeComposerAsk | Handoff — the viewer's prompt |
| B16 | OUTRO | 4:17 | 5.4s | HaiTitleOutro | Title-restate outro |

## 9:16 — Short (8 beats, 1:05 / 65.7s, 2160×3840)

| # | Start | Dur | Pattern | What's on screen |
|---|---|---|---|---|
| S00 | 0:00 | 10.6s | ClaudeComposerAsk916 | composer ask; the answer lands |
| S01 | 0:10 | 7.9s | AgenticPatternDiagram916 | 06:00 → fetch → parse → prune → report |
| S02 | 0:18 | 8.3s | AgenticPatternDiagram916 | it wasn't hanging |
| S03 | 0:26 | 6.1s | AgenticPatternDiagram916 | red stays red |
| S04 | 0:32 | 9.5s | AgenticPatternDiagram916 | two ways to lint |
| S05 | 0:42 | 7.9s | AgenticPatternDiagram916 | one set of tools |
| S06 | 0:50 | 6.4s | AgenticPatternDiagram916 | what each check covers |
| S07 | 0:56 | 9.2s | HaiTitleOutro916 | title restates; watch next |
