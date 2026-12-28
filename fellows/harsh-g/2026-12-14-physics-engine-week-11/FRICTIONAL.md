# Physics Engine — Week 11

## 2026-12-14 to 2026-12-20 — mismatch mining, scheduled jobs, promote workflow and the final presentation
*Written 2026-12-16 (reconstructed from my work log, pull requests, CI runs and chat history; not written during the week)*

Hours Worked: 32 (my stated weekly hours; not a logged figure); the week is not finished · Meetings: team meeting Wed 16 Dec (attended); final presentation Thu 17 Dec

**What I worked on**
- 14 Dec: mined the benchmark mismatches (the plan's week 8 item). I analysed all 13 saved benchmark result files: 1,658 rows, of which 56 were answered and 9 different problems had an engine answer that disagreed with the benchmark. I added no new misconception pattern to `grade_mode.py`, because the wrong answers are mostly engine errors, not student-style misconceptions.
- By 16 Dec, PRs #33, #34 and #35 were merged. On 16 Dec PR #30 (the promote workflow) and PR #36 (the scheduled jobs `backfill-daily` and `digest-weekly`) were merged too; PR #26, which holds the minus-sign fix, is not merged.
- Ran both scheduled jobs from the Actions tab: the dry runs finished green, and I then reported both working on a run with dry-run off. They run daily at 06:43 UTC and on Mondays at 06:11 UTC.
- Promote workflow on staging: run #1 deployed `45119b95` and its smoke test passed (2 min 19 s); run #2, with rollback ticked, put staging back on `3dcaa8bc` and its smoke test passed. I added the staging deploy hook as a GitHub secret myself.
- 16 Dec: Jash created the production environment (reviewers: Shailly, Atharva, Jash and me) and asked for the deploy hooks and for `physics-engine` to move off my Render account before I leave.
- 16 Dec: after the team meeting, which said no new features would be added, I wrote the source file for the final presentation slides and this set of Frictional logs in the program's format.

**What I tried, and what I expected**
- Tried: the first dry run of the scheduled jobs. Expected: green. Result: it failed at the first database read.
- Tried: the promote workflow on staging with a deploy and then a rollback. Expected (from my plan of action for week 9): a promotion pipeline with a tested rollback. Result: both runs passed.
- Expected (from my plan of action for week 11): the final regression and load test across the full production stack, and a production cutover. These are not finished (see below).

**Where it resisted, and what I did next**
- The first dry run failed with "PGRST125 Invalid path specified in request URL" and nothing was written. The `SUPABASE_URL` secret was in the wrong form; I replaced it with the project URL (a public address) and re-ran.
- I could not find the promote workflow in Actions at first; GitHub only lists some workflows until you choose "Show more workflows". I found it from the repository files instead.
- Known issues I could not fix before the freeze: a dropped minus sign still gives a Verified wrong answer (V004, V005; the fix is in the unmerged PR #26), V009 is declined as a coverage gap, and F006 loses typed text when a session ends in another tab.
- The handover Jash asked for is still to be done at the time of writing. Secrets go through a password manager or a one-time link, never chat or git.

**What Claude or another person contributed — accepted, changed, rejected**
- Claude read the workflow files from my paste, told me which inputs to set for the staging test and the rollback test, and helped me interpret the failed dry run and the run summaries. I ran every workflow and read each summary myself.
- Jash asked for the merges, the deploy hooks and the move off my account. Shailly wrote the final regression document on the branch `regression-1214` (14 Dec).

**What I understand now, and what I still don't**
- Understand: a rollback is only proven when it has been run; a workflow that deploys needs its secrets and its smoke test checked on staging before production.
- Still unsure: the results of the final regression on the 25 battery cases; whether the cache pull request will be merged; whether problem logging is on in production.

**Evidence**
- https://github.com/jashshah127/humanitariansai/pull/30, https://github.com/jashshah127/humanitariansai/pull/33, https://github.com/jashshah127/humanitariansai/pull/34, https://github.com/jashshah127/humanitariansai/pull/35, https://github.com/jashshah127/humanitariansai/pull/36
- https://github.com/jashshah127/humanitariansai/pull/26 (not merged)
- Promote workflow: https://github.com/jashshah127/humanitariansai/actions/workflows/promote.yml (runs #1 and #2)
- All workflow runs: https://github.com/jashshah127/humanitariansai/actions
