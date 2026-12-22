# Sources: Pipeline-Induced Alpha, Week 3

Every number comes from the project's own data and runs on 15 Dec 2026.

| On screen | Value | Source |
| --- | --- | --- |
| 127.4 M versions / 127,401,359 rows | 127,401,359 | `count(*)` on `silver_fact_versions` (equals raw rows; dbt test `silver_version_chain`) |
| Out of memory at the 768 MB cap | `Out of Memory Error` | first `dbt run` of `silver_fact_versions` as one statement, 15 Dec 2026; DuckDB `memory_limit` 768 MB in `dbt/profiles.yml` (the error text shown is abbreviated from the log) |
| 40 company ranges, 3.5 min | `chunks=40`; about 3.5 min | `dbt/macros/chunked_table.sql`, model config; dbt run log |
| 5 golden tests, all pass | PASS 12/12 silver tests | `dbt build --select silver_fact_versions+`, 15 Dec 2026 |
| All five fail on broken data | 5 FAIL | mutation check: the Apple 10-K/A rows removed from a copy of the data, golden tests re-run |
| 16.6 M rows, 7,353 tickers | 16,593,185 rows; 7,353 of 7,361 tickers | price manifest `/data/manifests/prices/20261215T095223Z.json` |
| 5 tickers dropped for broken adjustments | VATE, CBIO, AVZO, NFE, DEC | same manifest, `cleaning.tickers_bad_adjustment` (adjusted close <= 0 from Yahoo) |
| Firms with both, per year | 769 (2010) ... 1,915 (2012) ... 4,345 (2026) | `coverage_by_year.both`, `docs/coverage.md` |
| Above the 500-firm risk line every year | min 769 (2010) | same table; the 500 threshold is in `14-Week-Plan.md`, risks table |
| From 2012, 4,368 firms | 4,368 | firms with fundamentals and prices in at least one year 2012-2026 (query in `docs/coverage.md`); a proposal for Himanshu to confirm |
