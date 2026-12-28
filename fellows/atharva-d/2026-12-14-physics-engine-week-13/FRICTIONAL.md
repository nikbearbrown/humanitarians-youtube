# Physics Engine — Week 13 (final week)

## 2026-12-14 to 2026-12-20 — Final regression, fixes, production verification, handoff
*Written 2026-12-16*
Hours worked: 32

Planned (co-op plan): final full regression pass; fix what it finds; production deployment and final verification.

**What I worked on**
- 14 Dec: final regression pass on `main`. Results recorded in `final-regression.md`: `ci_check.py` 42/42, `rls_tests.py` 196/196, golden set 16/16, frontend tests 530/530; live site security headers, direct page loads, 413 on oversized requests and 401 on signed-out calls all correct; all 21 migrations applied on live; no new database issues. 
- 14 Dec: Harsh re-ran the 4 battery cases that failed on 9 Dec, on the live site at commit `89da84b3` (my README merge, confirmed on `/health`). 1 passed (V005, minus sign now kept), 3 failed:
  - V004: "mass -4 kg" loses its minus sign and gets Verified. A fix is in PR #26.
  - V009: deceleration problem; no formula card, so the engine declined. No wrong answer shown.
  - F006: signing out in another tab sends you to login with no message, and the typed problem is lost.
- 15 Dec: diagnosed the password-reset bug found in the live check: the email link opens `localhost` because the Render address is not on Supabase's redirect allow-list.
- 15 Dec: made architecture diagrams for better understanding and final presentation.
- 16 Dec: Production deployment by Harsh; I verified the live site afterwards

**What I tried, and what I expected**
- Expected the regression re-run to pass after last week's fixes. Only V005 improved; V004 and F006 were the same as 9 Dec.

**Where it resisted, and what I did next**
- V004's minus sign is lost when the model reads the problem, before `sanity.py` can see it. So the negative-input check never fires.
- Supabase's `config.toml` only changes the local setup. Production redirect URLs have to be set in the dashboard.

**What Claude or another person contributed — accepted, changed, rejected**
- Claude diagnosed the password-reset bug, reviewed the cache commit and drew the architecture diagrams.
- Harsh ran the live regression re-run and owns deployment.

**What I understand now, and what I still don't**
- A safety check is only as good as its input: if parsing drops information, checks after it can't catch the problem.

**Evidence**
- `final-regression.md` (14 Dec), `2026-12-14-harsh-regression.json`
- Live commit on 16 Dec: `45119b9`