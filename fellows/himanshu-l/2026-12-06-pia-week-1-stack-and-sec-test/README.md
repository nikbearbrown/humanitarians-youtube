# Week 1: the stack runs, the SEC data keeps every version, and the scope is set

**Report by Himanshu L. · dated 9 December 2026 · for Week 1, 30 Nov – 6 Dec 2026**

- **Project:** Pipeline-Induced Alpha ([project folder](https://github.com/Nenyax-AI/team-work/tree/pipeline-induced-alpha/projects/data-and-knowledge/pipeline-induced-alpha))
- **Project manager:** [Dev S.](../../project-managers/README.md#program-roster)
- **Role:** Fellow, Data & Knowledge · **GitHub:** [@Himanshu-Laddhad](https://github.com/Himanshu-Laddhad)
- **Presentation:** **I did not present slides this week.**
- **Brutalist videos:** [Look-Ahead Bias, Explained](../2026-12-06-look-ahead-bias-video/) and [Week 1 progress](../2026-12-06-pia-week-1-progress-video/) (made 9 Dec 2026).
- **Next week:** [Week 2, full SEC history loaded](../2026-12-10-pia-week-2-sec-backfill/README.md)
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)
- **Dating:** written 9 Dec 2026, three days after the week ended, from the commits
  and test results dated in the week.

## Summary of the week

1. **Revised the scope** (3 Dec) from a data-pipeline project to three
   reinforcement-learning trading agents (trader, risk manager, hedger) trained on
   point-in-time SEC data, and wrote a 14-week plan. README approved by Dev S.
2. **Set up and tested the data stack** on my laptop in Docker: Airflow 3.4,
   Delta Lake, dbt with DuckDB, and a shared data volume. All four tests passed.
3. **Tested the SEC bulk data.** Downloaded SEC's companyfacts archive (1.43 GB),
   made the download resumable after a first attempt broke at 710 MB, and checked
   that filings keep every version of a number. Apple's FY2008 figure appears twice:
   4.834 B in the 10-K and 6.119 B in the amended 10-K/A three months later. Both
   are kept, which is what stops a backtest from using a corrected number before it
   was public. This is now the first known-answer test.
4. **Found and summarized recent RL trading papers** to position the project.

## Links to the work

| What | Where to see it |
|---|---|
| Stack test results (Airflow, Delta Lake, dbt, data volume, SEC tests) | [docs/stack.md](https://github.com/Nenyax-AI/team-work/blob/pipeline-induced-alpha/projects/data-and-knowledge/pipeline-induced-alpha/docs/stack.md) |
| Stack scaffold and test harnesses | [commit 05d3188](https://github.com/Nenyax-AI/team-work/commit/05d3188de607e2a72fccf694a2872e5524b7027a) |
| SEC test results, resumable downloader, reading notes | [commit b399b59](https://github.com/Nenyax-AI/team-work/commit/b399b598c72ee8fdb277e4ee11e2b34fea4bb233) |
| Public 14-week timeline | [docs/timeline.md](https://github.com/Nenyax-AI/team-work/blob/pipeline-induced-alpha/projects/data-and-knowledge/pipeline-induced-alpha/docs/timeline.md) |
| Recent RL trading papers | [notes/recent_rl_trading.md](https://github.com/Nenyax-AI/team-work/blob/pipeline-induced-alpha/projects/data-and-knowledge/pipeline-induced-alpha/notes/recent_rl_trading.md) |
| Hours | [HOURS.md](../HOURS.md) |

The project repository is private to the Nenyax-AI organization.

## Evidence for each claim

| Claim | What backs it | Evidence class |
|---|---|---|
| Stack tests passed | Dated results table in docs/stack.md and the commits above | Committed and checkable with repository access |
| SEC data keeps every filing version | Apple FY2008 row in docs/stack.md | Committed and checkable |
| README approved by Dev S. | Recorded in the project README | Reported by me |
| Paper search done | Reading notes in the repository | Committed and checkable |

## Not done this week

- The GitHub tracking issue and the paper reading carried over and were finished on
  9 Dec (Week 2).

## Hours

**Week 1 total: 26.0 hrs.** See [HOURS.md](../HOURS.md) for the day-by-day record.
