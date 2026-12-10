# Physics Engine — Week 09

## 2026-11-16 to 2026-11-22 — Admin problem-log page, guest sign-in, reviewing Shailly's PR
*Written 2026-11-23*

Hours Worked - 32

Planned (mid-point roadmap): Public landing page; examples showcase; SEO basics; cross-browser testing; speed audit.

**What I worked on**
- Wrote a task for Shailly's sheet: save solved problems to `problems_log`, fill topic tags, tests, a data note for me (the table had no code writing to it yet).
- Reviewed Shailly's PR (Supabase sign-in, migrations, problem classifier, problem logging) and resolved merge conflicts in `server.py`, `supabase_auth.py`, `ci_check.py`.
- Rebuilt the history feature as an admin-only problem-log page: `ProblemLogPage`, `ProblemLogDetailPage`, `AdminOnly` gate, filters, admins can correct classifier tags on six columns. Added a shared `Select` component and an admin-only 'Problem logs' button.
- Guest sign-in ('Continue as a guest', 3 problems): Supabase anonymous sign-in, a database function `use_guest_problem` with a per-guest limit and a daily cap across all guests, server-side gating in `server.py`, `GuestBanner`/`GuestLimit` UI.
- Fixed `/login` and deep links returning 404 (SPA fallback) and added CI check `spa_deep_links`; added CI check `guest_limit_rules`.
- Pushed migrations to hosted Supabase myself (I have developer access).

**What I tried, and what I expected**
- Expected the history task to mean per-user history.
- Expected guest limits to work once `guest_limits.py` existed.

**Where it resisted, and what I did next**
- PR review found two blockers: logging started before Q6 was answered, and the tagger used the shared Gemini free-tier quota with no priority for `/solve`. Confirmed Q6 is resolved and current users are teammates, not students.
- `_authenticate()` had a duplicated Supabase check that let errors escape instead of returning 503. Took several debugging rounds on Windows before CI passed.
- Diverged branches and stashing to get the fix onto `feature-shailly`; no force-push.
- I built the history page as per-user on sample data first. A commit message from Shailly showed the real intent was admin-only. Rebuilt it; parked the per-user version on branch `parked-user-history`.
- Guests could solve unlimited problems. A `/me` request showed no `guest` field: the server-side guest code had never been added to `server.py`, even though `guest_limits.py` existed. Added the missing code and its CI check and committed straight away.
- No CAPTCHA available, so the daily cap across all guests is the only protection against abuse.
- I accidentally committed my personal FRICTIONAL.md logs and `commits.txt` to `main` during a merge. Removed them with `git rm --cached` and `.git/info/exclude`; they stay in git history.

**What Claude or another person contributed — accepted, changed, rejected**
- Claude reviewed the PR, wrote the problem-log pages, guest feature and fixes. Claude misread the history task as per-user; I corrected it after Shailly's commit.
- I corrected Claude several times mid-task (what to store for history rows, filter scope, which decisions to defer).
- Claude recommended review before pushing migrations; I pushed them myself.

**What I understand now, and what I still don't**
- Understand: hiding a button is not security; the database and server checks are.
- Open: whether `SUPABASE_SECRET_KEY` and anonymous sign-ins are enabled on the live site.
- Open: the tagger quota fix had not reached `main`.

**Evidence**
- https://github.com/jashshah127/humanitariansai: `server.py` (guest gate, SPA fallback), `guest_limits.py`, `frontend/src/` (ProblemLogPage, AdminOnly, GuestBanner), migration `20261118120000_guest_access.sql`
