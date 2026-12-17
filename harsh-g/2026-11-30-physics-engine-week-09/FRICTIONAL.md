# Physics Engine — Week 09

## 2026-11-30 to 2026-12-06 — staging on main, the Gemini quota fix and presentation week
*Written 2026-12-16 (reconstructed from my work log, pull requests, CI runs and chat history; not written during the week)*

Hours Worked: 32 (my stated weekly hours; not a logged figure) · Meetings: team meeting Wed 2 Dec, 2 PM EST and presentation Thu 3 Dec (scheduled; attendance not recorded)

**What I worked on**
- 2 Dec: set `SUPABASE_SECRET_KEY` on staging (the name only; the value never went into chat, git or this log), then found staging was still building `feature-harsh`, which does not have the guest-limit and problem-log code. I switched staging's branch to `main` in Render.
- 2 Dec: a solve on live returned HTTP 429 (quota) and on staging HTTP 503 (Google overloaded). The parser's default model allows 5 requests a minute and 20 a day on the free tier. I set `GEMINI_PARSE_MODEL` and `GEMINI_TAG_MODELS` to `gemini-flash-lite-latest` on staging and live (a model name, not a secret) and verified an Atwood solve on both (a = 1.96, T = 47.04, Verified).
- 2 Dec: PR #14 (backend) and the landing-page PR #15 deployed to live and staging. I rehearsed the demo examples on live: Atwood, Atwood with symbols, Satellite orbit and Wave: frequency were all Verified; Wave: wavelength was Unverified twice.
- PR #12 (dependency audit) was merged. In the group chat I reviewed Shailly's PR #13, told the group about the Gemini fix, and asked everyone not to press Solve on live or staging before the demo. I received access to the Supabase project and Shailly's data-retention proposal (not answered yet).

**What I tried, and what I expected**
- Tried: set the secret key on staging. Expected: the problem log and guest limits switch on. Result: nothing, because staging ran the old branch.
- Tried: demo rehearsal. Expected: all four examples Verified. Result: Wave: wavelength was Unverified; the parser read a made-up quantity (`coef_sin`) instead of `k_wave` and `omega`. I did not check whether the model change caused it.
- Expected (from my plan of action for week 9): the promotion pipeline and the penetration test. Neither was started this week (see below).

**Where it resisted, and what I did next**
- The quota failure came right before the 3 Dec presentation. I did not use a second project or key to get around the limit, and I did not change code the day before the demo; I changed two settings.
- My mistake: I set the key before checking which branch staging builds. I now check the branch first.
- The planned week 9 items waited because the demo and the backups came first. The promotion pipeline was done in week 11 (PR #30). I have no record of a penetration test being done. I decided not to record a fallback video; the rehearsal screenshots are the fallback.
- My log records no outcome for the 3 Dec presentation, or for the second integrated demo that the plan put in week 8.

**What Claude or another person contributed — accepted, changed, rejected**
- Claude found the 20-a-day limit from the usage page I read out, proposed the settings route (no code change) and checked `server.py` for the variable names from my paste. I made the Render changes and verified each solve myself.
- Atharva set the merge conditions for PR #14; Shailly confirmed all four were done (33 `ci_check` checks, `rls_tests` 115 of 115, frontend 440 of 440).

**What I understand now, and what I still don't**
- Understand: `/health` makes no model call, so the monitor costs no quota; the free tier allows about 40 solves a day on Flash-Lite.
- Still unsure: what the team decided about storing student text; whether the Wave: wavelength problem comes from the model change or from the parser.

**Evidence**
- https://github.com/jashshah127/humanitariansai/pull/12
- https://github.com/jashshah127/humanitariansai/pull/13
- https://github.com/jashshah127/humanitariansai/pull/14
- https://github.com/jashshah127/humanitariansai/pull/15
- Render dashboard (private): deploy `2732880` to live and staging on 2 Dec
