# Week 03: Server sign-in, de-identified problem log, hosted project

**Report by Shailly B. · for Week 03, 19 – 25 Oct 2026**

- **Group project:** Physics Engine for Medhavy · [repository](https://github.com/jashshah127/humanitariansai)
- **Individual project:** backend, database and AI layer of the Physics Engine
- **Project manager:** [Jash S.](../../jash-s/)
- **Role:** Full Stack Engineering Co-op · **GitHub:** [@Shellsss29](https://github.com/Shellsss29)
- **Hours:** 32 planned (plan of action). I did not keep a separate daily timesheet.
- **Slides: none in this folder.** The rule to upload weekly decks to the fellows folder starts on 1 December 2026; this week is before that.
- **Videos:** none linked for this week.
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)
- **Reporting pull request:** [humanitarians-youtube #564](https://github.com/nikbearbrown/humanitarians-youtube/pull/564)

## What I did

1. 20 Oct: backend infrastructure document for the team; committed the local Supabase project and the roles migration.
2. 21 Oct: the server accepts Supabase sign-in tokens on /solve, /parse and /grade (bad token 401, Supabase down 503); end-to-end 6 of 6.
3. 22 Oct: problems_log table with no user or session id and time rounded to the hour; topics table; admin-only read.
4. 22 Oct: one-page classification pipeline plan; hosted Supabase project set up (dry run first), frontend teammate invited.

## Evidence for each claim

| Claim | What backs it | Evidence class |
|---|---|---|
| Local project, roles migration, tagging scripts | [ab66da2](https://github.com/jashshah127/humanitariansai/commit/ab66da2) (20 Oct) | Committed code |
| Server accepts Supabase tokens | [35f9e61](https://github.com/jashshah127/humanitariansai/commit/35f9e61) (21 Oct) | Committed code |
| De-identified problem log | [1548e34](https://github.com/jashshah127/humanitariansai/commit/1548e34) (22 Oct) | Committed code |

**Blockers:** Grade and difficulty definitions waiting on the manager; data governance question open.

**Next:** Medhavy documentation; Milestone 1 tasks (weeks 04–05).
