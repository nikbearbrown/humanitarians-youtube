# Count What Landed — Beat Sheet

**Title:** Count What Landed
**Slug:** research-assistant-part-9
**Stage:** AI Research Assistant — Stage 3A, indexing (Nov 9–13)
**Channel:** claude-hai · **Persona:** Rishabh · **Register:** Plain · **Voice:** Kokoro `af_sarah`
**Format:** ai-explainer (16:9 long cut) + purpose-authored 9:16 Short (its own beat sheet, never a crop)

Source: `personal/Documentation/Stage 3 - Keyword Search.md` (Part 3A) and commits `0afe7ea`…`70ba895`. Both cuts render from `beat_sheet.json` at true 4K. Durations are Kokoro-measured (`actual_duration_s`, including the 1 s hold between beats), not estimates.

## 16:9 — long cut (18 beats, 4:46 / 286.8s, 3840×2160)

| # | Act | Start | Dur | Pattern | What's on screen |
|---|---|---|---|---|---|
| B00 | OPEN | 0:00 | 15.6s | ClaudeComposerAsk | Cold open — composer ask, answered |
| B01 | OPEN | 0:15 | 13.0s | BrutalistHesitantWriter | Executive summary — written and corrected on screen |
| B02 | I — The Setup | 0:28 | 17.5s | AgenticPatternDiagram | Postgres → indexed_at queue → bulk indexer → alias → versioned index |
| B03 | I — The Setup | 0:46 | 17.1s | AgenticPatternDiagram | Renamed env var: compose unsaved → containers use localhost |
| B04 | II — The Mapping | 1:03 | 19.1s | AgenticPatternDiagram | _analyze on real text: english for titles, standard for authors |
| B05 | II — The Mapping | 1:22 | 14.7s | ClaudeCodeFile | The real strict mapping |
| B06 | III — Keeping In Sync | 1:37 | 14.5s | ClaudeCodeFile | The real optimistic mark_indexed update |
| B07 | III — Keeping In Sync | 1:51 | 21.0s | AgenticPatternDiagram | DROP TABLE silently failed → old table kept → query fails |
| B08 | III — Keeping In Sync | 2:12 | 19.0s | AgenticPatternDiagram | Bulk indexer runs: 800 → 803 → 1 |
| B09 | III — Keeping In Sync | 2:31 | 18.2s | AgenticPatternDiagram | ingest → index_papers ‖ process_pdfs → prune → report |
| B10 | IV — The Rebuild | 2:49 | 18.3s | AgenticPatternDiagram | Blue-green rebuild: new → copy → count → swap → catch up → delete |
| B11 | IV — The Rebuild | 3:08 | 19.2s | AgenticPatternDiagram | The empty-index swap: sent 803, landed 0 |
| B12 | IV — The Rebuild | 3:27 | 13.9s | ClaudeCodeFile | The real count check before the swap |
| B13 | IV — The Rebuild | 3:41 | 14.2s | AgenticPatternDiagram | Unsaved fix → loop over an always-truthy mock → hang |
| B14 | V — When Not To | 3:55 | 12.5s | AgenticPatternDiagram | Nobody searching → delete and recreate; readers during rebuild → blue-green |
| B15 | VI — Verdict | 4:08 | 11.1s | ClaudeVerdictArtifact | Verdict artifact page — seven rules |
| B16 | VI — Verdict | 4:19 | 21.8s | ClaudeComposerAsk | Handoff — the viewer's prompt |
| B17 | OUTRO | 4:41 | 5.7s | HaiTitleOutro | Title-restate outro |

## 9:16 — Short (8 beats, 0:57 / 57.2s, 2160×3840)

| # | Start | Dur | Pattern | What's on screen |
|---|---|---|---|---|
| S00 | 0:00 | 9.2s | ClaudeComposerAsk916 | composer ask; the answer lands |
| S01 | 0:09 | 6.1s | AgenticPatternDiagram916 | Postgres → queue → index |
| S02 | 0:15 | 7.8s | AgenticPatternDiagram916 | ask the analyzer |
| S03 | 0:23 | 6.5s | AgenticPatternDiagram916 | mark what you read |
| S04 | 0:29 | 6.3s | AgenticPatternDiagram916 | build, then swap |
| S05 | 0:35 | 7.4s | AgenticPatternDiagram916 | swapped to empty |
| S06 | 0:43 | 5.2s | AgenticPatternDiagram916 | count, then swap |
| S07 | 0:48 | 8.7s | HaiTitleOutro916 | title restates; watch next |
