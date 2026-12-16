# Frictional log: Week 3, bitemporal model and prices

## 15 Dec 2026

**Tried and expected.** Turn the raw filing data into a table that answers "what was known on
day d", test it against known answers, load daily prices, measure coverage, and automate the
refresh. I expected prices (a slow download) to be the risk.

**Where it resisted.**
- Docker Desktop hung on start and needed a WSL restart before anything ran.
- The filing-history model ran out of memory as one query at the 768 MB cap. It is now built in
  40 company ranges by a small custom dbt materialization; the first versions of that macro
  dropped the table on commit and swapped the wrong relation before they worked.
- One golden test was wrong at first (an operator-precedence mistake in its filter); it was
  rewritten as a two-way difference so it fails in both directions.
- The first full price load (48 minutes) failed its own non-positive-price check: Yahoo returned
  adjusted closes below zero for five tickers. The loader kept the previous table, and a cleaning
  rule now drops those tickers whole and lists them.
- The first end-to-end refresh run found that a same-day price reload reused cached batches by
  position, so 37 new-snapshot tickers got no prices. The cache now records which tickers it asked for.
- Airflow 3.4 moved the DagBag class, which broke the DAG test until the import was updated.

**What Claude contributed.** Claude (Claude Code) wrote all of the week's code, diagnosed the
failures above, and ran the builds, tests and loads. I asked for it to finish the week before the
17 Dec meeting. **I have not yet reviewed the code line by line.**

**Now understood.** A history table needs a second date (when a version became known), and a
test is only trusted after it has been seen to fail.

**Still open.**
- My review of the Week 3 code.
- My decision on the sample start and universe size (proposal: 2012, N = 4,368).
- The first CI run on GitHub (after I push).
- Survivorship: prices exist only for firms listed today.
