# FACTCHECK — agentic-pipeline-week-7

Status: **GATE F OPEN — pending author sign-off (2026-11-05).**

Verified by Claude against `beat_sheet.json` (verbatim props + narration) **and
against the underlying repository**: `githubbss/runway-risk-scorer-Agentic-Pipeline`.
Sprint 7 is **not committed**. HEAD is still `b8d8ecd` (Sprint 6), and the serving
code is the untracked folder `serve/` (`api.py`, `dashboard.py`, `README.md`, all dated
2026-11-03). The data is `data/deduped/signals.json`, and the store is `data/runs.duckdb`.

**What was run.** `signals.json` was read and the counts were recomputed: 3 signals, all
`openai`, 1 in the distress set, 0 with `validated_by`.
**What was NOT run.** The API and the dashboard. `fastapi`, `streamlit` and `duckdb` are not
installed in this Python, and nothing was installed. `runs.duckdb` was not opened. Its
mtime (2026-10-29 21:28) matches the single Sprint 6 `--store` run, and it has not been
modified since.

## Verdict key

| Label | Meaning |
|---|---|
| ✅ VERIFIED | Checked against the beat sheet, the repo source, or a local run. Claim holds. |
| ⚠️ AUTHOR-ATTESTED | First-person claim about the author's own run/process. Outside Claude's verification. |
| 📝 NOTE | Holds, with a caveat worth the author's attention. |

## Rows

| # | Beat | Claim (as spoken / shown) | Verdict | Basis |
|---|------|---------------------------|---------|-------|
| 1 | B00 | Greeting "Hello, this is Amruta"; SPRINT 7 · SERVING | ✅ VERIFIED | `metadata.hello` = B00 `greeting`; `serve/README.md` "Sprint 7 (serving)" |
| 2 | B00 | "For six weeks … gathered signals, structured them, stored them, scored them" | ✅ VERIFIED | Sprints 1–6 in git log: RSS ingestion → LLM extraction → dedup/scorer → DuckDB storage |
| 3 | B00–B01 | Until now the results lived only in the terminal | ✅ VERIFIED | Sprint 6 docstring: "It does NOT build a dashboard (that's Sprint 7). Plain text output" |
| 4 | B02 | Served two ways: FastAPI endpoint + Streamlit dashboard | ✅ VERIFIED | `serve/api.py` (`FastAPI(...)`), `serve/dashboard.py` (`import streamlit`) |
| 5 | B02 | `uvicorn serve.api:app` + `streamlit run serve/dashboard.py` | ✅ VERIFIED | Exact run commands in `serve/README.md` and both docstrings |
| 6 | B02 / BVDT | "Same stored data" for both | ✅ VERIFIED | Both read `DB_PATH = "data/runs.duckdb"` |
| 7 | B03 | Endpoints `/companies`, `/companies/{id}/brief`, `/companies/{id}/trend` | ✅ VERIFIED | Three `@app.get` routes, exact paths (plus a `/` info route not shown) |
| 8 | B03 / BVDT | Read-only | ✅ VERIFIED | API: `duckdb.connect(DB_PATH, read_only=True)`, GET routes only. Dashboard: `read_only=True` |
| 9 | B03 | "It does not re-score, it does not re-decide" | 📝 NOTE | Holds: signal scores are read from the store, never recomputed. But `/brief` *does* recompute `brief_confidence` on the fly with the Sprint 6 formula, so it derives that number at request time instead of returning a stored value. Same formula, no new judgment. Left unchanged |
| 10 | B03 | Every brief still carries HALT-AWAITING-HUMAN | ✅ VERIFIED | `/brief` returns `"gate": "HALT-AWAITING-HUMAN"`. (`/companies` and `/trend` don't carry it, but they aren't briefs) |
| 11 | B04 | Dashboard shows company comparison (signals + distress) and a trend chart across runs | ✅ VERIFIED | `st.bar_chart(comp[["signals","distress"]])`; `st.line_chart(trend[["signals","validated","distress"]])` |
| 12 | B04 | "openai signals: 3 distress: 1" | ✅ VERIFIED | **Recomputed** from `signals.json`: 3 signals, all `openai`; 1 `executive_change` |
| 13 | B04 | "One run stored so far" | ⚠️ AUTHOR-ATTESTED | `runs.duckdb` not opened. Consistent with the single Sprint 6 run (`20261030-012829`) and the unchanged mtime |
| 14 | B04 | "running on the real stored data" | ⚠️ AUTHOR-ATTESTED | Dashboard not run here (no streamlit/duckdb). 📝 The B04 pane is a stylised text rendering. The real page shows a dataframe + bar chart + line chart |
| 15 | B05 | No "HIGH RISK" banner; does not declare the company risky | ✅ VERIFIED | `dashboard.py` has no verdict, label or threshold. Caption: "it shows the data; a human still decides" |
| 16 | BHTF | Your-turn prompts | ✅ VERIFIED | Advice framed as questions; no factual claims |
| 17 | BOUT | "Next week: hardening everything, and writing down honestly what this pipeline does and doesn't do" | ⚠️ AUTHOR-ATTESTED · 📝 | Forward plan. 📝 Weeks 5 and 6 both promised "hardening" next. `serve/README.md` names Airflow scheduling as "a later, separate step" |
| 18 | BOUT | Outro handle `@HumanitariansAI` | ✅ VERIFIED — **pattern changed** | Sheet named `ClaudeTitleOutro`. Swapped to `HaiTitleOutro`, as in weeks 4–6 |
| 19 | — | Sprint 7 code is in the repo | 📝 NOTE | `serve/` is **untracked**; there is no Sprint 7 commit. Commit it before publishing if the video points viewers at the repo |

## Copy changes

- BOUT `pattern`: `ClaudeTitleOutro` → `HaiTitleOutro` (reel copy only; props untouched).
  Requested by the author 2026-11-05.
- BVDT `textScale: 1.3` added (card underfilled at 46%). Text unchanged.
- B05 `code` prop: the lines "it does NOT declare the company risky" / "the human reading
  it still decides" (plus a blank `#`) replaced with three verbatim lines from
  `serve/dashboard.py` (lines 35, 53, 66: `st.bar_chart`, `st.line_chart`, `st.caption`), to
  pass the contrast check (all-comment pane scored 0.30). The caption carries the same
  claim ("a human still decides"); the bar chart and line chart back row 11 and the B05
  narration. No narration changed; no claims added.
