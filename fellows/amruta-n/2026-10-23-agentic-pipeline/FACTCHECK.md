# FACTCHECK — agentic-pipeline-week-6

Status: **GATE F OPEN — pending author sign-off (2026-10-29).**

Verified by Claude against `beat_sheet.json` (verbatim props + narration) **and
against the underlying repository**: `githubbss/runway-risk-scorer-Agentic-Pipeline`,
commit `b8d8ecd` "Sprint 6: DuckDB run storage + per-brief confidence + risk trend view",
file `storage/store_runs.py`, data `data/deduped/signals.json`.

**What was run.** The repo's own `brief_confidence()` was imported and called on
`data/deduped/signals.json` (no DuckDB needed for that function). It returned **17**.
Signal count, validated count and distress count were computed from the same file.
**What was NOT run.** `--store` / `--trend` (DuckDB is not installed in this Python, and
nothing was installed). `data/runs.duckdb` exists (2026-10-29 21:28) but was not opened,
so the run id `20261030-012829` is author-attested.

## Verdict key

| Label | Meaning |
|---|---|
| ✅ VERIFIED | Checked against the beat sheet, the repo source, or a local run. Claim holds. |
| ⚠️ AUTHOR-ATTESTED | First-person claim about the author's own run/process. Outside Claude's verification. |
| 📝 NOTE | Holds, with a caveat worth the author's attention. |

## Rows

| # | Beat | Claim (as spoken / shown) | Verdict | Basis |
|---|------|---------------------------|---------|-------|
| 1 | B00 | Greeting "Hello, this is Amruta"; SPRINT 6 · STORAGE & TREND | ✅ VERIFIED | `metadata.hello` = B00 `greeting`; commit `b8d8ecd` subject |
| 2 | B00 | "For five weeks my pipeline … produce a brief" | ✅ VERIFIED | Sprints 1–5 in git log; Sprint 5 `score_signals` produces briefs |
| 3 | B01 | Each run's result vanished; next run started from scratch | ✅ VERIFIED | Module docstring: "Until now, each pipeline run's results vanished when the program ended" |
| 4 | B02 | Persist every run to DuckDB | ✅ VERIFIED | `duckdb.connect("data/runs.duckdb")`, `CREATE TABLE runs`, `INSERT` per signal |
| 5 | B02 | "Not a dashboard, not fancy charts yet" | ✅ VERIFIED | Docstring: "It does NOT build a dashboard (that's Sprint 7). Plain text output" |
| 6 | B03 | Formula: avg × (0.5 + 0.5·validated_frac) × min(n/3, 1) | ✅ VERIFIED | `brief_confidence()`, exact match (pane is pseudo-code; real code rounds) |
| 7 | B03 | Pulled DOWN by few validated and by few signals | ✅ VERIFIED | Both factors ≤ 1 and fall with validated_frac / n |
| 8 | B04 | "openai: 3 signals, brief confidence 17/100" | ✅ VERIFIED | **Recomputed**: scores 70/20/10 → avg 33.3 × 0.5 × 1.0 = 16.7 → `round` = 17 |
| 9 | B04 | Trend row: signals 3 · validated 0 · distress 1 | ✅ VERIFIED | 3 signals, all `openai`; 0 with `validated_by`; 1 `executive_change` (in the distress set) |
| 10 | B04 | Run id `20261030-012829` | ⚠️ AUTHOR-ATTESTED | Stored in `runs.duckdb`, not opened. Format matches `utcnow().strftime("%Y%m%d-%H%M%S")` (UTC, which is why it reads 10-30) |
| 11 | B04 / B05 | "almost none of those signals are human-validated" / "(almost nothing validated yet)" | 📝 NOTE | The actual count is **zero** of 3. "Almost" understates it slightly; B05's "the human hasn't confirmed anything yet" is exact. Left unchanged |
| 12 | B05 | "Round it up … a reassuring seventy" | ✅ VERIFIED | Presented as a hypothetical temptation, not a result |
| 13 | B05 | Trend view ends by handing judgment to a person | ✅ VERIFIED | `trend()` prints "A human still judges it. HALT-AWAITING-HUMAN" |
| 14 | BOUT | "Next week: hardening everything, and writing down plainly what this pipeline does and doesn't do" | ⚠️ AUTHOR-ATTESTED · 📝 | Forward plan. 📝 The Sprint 6 docstring names Sprint 7 as the **dashboard**, and week 5's outro promised this same "hardening" step for this week. Worth confirming which is next |
| 15 | BOUT | Outro handle `@HumanitariansAI` | ✅ VERIFIED — **pattern changed** | Sheet named `ClaudeTitleOutro` (hardcodes `@NikBearBrown`). Swapped to `HaiTitleOutro`, as in weeks 4–5 |

## Copy changes

- BOUT `pattern`: `ClaudeTitleOutro` → `HaiTitleOutro` (reel copy only; props untouched).
  Requested by the author 2026-10-29.
- BVDT `artifactLines` rewritten as fuller sentences so the card clears the 55% fill check
  (it underfilled at 45%, then 53%). Each line maps to existing rows: line 1 ↔ rows 2–3,
  line 2 ↔ row 4 (plus "instead of each run vanishing when it ends" ↔ row 3),
  line 3 ↔ rows 6–7, line 4 ↔ rows 8, 11–13 ("17/100 stays 17" ↔ row 8).
  No narration changed; no claims added.
- B05 `code` prop: three comment lines turned into real code (`confidence = 17`,
  `validated = 0`, `trend_ends = "HALT-AWAITING-HUMAN"`) to pass the contrast check.
  Same facts as rows 8, 9 and 13. No narration changed.
