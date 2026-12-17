# Physics Engine — Week 08

## 2026-11-23 to 2026-11-29 — keep-awake monitor check, Render hours and the dependency scan pull request
*Written 2026-12-16 (reconstructed from my work log, pull requests, CI runs and chat history; not written during the week)*

Hours Worked: 24 (the plan's hours for this shorter week; not a logged figure) · Meetings: weekly team meeting (dates not recorded in my log)

**What I worked on**
- 24 Nov: checked the UptimeRobot monitor on the live `/health` (up 3 days 19 hours, 0 incidents, 100% over 7 and 30 days, 141 ms average) and the Render usage page: 102.12 of 750 free hours used, up from 27.08 about four days earlier.
- 25 Nov: read the summary of the first dependency-audit run: "pip-audit: no known vulnerabilities" and "npm audit: no high or critical vulnerabilities in shipped packages". It matched my local audits of 16 Nov.
- 25 Nov: removed the temporary push trigger from the workflow (commit `80a80de`), checked the branch against `main` (nothing new on `main`), and opened PR #12 (1 file, check passed, no conflicts); asked Jash and Atharva to review.
- Followed up with Atharva about his `ci_check.py` tests and the cache pull request, and asked Shailly for access to the Supabase project.

**What I tried, and what I expected**
- Tried: keep the live site awake with the monitor. Expected: no cold starts. Result: the site opens without the wait.
- Expected (from my plan of action for week 8): mine the benchmark mismatches for new misconception patterns, and hold the second integrated demo. Neither happened this week (see below).

**Where it resisted, and what I did next**
- The two planned items depended on things I did not have: the demo needs backups, a load test and a cache on live, and the backups needed Supabase access.
- The December free hours: one always-on service for 31 days is about 744 of 750 hours (my estimate). Render suspends all free web services if the hours run out. I asked Jash on 24 Nov for a decision; no answer is recorded. I kept the ping on.
- My pull request text said the branch check was on 24 Nov, but it was on 25 Nov. I noted it for correction.

**What Claude or another person contributed — accepted, changed, rejected**
- Claude helped me read the scan summary and the Render numbers; I read them on the pages myself. Atharva and Jash were asked to review PR #12. No review is recorded this week.

**What I understand now, and what I still don't**
- Understand: the free hours are the real limit for an always-on pinger. November is safe (about 260 of 750 by the 30th, my estimate) and December is not.
- Still unsure: Jash's decision on the pinger plan; whether Atharva's tests are finished.

**Evidence**
- https://github.com/jashshah127/humanitariansai/commit/80a80de (temporary trigger removed)
- https://github.com/jashshah127/humanitariansai/pull/12 (dependency audit workflow)
