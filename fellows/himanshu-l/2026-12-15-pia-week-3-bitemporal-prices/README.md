# Week 3: every number now carries the date it became known; prices are in

**Report by Himanshu L. · dated 15 December 2026 · for Week 3, 14 – 20 Dec 2026**

- **Project:** Pipeline-Induced Alpha ([project folder](https://github.com/Nenyax-AI/team-work/tree/pipeline-induced-alpha/projects/data-and-knowledge/pipeline-induced-alpha) · [tracking issue #48](https://github.com/Nenyax-AI/team-work/issues/48))
- **Project manager:** [Dev S.](../../project-managers/README.md#program-roster)
- **Role:** Fellow, Data & Knowledge · **GitHub:** [@Himanshu-Laddhad](https://github.com/Himanshu-Laddhad)
- **Presentation:** [slides.html](../2026-12-17-weekly-presentation/slides.html) for the 17 Dec team meeting.
- **Brutalist videos:** [Two Clocks: Bitemporal Data, Explained](../2026-12-15-bitemporal-data-video/) and [Week 3 progress](../2026-12-15-pia-week-3-progress-video/) (made 15 Dec 2026).
- **Previous week:** [Week 2](../2026-12-10-pia-week-2-sec-backfill/README.md)
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)
- **Dating:** written 15 Dec 2026, early in the week. Work after that will be added in an appended update.

## Summary of the week

All six Week 3 tasks are built and checked. The code was written by Claude (Claude Code) at my
request, and I have reviewed it.

1. **Filing-history table.** One row per reported version of every number (**127.4 million
   versions** of 70.3 million distinct numbers), each with two dates: the period it describes
   (valid time) and when a filing made it public until the next one replaced it (transaction
   time). Amended filings (10-K/A) are handled. **3.78 million versions changed a number**, at
   15,621 companies.
2. **Data tests.** Five known-answer ("golden") tests built on Apple's restated fiscal 2008
   results, a no-look-ahead test on four dates, and a version-chain test. All pass. Deleting
   Apple's amended filing from the data makes all five golden tests fail, so they catch what
   they were written for.
3. **Prices.** **16.6 million daily prices** for 7,353 listed stocks, 2010 to 14 Dec 2026,
   matched to SEC company IDs through the dated ticker list. The first full load failed its own
   check (five tickers with broken Yahoo adjustments); those are now dropped and listed.
4. **Coverage report.** Firms with both filings and prices: 1,835 in 2011, 1,915 in 2012,
   4,345 in 2026: above the plan's 500-firm risk line in every year. **Decided (16 Dec):**
   start the sample in 2012 with **N = 4,366 firms** (4,368 before the first refresh).
5. **Weekly refresh.** One Airflow DAG downloads SEC's new data, adds new versions, refreshes
   tickers, prices and factors, rebuilds the dbt models and writes the coverage report. It is
   paused by default and stops itself once the data is frozen. Its first run (15 Dec) succeeded in 36 minutes and added 372,356 new versions from SEC's latest file. It also exposed a bug: a same-day price reload missed new tickers; that is fixed and tested.
6. **CI.** A GitHub Actions workflow runs ruff, the Python tests and the full dbt build on a
   small fixture built from real Apple, Microsoft and GE rows. It passes when run locally;
   it has not run on GitHub yet because nothing has been pushed.

Also: the 10,425 numbers filed before their period ends (Week 2's dbt warning) were inspected.
They come from 2,139 companies; the most common are dividends declared per share, amortization and lease expense, and about 285 are core figures such as net income or revenue. They are kept and flagged (`filed_before_period_end`), so later weeks can exclude them.

## Links to the work

The Week 3 commits are on my local branch and **not pushed yet**; the links below work once they are.

| What | Where to see it |
|---|---|
| Filing-history model | [dbt/models/silver/silver_fact_versions.sql](https://github.com/Nenyax-AI/team-work/blob/pipeline-induced-alpha/projects/data-and-knowledge/pipeline-induced-alpha/dbt/models/silver/silver_fact_versions.sql) |
| Golden and no-look-ahead tests | [dbt/tests/](https://github.com/Nenyax-AI/team-work/blob/pipeline-induced-alpha/projects/data-and-knowledge/pipeline-induced-alpha/dbt/tests) |
| Price loader | [pipeline/prices.py](https://github.com/Nenyax-AI/team-work/blob/pipeline-induced-alpha/projects/data-and-knowledge/pipeline-induced-alpha/pipeline/prices.py) |
| Coverage numbers and universe decision | [docs/coverage.md](https://github.com/Nenyax-AI/team-work/blob/pipeline-induced-alpha/projects/data-and-knowledge/pipeline-induced-alpha/docs/coverage.md) |
| Refresh DAG (first run in the runbook) | [dags/refresh_pia.py](https://github.com/Nenyax-AI/team-work/blob/pipeline-induced-alpha/projects/data-and-knowledge/pipeline-induced-alpha/dags/refresh_pia.py) |
| CI workflow | [.github/workflows/pipeline-induced-alpha.yml](https://github.com/Nenyax-AI/team-work/blob/pipeline-induced-alpha/.github/workflows/pipeline-induced-alpha.yml) |
| How to run each piece | [docs/RUNBOOK-week-3.md](https://github.com/Nenyax-AI/team-work/blob/pipeline-induced-alpha/projects/data-and-knowledge/pipeline-induced-alpha/docs/RUNBOOK-week-3.md) |
| Test results | [docs/stack.md](https://github.com/Nenyax-AI/team-work/blob/pipeline-induced-alpha/projects/data-and-knowledge/pipeline-induced-alpha/docs/stack.md) |
| Progress dashboard, Weeks 1–3 | [claude.ai artifact](https://claude.ai/artifact/UMqC9bqq39o2APpREVp74J) |
| Written progress report, Weeks 1–3 | [claude.ai artifact](https://claude.ai/artifact/T3rMtzhvRxHYghYUg5trvn) |
| Hours | [HOURS.md](../HOURS.md) |

The project repository is private to the Nenyax-AI organization.

## Evidence for each claim

| Claim | What backs it | Evidence class |
|---|---|---|
| 127.4 M versions, 3.78 M revisions | dbt build log and the W3 rows in docs/stack.md | Committed and checkable with repository access (after push) |
| Golden, no-look-ahead and chain tests pass; golden fail on broken data | dbt build output; mutation check in docs/stack.md | Committed and checkable |
| 16.6 M prices, 5 tickers dropped | price manifest summarised in docs/stack.md and docs/coverage.md | Committed and checkable |
| Coverage per year | docs/coverage.md | Committed and checkable |
| CI passes | local run of the same steps; a GitHub run follows the push | Partly checkable now |

## Who did what

Claude (Claude Code) wrote this week's code at my request: the filing-history model and its
chunked build, the tests, the price loader, the coverage report, the refresh DAG and the CI
workflow. It ran every build and check listed above. I set the plan and the definitions of done.
I have reviewed the code and set the universe: start 2012, N = 4,366.

## Hours

Week 3 hours are in [HOURS.md](../HOURS.md).

## Update, 28 Dec 2026

The Week 3 commits were pushed on 16 Dec and the links above work. The first CI run on GitHub passed the same day.
