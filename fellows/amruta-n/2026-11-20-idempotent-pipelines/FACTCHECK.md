# FACTCHECK — idempotent-pipelines

| # | Claim (beat) | Verdict | Note |
|---|---|---|---|
| 1 | A retry that re-inserts can double totals with no error (B00, B02) | OK | Reproduced: naive INSERT run twice → 6 rows, sum 200 vs 3 rows, 100 (`evidence/`). |
| 2 | Idempotent = running twice gives the same result as once (B01) | OK | Standard definition (f(f(x)) = f(x) for the write's effect on the table). |
| 3 | Reruns are routine: retries, backfills, manual reruns (B01) | OK | At-least-once execution is the norm in schedulers (Airflow, etc.). |
| 4 | Fix 1: delete-and-rewrite the partition (B03) | OK | Measured: run twice → 3 rows, 100. Production engines usually do this atomically (INSERT OVERWRITE / a transaction). |
| 5 | Fix 2: merge/upsert on a unique key (B03) | OK | Measured: run twice → 3 rows, 100. Requires the key to be truly unique. |
| 6 | Duplicates inflate metrics and double-count training examples (B04) | OK | Duplicated rows get double weight in aggregates and in training. |
| 7 | "Found weeks later" (B04) | OK, soft | Experience claim, kept soft ("often"). |
| 8 | Test: run twice on the same input, compare counts and totals (BVDT, BHTF) | OK | This is exactly what `evidence/idempotent_sql.py` does. |

## B03 evidence

`evidence/idempotent_sql.py` (SQLite 3.41.2 via Python stdlib, in-memory DB, 3 staged orders, each strategy
run twice on a fresh table; the upsert table has UNIQUE(order_id)). Stdout in `evidence/idempotent_sql.out.txt`:
naive (6, 200.0) · overwrite (3, 100.0) · upsert (3, 100.0). The SQL on screen is the SQL that ran.

## Copy changes from the supplied sheet

1. **BOUT**: `ClaudeTitleOutro` → `HaiTitleOutro` (props `title`, `slug`), to keep `@HumanitariansAI`.
   Polarity (dark card) is seeded from the slug by the component.
2. **B03**: the SQL had placeholders (`UPDATE SET ...`, `INSERT ...`), and `MERGE` isn't runnable locally. Replaced with
   complete SQL executed in SQLite (EXECUTABLE-EVIDENCE.md); option 2 is the SQLite upsert form
   (`INSERT ... ON CONFLICT DO UPDATE`), i.e. a merge on the unique key. Measured counts in the comments.
   `largeText: true` (GATE T §8.1). Narration unchanged.
3. **BVDT**: `artifactLines` lengthened to full sentences (same four claims) — the short-line layout
   measured 41–44% fill on the two previous reels at textScale 1.3. Narration unchanged.
