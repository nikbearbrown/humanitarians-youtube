# Week 09: Admin dashboard, similar problems, trends, export and alert

**Report by Shailly B. · for Week 09, 30 Nov – 6 Dec 2026**

- **Group project:** Physics Engine for Medhavy · [repository](https://github.com/jashshah127/humanitariansai)
- **Individual project:** backend, database and AI layer of the Physics Engine
- **Project manager:** [Jash S.](../../jash-s/)
- **Role:** Full Stack Engineering Co-op · **GitHub:** [@Shellsss29](https://github.com/Shellsss29)
- **Hours:** 32 planned (plan of action). I did not keep a separate daily timesheet.
- **Slides:** [weekly presentation, 1 Dec](../2026-12-01-weekly-presentation/slides.html)
- **Videos:** none linked for this week.
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)
- **Reporting pull request:** [humanitarians-youtube #564](https://github.com/nikbearbrown/humanitarians-youtube/pull/564)

## What I did

1. 30 Nov: admin dashboard numbers as admin-only database functions (totals, breakdowns, most-asked). Tests 85/85.
2. 30 Nov: embeddings for every saved problem, a catch-up script, "find similar problems" and a search API; most-asked grouped by meaning. PR #13 merged.
3. 1 Dec: trend over time, CSV export and an hourly alert when Unverified answers spike. Tests 140/140.
4. 1 Dec: weekly presentation and documentation for the manager.
5. 2 Dec: review fixes; PR #14 merged and applied live after a backup and dry run.
6. 3 Dec: gave the manager admin access; one-page weekly report.

## Evidence for each claim

| Claim | What backs it | Evidence class |
|---|---|---|
| Dashboard, embeddings, similar problems, search | [PR #13](https://github.com/jashshah127/humanitariansai/pull/13) | Merged pull request |
| Trend, CSV export, spike alert | [PR #14](https://github.com/jashshah127/humanitariansai/pull/14) | Merged pull request |
| Key commits | [10fe286](https://github.com/jashshah127/humanitariansai/commit/10fe286) dashboard · [7ede652](https://github.com/jashshah127/humanitariansai/commit/7ede652) embeddings · [56defaa](https://github.com/jashshah127/humanitariansai/commit/56defaa) similar problems · [803ac2b](https://github.com/jashshah127/humanitariansai/commit/803ac2b) spike alert | Committed code |
| Weekly presentation | [slides.html](../2026-12-01-weekly-presentation/slides.html) | Deck in this folder |

**Blockers:** Staging runs an older build. Backups on the free plan.

**Next:** Security review, load test, data retention, weekly AI digest (week 10).
