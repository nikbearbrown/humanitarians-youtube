# Week 10: Security review, load test, data retention, weekly AI digest

**Report by Shailly B. · for Week 10, 7 – 13 Dec 2026**

- **Group project:** Physics Engine for Medhavy · [repository](https://github.com/jashshah127/humanitariansai)
- **Individual project:** backend, database and AI layer of the Physics Engine
- **Project manager:** [Jash S.](../../jash-s/)
- **Role:** Full Stack Engineering Co-op · **GitHub:** [@Shellsss29](https://github.com/Shellsss29)
- **Hours:** 32 planned (plan of action). I did not keep a separate daily timesheet.
- **Slides:** [team summary meeting, 8 Dec](../2026-12-08-weekly-presentation/slides.html)
- **Videos:** none linked for this week.
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)
- **Reporting pull request:** [humanitarians-youtube #564](https://github.com/nikbearbrown/humanitarians-youtube/pull/564)

## What I did

1. 7 Dec: week 7 work live (PR #17).
2. 7 Dec: security review of the live database, server and git history: 6 issues fixed, 4 recommendations.
3. 7 Dec: load test: 150 solves at once and 50,000 saved problems; 2 issues found and fixed.
4. 7–8 Dec: 90-day data-retention policy and a nightly delete job; agreed with the CI/CD lead on 8 Dec.
5. 8 Dec: presented at the team summary meeting; gave the professor and another faculty member admin access.
6. 9 Dec: removal of names people type about themselves; all of the above live (backup, dry run, push, check).
7. 9 Dec: weekly AI digest for admins (the AI sees only numbers; any invented number is rejected); production-readiness, backend guide and API docs. PR #20 merged.

## Evidence for each claim

| Claim | What backs it | Evidence class |
|---|---|---|
| Week 7 work live | [PR #17](https://github.com/jashshah127/humanitariansai/pull/17) | Merged pull request |
| Security, load test, retention, digest, docs | [PR #20](https://github.com/jashshah127/humanitariansai/pull/20) | Merged pull request |
| Key commits | [2d4696d](https://github.com/jashshah127/humanitariansai/commit/2d4696d) security review · [f644b6c](https://github.com/jashshah127/humanitariansai/commit/f644b6c) load test · [7f8c241](https://github.com/jashshah127/humanitariansai/commit/7f8c241) retention · [e6deb18](https://github.com/jashshah127/humanitariansai/commit/e6deb18) weekly digest | Committed code |
| Presentation | [slides.html](../2026-12-08-weekly-presentation/slides.html) | Deck in this folder |

**Blockers:** Scheduled runs for the backfill and the digest need the CI/CD lead.

**Next:** Final regression pass and the final demo (week 11).
