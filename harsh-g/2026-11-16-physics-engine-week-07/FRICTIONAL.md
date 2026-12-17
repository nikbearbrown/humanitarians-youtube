# Physics Engine — Week 07

## 2026-11-16 to 2026-11-22 — checking main, the cache on main, dependency scan and branch clean-up
*Written 2026-12-16 (reconstructed from my work log, pull requests, CI runs and chat history; not written during the week)*

Hours Worked: 32 (my stated weekly hours; not a logged figure) · Meetings: Mon 16 Nov, 4 PM EST (attendance not recorded)

**What I worked on**
- Checked `main` after Atharva merged Shailly's PR #9 on 15 Nov, and again after his PR #11 on 18 Nov (guest access, an admin problem-history page, a new interface, three migrations, new `ci_check` tests). Render deployed `0e27fa8` automatically. I verified `/health` (ok, 31 cards), the new 404 page, `/app` opening directly, and a signed-in Atwood solve (a = 1.96, T = 47.04, Verified, diagram shown).
- Re-applied the parse cache on top of the new `main` as the branch `add-parse-cache-2`; all checks pass, including his guest-limit and SPA tests. I did not open a pull request, because Atharva had asked me to hold it while he edited `ci_check.py`.
- Dependency scan: `pip-audit` and `npm audit --omit=dev` found nothing. I wrote a report-only workflow and ran it once on GitHub from a test branch: green in 57 seconds.
- Pushed my first set of Frictional logs and deleted four merged or empty branches after checking each had nothing unique.
- About 20 Nov: read the Render usage page (27.08 of 750 free instance hours). My manager asked for an uptime pinger to keep the live site awake, and I set up an UptimeRobot monitor on `/health` only (it makes no model call).

**What I tried, and what I expected**
- Tried: copy three files from my branch onto a new branch cut from `main`. Expected: a clean change of three files.
- Tried: the dependency scans. Expected (from my plan of action for week 7): dependency vulnerability scanning in CI. Result: the workflow ran once from a test branch and had no pull request yet (PR #12 was opened on 25 Nov, week 08).
- Expected (from my plan of action for week 7): re-run the qualifier test with symbolic scoring, set up backups with a tested restore, and run a load test of the full stack. Result this week: the qualifier re-run and the load test were not started (the load test first needs the parser model changed from its 20-a-day default), and the backups were blocked without Supabase access.
- Tried: the keep-awake monitor. Expected: no cold starts; I noted that December is tight, because one always-on service uses about 744 of the 750 free hours in a 31-day month.

**Where it resisted, and what I did next**
- The diff stat for the copied files showed 429 deleted lines. `main` had moved, so those copies were older than what is merged, and committing them would have removed others' work. Nothing was committed. I reset the branch to `origin/main` and applied the cache as a small patch on top of `main` instead.
- The cache pull request stayed on hold while Atharva's tests were pending, so the plan item stayed partly done.
- I answered "supabase" when Claude asked what kind of access Shailly had given me, but I had not actually received it. Claude built a plan on that answer; I corrected it once I checked my account. The backups task could not start without that access.
- A command failed because my terminal was still inside the `frontend` folder, so a relative path pointed to the wrong place. I now run `Get-Location` first.

**What Claude or another person contributed — accepted, changed, rejected**
- Claude read `main`'s `_llm()` function from my paste, rebuilt a test copy shaped like it, adapted the patch and wrote the scan workflow. I applied the patch and read the diff myself.
- Claude also gave me wrong instructions that day (copying whole files); the diff stat caught it.
- I stopped Claude when it moved ahead of me on the dependency scan and asked it to explain what the file was for before going on.
- Atharva: the 2-day review rule, and the request to hold the pull request. I accepted both. The manager asked for the pinger; I chose the `/health` target so it costs no model requests.

**What I understand now, and what I still don't**
- Understand: others can merge into `main` at any time, so I check `main` and read the diff before building on it. A green workflow still needs its summary read, and scheduled GitHub runs are best effort.
- Still unsure: whether Jash will accept the December hours risk; when Atharva's tests will land.

**Evidence**
- https://github.com/jashshah127/humanitariansai/commit/9ab3c09 (the cache, first version)
- https://github.com/jashshah127/humanitariansai/commit/b8b56d9 (the cache on the newer `main`, branch `add-parse-cache-2`)
- https://github.com/jashshah127/humanitariansai/commit/0b293e0 (dependency scan, first run)
- https://github.com/jashshah127/humanitariansai/commit/0e27fa8 (deploy of PR #11)
- https://github.com/jashshah127/humanitariansai/commit/40b57bf (Atharva's merge of PR #9)
- https://github.com/jashshah127/humanitariansai/pull/11
