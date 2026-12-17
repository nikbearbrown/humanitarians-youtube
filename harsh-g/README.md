# Harsh Gujarati — fellows folder

**Project:** Physics Engine (Humanitarians AI). **Project Manager:** Jash Shah. **Team:** Atharva (frontend and engine), Shailly (backend and Supabase).
**My part:** DevOps, testing, evaluation and documentation: CI and deploys, monitoring, measuring the parser and engine, backups, and the test battery.
**Project repository (where the code lives):** https://github.com/jashshah127/humanitariansai
**Period:** 5 Oct to 19 Dec 2026 (11 plan weeks).

## Frictional logs, one folder per week
| Week | Dates | Folder | In one line |
|---|---|---|---|
| 01 | 2026-10-05 to 2026-10-11 | [2026-10-05-physics-engine-week-01](2026-10-05-physics-engine-week-01/FRICTIONAL.md) | Read the project, made my own branch; little recorded |
| 02 | 2026-10-12 to 2026-10-18 | [2026-10-12-physics-engine-week-02](2026-10-12-physics-engine-week-02/FRICTIONAL.md) | No recorded work |
| 03 | 2026-10-19 to 2026-10-25 | [2026-10-19-physics-engine-week-03](2026-10-19-physics-engine-week-03/FRICTIONAL.md) | Engine checks, CI on pull requests, baseline, IaC research |
| 04 | 2026-10-26 to 2026-11-01 | [2026-10-26-physics-engine-week-04](2026-10-26-physics-engine-week-04/FRICTIONAL.md) | Staging, CI-gated deploys, first evaluation runs |
| 05 | 2026-11-02 to 2026-11-08 | [2026-11-02-physics-engine-week-05](2026-11-02-physics-engine-week-05/FRICTIONAL.md) | Error taxonomy, merges to main, mid-term report |
| 06 | 2026-11-09 to 2026-11-15 | [2026-11-09-physics-engine-week-06](2026-11-09-physics-engine-week-06/FRICTIONAL.md) | Prompt experiments, symbolic scoring, status page, parse cache |
| 07 | 2026-11-16 to 2026-11-22 | [2026-11-16-physics-engine-week-07](2026-11-16-physics-engine-week-07/FRICTIONAL.md) | Live checks, cache on main, dependency scan, branch clean-up |
| 08 | 2026-11-23 to 2026-11-29 | [2026-11-23-physics-engine-week-08](2026-11-23-physics-engine-week-08/FRICTIONAL.md) | Monitor and hours check, dependency scan pull request |
| 09 | 2026-11-30 to 2026-12-06 | [2026-11-30-physics-engine-week-09](2026-11-30-physics-engine-week-09/FRICTIONAL.md) | Staging on main, Gemini quota fix, demo rehearsal |
| 10 | 2026-12-07 to 2026-12-13 | [2026-12-07-physics-engine-week-10](2026-12-07-physics-engine-week-10/FRICTIONAL.md) | Backups, test battery, engine-only load test |
| 11 | 2026-12-14 to 2026-12-20 | [2026-12-14-physics-engine-week-11](2026-12-14-physics-engine-week-11/FRICTIONAL.md) | Mismatch mining, PRs #30 to #36, scheduled jobs, promote workflow tests, battery re-runs, final presentation |

Each weekly folder holds a `FRICTIONAL.md` in the same five-part format: what I worked on, what I tried and expected, where it resisted, what Claude or another person contributed, and what I understand now. Each ends with links to the commits, pull requests and files that show the work.

## How these logs were written, and what they do not claim
- **All eleven logs were written on 16 Dec 2026**, from my dated work log, the pull request and CI history, and my chat history with Claude. They were not written during the weeks they describe, and each log says so on its second line.
- **Hours:** my stated working week is 32 hours. Where a log says "stated weekly hours; not a logged figure", that is what it means. Weeks 01 and 02 say "not recorded", because no dated work record exists for them.
- **AI assistance is disclosed in every log.** Claude wrote most of the scripts, documents and workflows; I ran them, tested them on real systems, read every change before it was committed, and made the decisions. The logs also record mistakes made by Claude and by me that review caught.
- **What is not here:** secrets and keys, the database dump (it holds user emails), and the mid-term report I sent to Jash.

## Main results (all from runs and pull requests linked in the logs)
- **CI-gated deploys:** a good commit deployed, a failing commit did not, a revert deployed; later merged pull requests #6, #7 and #8 through that gate. A promote workflow with a smoke test and a rollback was run on staging (runs #1, #2 and #4: deploy, rollback and redeploy of `main`).
- **Measurement:** the engine answered 5 of 234 numeric benchmark problems; 2 were right and 3 were wrong, all three with a Verified badge. 181 of 234 (77%) were declined before any answer.
- **Honest experiments:** results varied from run to run (only 76% of problems had the same outcome in all three runs of an unchanged prompt), so single runs prove nothing. A held-out test of 149 problems gave 0 answers and was recorded as inconclusive.
- **Operations:** monitoring and a status page, a keep-awake monitor for the live site, a dependency scan (PR #12), a restored database dump with matching row counts, and scheduled backup, backfill and digest jobs. Also merged: input hardening (#33), the production Blueprint (#34) and the parse cache, off by default (#35). The 10 Dec load test covered the engine only.
- **Known issues at the end:** a dropped minus sign can still give a Verified wrong answer (V004, and V005, which passed on 14 Dec and failed on 16 Dec); V009 is declined as a coverage gap; F006 loses typed text when a session ends; coverage is the main limit.
- **Plan items without a recorded outcome:** the qualifier-test re-run (week 7), the penetration test (week 9) and a full-stack load test (weeks 7 and 11). The final regression is partly done (V001 to V016 re-run on staging on 16 Dec, the F cases not) and the production cutover has not happened.

`cache-design.md` in week 06 is the design note for the parse cache.
