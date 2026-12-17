# Physics Engine — Week 04

## 2026-10-26 to 2026-11-01 — staging, the deploy gate and the first evaluation runs
*Written 2026-12-16 (reconstructed from my work log, pull requests, CI runs and chat history; not written during the week)*

Hours Worked: 32 (my stated weekly hours; not a logged figure) · Meetings: Mon 26 Oct (the Thu 29 Oct meeting did not take place)

**What I worked on**
- Built `physics-engine-staging` on Render and set it to deploy only after CI passes.
- Tested the gate with three commits, wrote staging as code (validated, not applied), and opened PR #6 and PR #7.
- Sampling plan, a 100-problem pilot and a 250-problem batch of the benchmark, a health-probe script with an overnight run, and a findings document.
- 26 Oct: merged `origin/feature-atharva` (Shailly's backend work and Atharva's sign-in pages) into `feature-harsh`, fast-forward to `574593c`, and pushed. `ci_check.py` passed on that code.
- 26 Oct: rescored the baseline by value and by asked quantities only (11 of 16, and 15 to 16 of 16), read the raw replies for all five failing problems, and revised `baseline-methodology.md` to version 3.

**What I tried, and what I expected**
- Tried: a good commit, a deliberately failing commit, then a revert. Expected (from my plan of action): a dummy change deploys automatically, and the full pipeline works end to end.
- Tried: parse-accuracy runs on the real parser. Expected (from my plan of action): a number for the parser at scale, which had never been measured before; and uptime, error-rate and latency monitoring for the deployed engine.

**Where it resisted, and what I did next**
- The first Render service had no `JWT_SECRET`: `/health` said ok while every solve would return 401. I added it and later declared it in `render.yaml` (PR #6).
- Render never deploys a commit that has no checks, and CI only ran on pull requests. Hence a push trigger for `main` (PR #7).
- The parser's default model allows 20 requests a day on the free tier; evaluation runs use a model with 500 a day. This changed the sampling plan.
- The first batch stopped at 139 of 250 problems: the scorer crashed on a text value from the engine. I fixed it and ran the rest separately.
- The engine answered 5 of 234 numeric problems and 3 of those were wrong, each with a Verified badge.
- Free instances sleep: a first request takes about 31 seconds. Overnight probe of staging: 21 of 21 healthy.
- Opening `/app` directly on staging returned `not found` (a known gap at the time).
- The joint Milestone 1 demo was not held, because the 29 Oct meeting did not take place.
- Two other plan week 4 items did not happen this week: the error taxonomy (done 2 to 3 Nov, week 05) and the status page (published 9 Nov, week 06).
- About 90 frontend files showed as modified after switching branches (line endings and a rebuilt `dist/`). I confirmed with `git diff --ignore-cr-at-eol` that nothing real had changed, then restored them.
- `git add .` would have staged `frontend/.env.local` on branches cut from `main`, so I stage files by name.
- The asked-quantities baseline rule was defined after I saw the strict result. The methodology document says so.

**What Claude or another person contributed — accepted, changed, rejected**
- Claude drafted the Render, CI and evaluation steps, the scripts (`monitor.py`, `run_sample.py` and others) and the documents. I ran them and pasted the real output.
- Claude pointed out that the asked-quantities rule was chosen after seeing the results. I kept that caveat in the baseline document.
- I decided to go ahead with staging without waiting for Jash. I suggested holding a push until the overnight probe finished, so a redeploy would not look like an outage, and Claude agreed.

**What I understand now, and what I still don't**
- Understand: a service can start and still be unusable (a missing secret); deploys need a check that actually runs. Most declined problems are coverage gaps, not parser faults.
- Still unsure: whether the team's own live service has the same settings as mine. I can only see my own.

**Evidence**
- https://github.com/jashshah127/humanitariansai/commit/f064301 (good test commit)
- https://github.com/jashshah127/humanitariansai/commit/809ca17 (failing commit)
- https://github.com/jashshah127/humanitariansai/commit/c1e4235 (revert)
- https://github.com/jashshah127/humanitariansai/commit/dd3ecc2 and https://github.com/jashshah127/humanitariansai/commit/474317f (staging as code)
- https://github.com/jashshah127/humanitariansai/commit/767ab33 (evaluation tools)
- https://github.com/jashshah127/humanitariansai/commit/df35f1b (monitoring script and overnight results)
- https://github.com/jashshah127/humanitariansai/pull/6 and https://github.com/jashshah127/humanitariansai/pull/7
- https://github.com/jashshah127/humanitariansai/blob/feature-harsh/physics-engine/docs/findings.md
- https://github.com/jashshah127/humanitariansai/blob/feature-harsh/physics-engine/docs/sampling-plan.md
- https://github.com/jashshah127/humanitariansai/blob/feature-harsh/physics-engine/docs/baseline-methodology.md (version 3, updated 26 Oct)
