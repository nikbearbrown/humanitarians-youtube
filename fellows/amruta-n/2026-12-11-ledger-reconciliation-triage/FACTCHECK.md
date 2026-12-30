# FACTCHECK — ledger-recon-week-5

A first-person weekly progress report. Claims were checked against the project's own code and sprint log (`ledger-reconciliation-triage/sprints/sprint-05.md`, `dbt/models/matching/`, `scripts/lib/recon_triage/`).

| Beat | Claim | Type | Status |
|---|---|---|---|
| B00, B02 | Exact matching is built as dbt models on DuckDB, with tests | technical | VERIFIED in repo: `dbt/models/matching/int_exact_matches.sql` + `schema.yml` (unique / not_null tests); sprint log: dbt PASS=18 (6 models + 12 tests) |
| B03 | A certain match = same identifier, same exact-decimal amount, same period | technical | VERIFIED BY RUNNING: the real model, `ref()` swapped for tables, run in SQLite on a 6-entry test ledger. Matched T1 and T2 only; a duplicate posting, a wrong-account entry, a one-cent-off amount and a lost txn id all stayed unmatched. Amounts are `decimal(15, 2)` in staging |
| B03 | Code as supplied (simplified `JOIN ... ON s.id = g.id`) | technical | REPLACED with the real model's code (`txn_id`, control-account condition, one-to-one `row_number`). The narration is unchanged and still accurate |
| B04 | Splink looks only at leftovers and cannot touch exact matches | technical | VERIFIED in `nearmatch.py`: the GL pool is `stg_gl LEFT JOIN int_exact_matches ... WHERE m.entry_id IS NULL` |
| B04 | Candidates, not decisions; scored | technical | VERIFIED: `nearmatch.py` docstring ("A candidate is evidence for the human, never a match"); each row has `match_probability`, threshold 0.80 |
| B05 | Rules suggest mapping error / timing difference / duplicate; abstain as 'unexplained' | technical | VERIFIED in `rules.py` (also `missing_support`, not named on screen) |
| B05 | Nothing is ever marked resolved | technical | VERIFIED: dbt test `assert_no_item_is_ever_resolved.sql`; `exception_queue.status` accepts only `unreviewed` |
| BOUT | Next week: machine learning versus the language model | self-report | VERIFIED against the sprint log: "XGBoost and LLM: Sprint 6" |

The film shows no statistics or citations.
