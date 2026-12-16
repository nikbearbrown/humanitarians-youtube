# Week 10 · 2026-12-07 to 2026-12-13 · Week 7 live, security review, data retention, load test, weekly AI digest

*Written 2026-12-08 from my commit history, dated findings log, plan of action and my chats with Claude. Completed on 2026-12-16 for 9–13 Dec.*

**Planned:** 32 hours (plan Week 10: weekly AI digest for admins, tests, connection pooling + backups, documentation). **Meetings:** Mon 7 Dec, Thu 10 Dec.

**Plan for this week:**

| Planned task | Status | Done in |
|---|---|---|
| Weekly AI digest for admins | Done | Week 10 (9 Dec) |
| Tests | Done (digest tests added) | Week 10 (9 Dec) |
| Connection pooling + backups | Done (checked and written up; daily backups run by the CI/CD lead) | Week 10 (9 Dec) |
| Documentation | Done | Week 10 (7–9 Dec) |

The first two days finished the plan week 9 tasks.

## 1. What I worked on
- 7 Dec: merged main into the week 7 branch; re-dated the 3 migrations so they apply after main's; applied to the live project (dry run first). PR #17 merged the same day.
- 7 Dec: data-retention policy (doc) and a nightly job that deletes saved problems older than 90 days. Built and tested; not on the live project until the team agrees on 90 days.
- 7 Dec: security review of the live database, server and git history. 6 issues fixed (extra permissions on tables, two functions, browser security headers, request size limits, error messages); 4 recommendations. Tests 155/155.
- 7 Dec: load test on a local copy with stand-in AI: 150 solves at once and up to 50,000 saved problems. 2 issues found and fixed (below). Tests 156/156.
- 7–8 Dec: presentation for the team summary meeting with the professor; opened the Supabase, GitHub and live-site tabs for the demo.
- 8 Dec: gave the professor and another faculty member admin access to the app and invited them to the Supabase organization.
- 8 Dec: the CI/CD lead agreed to 90 days, with conditions: embeddings are deleted too, a test that names, emails and phone numbers are removed, and backups kept 30 days.
- 9 Dec: added removal of names people type about themselves ("my name is …") before a problem is saved, with a test that runs through the real database.
- 9 Dec: sent the security fixes, load-test fixes and 90-day retention live (backup, dry run, push, check). Extra permissions gone, signed-out calls refused, nightly delete job running.
- 9 Dec: weekly AI digest for admins. The database counts the week's numbers; the AI only writes a short summary from those numbers. If it uses a number that isn't in the data, the summary is thrown out and a plain one is used. An empty week makes no AI call. Live the same day; browser roles cannot run or change it.
- 9 Dec: documentation: production readiness (no direct database connections, 1 of 60 used, 12 MB; backups by the CI/CD lead), backend guide, API contract update. PR #20 merged 9 Dec.
- 9 Dec: opened a pull request with my frictional logs, weeks 01–10.

## 2. What I tried, and what I expected
- Expected the week 7 migrations to apply on top of main's. The tool refuses migrations dated before ones already applied.
- Expected the logger to keep up with a classroom burst, and the "most asked by meaning" panel to stay fast with its row limit.
- Expected the live site to be at the address in the deploy doc.
- Expected the AI digest to only repeat the numbers it was given.

## 3. Where it resisted, and what I did next
- Migration order: re-dated the 3 unapplied migrations to 7 Dec (they had never reached a shared database).
- Load test: a burst of 150 lost 50 records, because saving waited behind the slow AI calls. Split into save first, tag later; now 150 of 150 saved.
- Load test: "most asked by meaning" failed at 10,000 problems; its row limit only covered one side of the comparison. Bounded both sides; now under 2 s at 50,000.
- Security: browser roles still had every table privilege by default; only the row rules stopped them. Took the extra privileges away.
- Live site: the address in the deploy doc returns 404; the working one is physics-engine-hr0x.onrender.com.
- Sending the security and load-test fixes live had to wait, because a push applies every pending migration, including the retention one that wasn't agreed yet. Once the CI/CD lead agreed on 8 Dec, all of it went live together on 9 Dec.
- Digest: my first check for invented numbers flagged "12", which came from the date 2026-12-07, not from a made-up figure. Dates are now checked as whole dates.

## 4. What Claude or another person contributed — accepted, changed, rejected
- Claude wrote the migrations, code, tests, docs and slides, and drafted messages. I reviewed each step, chose what went live, and approved the live changes and access grants.
- Changed: the slides were rewritten several times at my request to be simpler and less technical.
- The frontend lead merged PR #17. PR #20 merged 9 Dec.

## 5. What I understand now, and what I still don't
- Default database permissions are wide; rules alone are one layer, not two.
- Keep the step you can't lose (saving) apart from the slow step (AI tagging).
- A row limit has to cap the whole calculation.
- Let the AI write words, not numbers, and check every number it writes against the data.
- Still open at the end of the week: scheduled runs for the backfill and the digest (CI/CD lead); final regression pass; final launch 19 Dec.

## Evidence
- PR #17: https://github.com/jashshah127/humanitariansai/pull/17
- Commits: [8e4751d](https://github.com/jashshah127/humanitariansai/commit/8e4751d) week 7 re-dated · [7f8c241](https://github.com/jashshah127/humanitariansai/commit/7f8c241) data retention · [2d4696d](https://github.com/jashshah127/humanitariansai/commit/2d4696d) security review · [f644b6c](https://github.com/jashshah127/humanitariansai/commit/f644b6c) load test · [e6deb18](https://github.com/jashshah127/humanitariansai/commit/e6deb18) weekly admin digest · [d431e79](https://github.com/jashshah127/humanitariansai/commit/d431e79) production readiness and docs
- PR #20: https://github.com/jashshah127/humanitariansai/pull/20
