# Week 11: Final regression pass, live checks, demo preparation

**Report by Shailly B. · for Week 11, 14 – 20 Dec 2026 (reported up to 16 Dec)**

- **Group project:** Physics Engine for Medhavy · [repository](https://github.com/jashshah127/humanitariansai)
- **Individual project:** backend, database and AI layer of the Physics Engine
- **Project manager:** [Jash S.](../../jash-s/)
- **Role:** Full Stack Engineering Co-op · **GitHub:** [@Shellsss29](https://github.com/Shellsss29)
- **Hours:** 32 planned (plan of action). I did not keep a separate daily timesheet.
- **Slides:** the final demo deck is a shared team deck, presented by all three of us; it is not in my folder.
- **Videos:** none linked for this week.
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)
- **Reporting pull request:** [humanitarians-youtube #564](https://github.com/nikbearbrown/humanitarians-youtube/pull/564)

## What I did

1. 14 Dec: final regression pass: offline checks 42/42, database tests 196/196, golden set 16/16, frontend 530/530. PR #32 merged 15 Dec.
2. 14 Dec: live checks: site on main c76d07a, security headers, request limits, signed-out refusals, all 4 scheduled jobs OK.
3. Reviewed the CI/CD lead's scheduled-jobs PR #36; created a separate GitHub Actions key and stored it only as a repository secret.
4. Gave the frontend lead admin access; wrote my backend work summary for the final deck; restyled the final demo deck.

## Evidence for each claim

| Claim | What backs it | Evidence class |
|---|---|---|
| Final regression pass | [PR #32](https://github.com/jashshah127/humanitariansai/pull/32) · [677a522](https://github.com/jashshah127/humanitariansai/commit/677a522) regression doc | Merged pull request |
| Scheduled jobs (CI/CD lead's PR, reviewed by me) | [PR #36](https://github.com/jashshah127/humanitariansai/pull/36) | Merged pull request |

**Blockers:** The first scheduled digest run is 21 Dec, after the deadline; one manual run is needed for the demo. Manual click-through on the live site still to do.

**Next:** Click-through, manual digest run, final demo and sign-off on 19 Dec.
