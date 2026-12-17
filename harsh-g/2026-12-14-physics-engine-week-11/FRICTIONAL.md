# Physics Engine — Week 11

## 2026-12-14 to 2026-12-20 — mismatch mining, scheduled jobs, promote workflow and the final presentation
*Written 2026-12-16 (reconstructed from my work log, pull requests, CI runs and chat history; not written during the week)*

Hours Worked: 32 (my stated weekly hours; not a logged figure); the week is not finished · Meetings: team meeting Wed 16 Dec (attended); final presentation Thu 17 Dec

**What I worked on**
- 14 Dec: mined the benchmark mismatches (the plan's week 8 item). I analysed all 13 saved benchmark result files: 1,658 rows, of which 56 were answered and 9 different problems had an engine answer that disagreed with the benchmark. I added no new misconception pattern to `grade_mode.py`, because the wrong answers are mostly engine errors, not student-style misconceptions.
- Merged by 16 Dec: my PRs #33 (input hardening), #34 (production Blueprint and recreation notes) and #35 (the parse cache, off by default; merge commit `59b4a81` on 15 Dec). On 16 Dec my PR #30 (the promote workflow) and PR #36 (the scheduled jobs `backfill-daily` and `digest-weekly`) were merged too, and so was Shailly's #32 (final regression pass). PR #26, which holds the minus-sign fix, is not merged.
- Ran both scheduled jobs from the Actions tab: the dry runs finished green, and I then reported both working on a run with dry-run off. They run daily at 06:43 UTC and on Mondays at 06:11 UTC.
- Promote workflow on staging: run #1 deployed `45119b95` and its smoke test passed (2 min 19 s); run #2, with rollback ticked, put staging back on `3dcaa8bc` and its smoke test passed; run #4 redeployed `main` (`45119b95`) to staging and passed too (2 min 33 s). I added the staging deploy hook as a GitHub secret myself.
- Test battery. 14 Dec: re-ran V004, V005, V009 and F006 on live `89da84b`; V005 passed (Needs review) and the other three failed. 16 Dec: re-ran V001 to V016 on staging `45119b95`: 11 passed (V001, V002, V006, V007, V008, V010, V011, V013, V014, V015, V016), 3 failed (V004, V005, V009), and 2 (V003, V012) showed the right badge but I did not capture their explanation text. The F cases were not re-run. V005 now fails on both staging and live (Verified, v = 30 m/s) although it passed on 14 Dec. The code diff between the two builds shows no parser change, so the cause is not established. I drafted a message to Atharva about it.
- Final accuracy report and evaluation methodology document (plan week 10 items): checked against my work log and findings files, with corrections laid in as suggestions, which I reviewed.
- 16 Dec: Jash created the production environment (reviewers: Shailly, Atharva, Jash and me) and asked for the deploy hooks and for `physics-engine` to move off my Render account before I leave.
- 16 Dec: after the team meeting, which said no new features would be added, I wrote the source file for the final presentation slides and this set of Frictional logs in the program's format.

**What I tried, and what I expected**
- Tried: the first dry run of the scheduled jobs. Expected: green. Result: it failed at the first database read.
- Tried: the promote workflow on staging with a deploy and then a rollback. Expected (from my plan of action for week 9): a promotion pipeline with a tested rollback. Result: all three runs (#1, #2 and #4) passed.
- Expected (from my plan of action for week 11): the final regression and load test across the full production stack, and a production cutover. These are not finished (see below).

**Where it resisted, and what I did next**
- The first dry run failed with "PGRST125 Invalid path specified in request URL" and nothing was written. The `SUPABASE_URL` secret was in the wrong form; I replaced it with the project URL (a public address) and re-ran.
- I could not find the promote workflow in Actions at first; GitHub only lists some workflows until you choose "Show more workflows". I found it from the repository files instead.
- No record of an outcome: the qualifier-test re-run (plan week 7) and the penetration test (plan week 9). The full-stack load test (plan weeks 7 and 11) was not done; the 10 Dec load test covered the engine only. The final regression is partly done, and the production cutover has not happened.
- Known issues I could not fix before the freeze: a dropped minus sign still gives a Verified wrong answer (V004, V005; the fix is in the unmerged PR #26), V009 is declined as a coverage gap, and F006 loses typed text when a session ends in another tab.
- The handover Jash asked for is still to be done at the time of writing. Secrets go through a password manager or a one-time link, never chat or git.

**What Claude or another person contributed — accepted, changed, rejected**
- Claude read the workflow files from my paste, told me which inputs to set for the staging test and the rollback test, and helped me interpret the failed dry run and the run summaries. I ran every workflow and read each summary myself.
- Jash asked for the merges, the deploy hooks and the move off my account. Shailly wrote the final regression document on the branch `regression-1214` (14 Dec).

**What I understand now, and what I still don't**
- Understand: a rollback is only proven when it has been run; a workflow that deploys needs its secrets and its smoke test checked on staging before production.
- Still unsure: the results of the F cases, V003 and V012 in the final regression (V001 to V016 are done, see above); why V005 changed between 14 and 16 Dec; whether the cache will be switched on in production (it was merged off by default); whether problem logging is on in production.

**Evidence**
- https://github.com/jashshah127/humanitariansai/pull/30, https://github.com/jashshah127/humanitariansai/pull/33, https://github.com/jashshah127/humanitariansai/pull/34, https://github.com/jashshah127/humanitariansai/pull/35, https://github.com/jashshah127/humanitariansai/pull/36
- https://github.com/jashshah127/humanitariansai/pull/26 (not merged)
- https://github.com/jashshah127/humanitariansai/pull/32 (Shailly's final regression pass) and https://github.com/jashshah127/humanitariansai/pull/31 (the 14 Dec battery re-run on live)
- Promote workflow: https://github.com/jashshah127/humanitariansai/actions/workflows/promote.yml (runs #1, #2 and #4)
- The 16 Dec battery results for staging are not committed yet.
- All workflow runs: https://github.com/jashshah127/humanitariansai/actions
