# Week 2: the full SEC filing history is loaded, every version kept

**Report by Himanshu L. · dated 9 December 2026 · for Week 2, 7 – 13 Dec 2026**

- **Project:** Pipeline-Induced Alpha ([project folder](https://github.com/Nenyax-AI/team-work/tree/pipeline-induced-alpha/projects/data-and-knowledge/pipeline-induced-alpha) · [tracking issue #48](https://github.com/Nenyax-AI/team-work/issues/48))
- **Project manager:** [Dev S.](../../project-managers/README.md#program-roster)
- **Role:** Fellow, Data & Knowledge · **GitHub:** [@Himanshu-Laddhad](https://github.com/Himanshu-Laddhad)
- **Presentation:** [slides.html](../2026-12-10-weekly-presentation/slides.html) for the
  10 Dec team meeting, built from the
  [progress dashboard](https://claude.ai/artifact/QysGfkQqkB2vyz5RFurxNH) and
  [progress report](https://claude.ai/artifact/DLjnUwWqAFhXjqRRuxQTFp).
- **Brutalist videos:** [Reward: How an RL Agent Learns to Trade](../2026-12-10-rl-reward-video/) and [Week 2 progress](../2026-12-10-pia-week-2-progress-video/) (made 9 Dec 2026).
- **Previous week:** [Week 1](../2026-12-06-pia-week-1-stack-and-sec-test/README.md)
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)
- **Dating:** written 9 Dec 2026, mid-week. Work after 9 Dec will be added in an
  appended update.

## Summary of the week

1. **Loaded SEC's full filing history** through an Airflow backfill: **127.4 million
   reported numbers from 18,149 companies across 488,121 filings** (filed 2009 to
   Dec 2026). Every version of every number is kept with its filing date. Re-running
   the load adds nothing: 0 duplicate keys, 0 conflicting values.
2. **Added data checks** with dbt: 17 pass and 1 warns. The warning is 10,425
   income-statement numbers whose filing date falls before their period ends; I'll
   look into it in Week 3.
3. **Chose the free price source.** Yahoo Finance (via yfinance) matched Nasdaq's
   closes exactly on 16 of 20 test stocks; the other 4 differ only because Yahoo also
   adjusts for spin-offs. The test also found a reused ticker (BBBY now belongs to a
   different company), so prices will be matched by SEC company ID, not ticker.
4. **Loaded the Fama-French daily factors** (15,940 days, 1963 to Oct 2026) and
   **SEC's ticker list** (10,338 tickers). Delisted firms such as Lehman, Enron and
   SVB are absent: the survivorship limit is confirmed and recorded.
5. **Passed the memory test** on my laptop, with a warning: free memory dipped
   below the 500 MB floor for under a minute during the dbt checks.
6. **Removed Spark**: not needed at this data size.
7. **Opened the tracking issue** [#48](https://github.com/Nenyax-AI/team-work/issues/48)
   and **finished the Week 1 paper reading**.

## Links to the work

| What | Where to see it |
|---|---|
| All Week 2 code: loader, Airflow DAG, dbt checks, tests, price test, Spark removal | [commit f51c5d2](https://github.com/Nenyax-AI/team-work/commit/f51c5d254ca9d5d1bab53bbb657a2ae6bf80796b) |
| SEC loader | [pipeline/sec_loader.py](https://github.com/Nenyax-AI/team-work/blob/pipeline-induced-alpha/projects/data-and-knowledge/pipeline-induced-alpha/pipeline/sec_loader.py) |
| Airflow backfill | [dags/backfill_sec.py](https://github.com/Nenyax-AI/team-work/blob/pipeline-induced-alpha/projects/data-and-knowledge/pipeline-induced-alpha/dags/backfill_sec.py) |
| Test results, with the full-load numbers | [docs/stack.md](https://github.com/Nenyax-AI/team-work/blob/pipeline-induced-alpha/projects/data-and-knowledge/pipeline-induced-alpha/docs/stack.md) |
| Tracking issue | [#48](https://github.com/Nenyax-AI/team-work/issues/48) |
| Progress dashboard (charts of all of the above) | [claude.ai artifact](https://claude.ai/artifact/QysGfkQqkB2vyz5RFurxNH) |
| Written progress report, Weeks 1–2 | [claude.ai artifact](https://claude.ai/artifact/DLjnUwWqAFhXjqRRuxQTFp) |
| Meeting slides | [slides.html](../2026-12-10-weekly-presentation/slides.html) |
| Hours | [HOURS.md](../HOURS.md) |

The project repository is private to the Nenyax-AI organization.

## Evidence for each claim

| Claim | What backs it | Evidence class |
|---|---|---|
| 127.4 M facts, 18,149 companies, 488,121 filings, 0 duplicates | Load manifest figures in docs/stack.md (S7 row) | Committed and checkable with repository access |
| dbt: 17 pass, 1 warn | docs/stack.md | Committed and checkable |
| Yahoo matches Nasdaq on 16 of 20 | docs/stack.md (P1 row) and the spike script | Committed and checkable |
| Memory test passed with a warning | docs/stack.md and the memory samples in `measurements/` | Committed and checkable |
| Issue #48 opened | The issue itself | Checkable on GitHub |

## Who did what

Claude (Claude Code) wrote most of this week's pipeline code at my direction (the
SEC loader, the Airflow DAG, the dbt checks and the loader tests) while I was
preparing for interviews. I set the requirements, ran and checked the backfill and
the tests, and chose the price source. **My line-by-line review of that code is
still open**, planned for 11 Dec. See [FRICTIONAL.md](FRICTIONAL.md).

## Hours

**Week 2 so far: 14.0 hrs** (7–9 Dec). The rest of the week will be added after
13 Dec. See [HOURS.md](../HOURS.md).
