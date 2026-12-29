# Week 4: what was known about any firm, on any day

**Report by Himanshu L. · dated 28 December 2026 · for Week 4, 21 – 27 Dec 2026**

- **Project:** Pipeline-Induced Alpha ([project folder](https://github.com/Nenyax-AI/team-work/tree/pipeline-induced-alpha/projects/data-and-knowledge/pipeline-induced-alpha) · [tracking issue #48](https://github.com/Nenyax-AI/team-work/issues/48))
- **Project manager:** [Dev S.](../../project-managers/README.md#program-roster)
- **Role:** Fellow, Data & Knowledge · **GitHub:** [@Himanshu-Laddhad](https://github.com/Himanshu-Laddhad)
- **Presentation:** [slides.html](../2026-12-31-weekly-presentation/slides.html), Weeks 4 and 5 together
- **Brutalist videos:** [Zero Errors in Fifty](../2026-12-28-zero-errors-video/) and [Week 4 progress](../2026-12-28-pia-week-4-progress-video/) (made 28 Dec 2026)
- **Previous week:** [Week 3](../2026-12-15-pia-week-3-bitemporal-prices/README.md)
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)
- **Dating:** the Week 4 tasks were built, checked and committed on 28 Dec 2026, one day after the week ended.

## Summary of the week

Both Week 4 tasks are done.

1. **Point-in-time lookup.** For any firm and any date, the project returns the latest value that had been
   filed by then. It covers 40 accounting tags at 4,366 firms: **5.67 million usable facts** and
   **190,733 snapshots**, one after each filing. Tests confirm that nothing filed after a date shows up on it.
2. **Audit of 50 values.** 50 random values, one per company, were compared with the original filings on the
   SEC website. **50 of 50 match.** Claude read the filings; I have not re-read them. With 50 clean checks the
   true error rate is probably under 6%. The audit does not cover values that are missing.

**Unit mistakes.** A search for rare errors found filings that report thousands as dollars. Atmos Energy's
total assets drop from $6.76 billion to $6.76 million in one filing and return in the next. **10,501 values
at 1,225 firms** jump 500 times or more between versions. They now read as missing instead of being guessed.

## Links to the work

Pushed on 28 Dec 2026. The project repository is private to the Nenyax-AI organization.

| What | Where to see it |
|---|---|
| Lookup for one date | [dbt/macros/as_of.sql](https://github.com/Nenyax-AI/team-work/blob/pipeline-induced-alpha/projects/data-and-knowledge/pipeline-induced-alpha/dbt/macros/as_of.sql) |
| Universe, usable facts and snapshots | [dbt/models/pit/](https://github.com/Nenyax-AI/team-work/blob/pipeline-induced-alpha/projects/data-and-knowledge/pipeline-induced-alpha/dbt/models/pit) |
| Audit with a link to every filing | [docs/audit-week-4.csv](https://github.com/Nenyax-AI/team-work/blob/pipeline-induced-alpha/projects/data-and-knowledge/pipeline-induced-alpha/docs/audit-week-4.csv) |
| Commands and results | [docs/RUNBOOK-weeks-4-5.md](https://github.com/Nenyax-AI/team-work/blob/pipeline-induced-alpha/projects/data-and-knowledge/pipeline-induced-alpha/docs/RUNBOOK-weeks-4-5.md) · [docs/stack.md](https://github.com/Nenyax-AI/team-work/blob/pipeline-induced-alpha/projects/data-and-knowledge/pipeline-induced-alpha/docs/stack.md) |
| Progress dashboard, Weeks 1–5 | [claude.ai artifact](https://claude.ai/artifact/NCYSjwPWPPaVMbKJ8Ru8jk) |
| Written progress report, Weeks 1–5 | [claude.ai artifact](https://claude.ai/artifact/6w8nruoyDUFtLfCKrRvp6T) |
| Hours | [HOURS.md](../HOURS.md) |

## Evidence for each claim

| Claim | What backs it | Evidence class |
|---|---|---|
| Nothing filed later is visible | dbt no-look-ahead, golden and snapshot tests, W4 rows in docs/stack.md | Committed and checkable with repository access |
| 50 of 50 match | docs/audit-week-4.csv | Checkable by anyone with the file: every row links to the filing |
| 10,501 jumps at 1,225 firms | count on the frozen data, 28 Dec 2026 | Reproducible from the frozen data |

## Who did what

Claude (Claude Code) wrote this week's code at my request and ran every build and check listed above.
I set the plan and the definitions of done, and I have reviewed the code.

## Hours

Week 4: about 25 hours, in [HOURS.md](../HOURS.md).
