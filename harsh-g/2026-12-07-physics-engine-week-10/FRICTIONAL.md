# Physics Engine — Week 10

## 2026-12-07 to 2026-12-13 — backups, the test battery and the load test
*Written 2026-12-16 (reconstructed from my work log, pull requests, CI runs and chat history; not written during the week)*

Hours Worked: 32 (my stated weekly hours; not a logged figure) · Meetings: team huddle Thu 10 Dec (attendance not recorded)

**What I worked on**
- Backups: created a read-only login `backup_job` on the Supabase project (Free plan, no automatic backups), took the first manual dump (7 Dec) and restored it into a throwaway database on my laptop; the row counts of the 8 public tables matched. The dump contains user emails, so it is private and not in git.
- Scheduled backup workflow (`db-backup.yml`): runs 1 and 2 (7 Dec) failed because the stored connection string was malformed; run 3 failed on authentication. On 9 Dec I reset the login to a letters-and-digits password, tested it from my laptop, updated the GitHub secret, and re-ran run 3, which passed. The first two scheduled runs (#4 on 12 Dec and #5 on 13 Dec) passed by themselves.
- 7 Dec solve failures: the Render log showed three "[guest] limit check failed" lines matching three 503s, because live has no `SUPABASE_SECRET_KEY` on purpose. I explained this to Atharva.
- 9 Dec: ran 25 of the 62 test cases from Prof. Nik on live: 17 passed, 4 failed, 1 errored and 3 were not run. Findings: a negative mass or time loses its minus sign and still shows Verified (V004, V005); a km/h problem comes back Unverified (V009); a session ending gives no message and loses typed text (F006). I pushed the results on `test-results-harsh` with a pull request.
- 10 Dec: ran a local load test of the engine with the model call faked (no Gemini quota). It covers the engine only, not the full three-service stack.
- Made a one-page weekly report, a 5-slide update deck and a meeting script.

**What I tried, and what I expected**
- Tried: the backup workflow. Expected: a green run on the first try. Result: three failures before it passed.
- Tried: the test battery. Expected: the new Needs-review check to catch negative inputs. Result: it works for a missing unit and faster-than-light, but not for a negative mass or time.
- Expected (from my plan of action for week 10): the final accuracy report, production infrastructure as code, the evaluation methodology document and a documentation pass. None was done this week; the backups and the battery came first (see below). Production infrastructure as code was done in week 11 (PR #34), and the two documents were reviewed in week 11.

**Where it resisted, and what I did next**
- The backup failures taught me to test the login on my own machine before blaming the workflow.
- Screenshots had my email in them; I cropped them before committing, because the repository is public.
- Five test notes first cited screenshots that were never saved; I rewrote them to say they were not captured.
- A load test with the real model is not possible on the free quota, so the load test is engine-only and local. I state that limit in the results.

**What Claude or another person contributed — accepted, changed, rejected**
- Claude helped me write and debug the backup workflow and the test scripts and read the logs; I ran every command and made the Render, GitHub and Supabase changes myself.
- Atharva's engine change `cf51a31` (Needs review for negative inputs, missing units and faster-than-light) is in `main` through PR #21; I tested it.

**What I understand now, and what I still don't**
- Understand: a backup is not a backup until it has been restored; Verified does not always mean correct (V004, V005).
- Still unsure: whether the sign is lost when the problem is read or later (an inference, not confirmed in code); whether live serves an old frontend bundle (an inference).

**Evidence**
- https://github.com/jashshah127/humanitariansai/pull/21 and https://github.com/jashshah127/humanitariansai/commit/cf51a31
- Test results branch: https://github.com/jashshah127/humanitariansai/tree/test-results-harsh
- Backup workflow: https://github.com/jashshah127/humanitariansai/actions/workflows/db-backup.yml (runs #4 on 12 Dec and #5 on 13 Dec)
