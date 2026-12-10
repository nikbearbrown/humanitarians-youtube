# Frictional log: Week 2, SEC backfill

## 9 Dec 2026

**Tried and expected.** Load all of SEC's companyfacts (about 18,000 companies) into
one Delta table through Airflow, insert-only, keeping every filed version. I
expected the main risk to be load time.

**Where it resisted.** Memory, not time.
- The first loader held 500 companies in Python lists and ran out of memory. It now
  builds data per company and writes every 500,000 rows.
- Delta Lake's built-in merge was killed at 3 GB even when running alone. The
  loader now finds new rows with a DuckDB anti-join and appends them: about 1 GB
  peak and 33 seconds a batch.
- DuckDB 2.0 changed several method names; three loader errors came from that.
- The dbt key-uniqueness check ran out of memory until it hashed the key.
- A task left "running" by the killed run blocked the queue until it was marked
  failed in Airflow's database.
- Free Windows memory still dipped to 315–360 MB for under a minute during dbt.
  Recorded as a pass with a warning.

**What Claude contributed.** Claude (Claude Code) wrote the SEC loader, the Airflow
DAG, the dbt models and checks, the loader tests, and the Fama-French and ticker
loaders, and diagnosed the memory failures. I asked Claude to write this code
because I was preparing for interviews. I accepted the design (insert-only, every
version kept, one batch at a time) and the test results. **I have not yet reviewed
the code line by line**; that review is planned for 11 Dec and will be logged here.

**Now understood.** At this data size a laptop is enough without Spark, if every
DuckDB query is capped at about 1 GB. Free price data is usable, but tickers get
reused, so prices must join through SEC's company ID.

**Still open.**
- My review of the Week 2 code.
- 10,425 income-statement numbers filed before their period ends (dbt warning).
- Delisted companies are missing from the ticker list (survivorship bias).
