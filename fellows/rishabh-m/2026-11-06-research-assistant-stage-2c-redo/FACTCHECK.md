# FACTCHECK — research-assistant-part-8

Status: checked 2026-11-06 by Claude against the Stage 2 redo doc (`Stage 2 - Data Pipeline.md`: Part 2C, Steps 11–18; Wrap-Up) and the code at commits 237659a..36fac5e (Nov 2–6); signed off by Rishabh.

| # | Beat | Claim (as spoken / shown) | Verdict | Source / derivation | Fix |
|---|---|---|---|---|---|
| 1 | B02 | Same design as Part 6: daily 06:00 UTC, fetch last 5 days, parse batch of 25, prune >14 days, report; brainstormed with Claude, written by Rishabh | PASS | Steps 11–14; Claude's role confirmed by Rishabh 2026-11-06 | — |
| 2 | B03 | pdf_limit may be empty → falls back to the setting (25); first diff missed the Param change and kept a dead line; both fixed before the commit | PASS | Step 12 "Broke"; @dag excerpt verbatim from airflow/dags/arxiv_ingestion.py @1c27abb (comments trimmed, one line wrapped, … = omitted) | Labelled |
| 3 | B04 | Red-path run seemed to hang; it was the 30-minute retry; Ctrl+Z only suspended the local client; process in the container killed by PID | PASS | Step 14 "Broke" | — |
| 4 | B05 | Green run Sep 4: 198 papers, 2 parsed, queue parsed 7 · pending 796; red run stayed red (report raises on a missing result); 2 failed papers reset to pending | PASS | Step 14 "Checked" | — |
| 5 | B06 | Tests need no database; repository patched where the router uses it; override cleared after each test (shared app); unknown status → 422, repository never called; 42 tests | PASS | Step 17; tests/test_papers_api.py @5053e8b verbatim excerpt, one line wrapped | Labelled |
| 6 | B07 | Called the API mid-restart → JSONDecodeError; now wait on /ping; stats 803 papers; detail returned 24 sections | PASS | Step 15 "Broke" + "Checked" | — |
| 7 | B08 | Pre-commit ran its own pinned tool copies; make lint ran the project's (uv run, pyproject config); they could disagree; first pass had fixed it; the redo had skipped the fix | PASS | Step 16 ("The redo had skipped the first pass's fix"); `git show 4c233d8^:.pre-commit-config.yaml` → ruff-pre-commit v0.16.9 (`--select=I`), mirrors-mypy v2.3.1 | — |
| 8 | B09 | Local hooks call uv run like make lint; mypy on src/, airflow/dags/, scripts/, always everything | PASS | .pre-commit-config.yaml @4c233d8 verbatim excerpt (… = omitted) | Labelled |
| 9 | B10 | ruff / mypy (now DAGs + scripts) / make check-dags / tests / live request; by Nov 6 all clean: mypy clean, 42 tests, check-dags clean, pre-commit passing | PASS | Step 16 "Checked" (mypy clean on 37 files; check-dags "No data found"; pre-commit passes); Step 17 (42 tests) | — |
| 10 | B11 | README rewritten for no migrations: when Alembic returns, why (rebuildable from arXiv), how (drop, rebuild, re-ingest) | PASS | README.md @36fac5e "Schema changes (no migrations, on purpose)", verbatim, lines wrapped | Labelled |
| 11 | B12 | 803 papers from Sep 1–4; 7 parsed; API image 416 MB; 42 tests; 22 commits + 2 Stage 1 fixes | PASS | Wrap-Up "Numbers at the End" and "Differences" table | Removed an unsourced reason for the corpus size |
| 12 | B13 | Without an original to compare, a redo is just a rewrite; here the comparison surfaced a dropped fix | EXEMPT | Editorial judgment; the dropped fix is row 7 | — |
| 13 | B14 | Verdict lines restate B03–B13 | PASS | as rows above | — |

Omitted by design: first-pass 2C details already in Part 6 (Airflow's zero-length interval, the batch_size bug, the response_model gotcha), the course reference, results dated after Nov 6.
