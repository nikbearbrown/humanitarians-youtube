# Stage 2 redo, 2C — a daily pipeline that stays honest, and an API that shows it

**Week:** 2–6 Nov 2026 · commit days Nov 2 · 4 · 6
**Project:** AI Research Assistant — production RAG over arXiv papers
**Repository:** https://github.com/RishabhHM/AI-Research-Assistant
**Evidence of commit:** [`36fac5e`](https://github.com/RishabhHM/AI-Research-Assistant/commit/36fac5e784ddfcee56ce87ebbc29166f74efd389)

- **Drive:** https://drive.google.com/drive/folders/1dfBA1ilETqfPVpmvMEz6ao8sabDAeOmN
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)
- **Video:** `research-assistant-part-8.mp4` (16:9, 4:23) · `short/research-assistant-part-8-short.mp4` (9:16, 1:06)
- **Previous:** [Stage 2 redo, 2A + 2B](../2026-10-30-research-assistant-stage-2ab-redo/)

## What this week was for

Finishing the Stage 2 redo on `main`: the manual DAG becomes a daily pipeline that misses no papers,
retries itself, cleans its cache and reports honestly, and the API shows each paper's place in the
pipeline. Same design as the first pass (see [Stage 2C](../2026-10-23-research-assistant-part-6/)),
rebuilt without Alembic, plus the checks the first pass had skipped.

## What was built (8 commits)

| Step | What it does |
|---|---|
| Lookback window | `resolve_window`: the last 5 days (1..30) up to the run's logical date; `target_date` backfills. arXiv announces late (up to ~3 days over a weekend), and the overlap is free because the upsert is idempotent |
| Daily schedule | `0 6 * * *`, `catchup=False`, `max_active_runs=1`, 6 h run timeout, 2 retries 30 min apart, a timeout per task; `pdf_limit` falls back to `PDF__BATCH_SIZE` (25) |
| Cache retention | `prune_pdf_cache` deletes `.pdf`/`.part` files older than 14 days; `trigger_rule=all_done`, so it runs after failures too |
| Run report | `report` (`all_done`, no retries) logs window, results, cache and queue, and **raises if any upstream result is missing**, so a failed run stays red |
| Papers API | `pdf_status` on papers, `?status=` filter (422 for unknown values), detail with sections (strips `vN`), `/stats` declared before `/{arxiv_id}` |
| Type checks | `make lint` runs mypy on `src/`, `airflow/dags/` and `scripts/`; pre-commit uses the same local tools; `make check-dags` shows Airflow import errors |
| API tests | `tests/test_papers_api.py`: fake repository patched where it's used, `dependency_overrides` cleared after each test |
| README | Rewritten for no Alembic: "Schema changes (no migrations, on purpose)" and "Known Gaps" |

## Results

| Measure | Value |
|---|---|
| Green run (Sep 4) | 198 papers, 2 parsed; queue parsed 7 · pending 796 |
| Red-path run | stayed red as designed; its 2 failed papers reset to `pending` afterwards |
| API | stats 803 papers; detail for a `v1` ID returned 24 sections; `?status=done` → 422; `/stats` → 200 |
| Checks | mypy clean on 37 files; `check-dags` clean; pre-commit passes on all files |

## Stage 2 redo — end state

| | |
|---|---|
| Papers | 803 (Sep 1–4 of cs.AI, plus the seed) · parsed 7 · pending 794 · failed 2 |
| Images | API 416 MB · Airflow 7.55 GB |
| Tests | **42**, plus mypy on `src/`, `airflow/dags/`, `scripts/` |
| Commits | 22 + 2 Stage 1 fixes (Oct 26 – Nov 6) |

The redo's corpus (Sep 1–4) is smaller than the first pass's 2,959 papers: Docker was wiped and only
those four days were re-ingested.

## Carried into Stage 3

Postgres-backed tests for the upsert and queue · `create_all` race on an empty database · a circuit
breaker for system-wide failures · PDF size checked after download, not streamed · first unattended
scheduled run (DAG still paused) · the single force-push of `main` (waiting for the go-ahead).
