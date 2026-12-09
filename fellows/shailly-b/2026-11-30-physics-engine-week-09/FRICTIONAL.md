# Week 09 · 2026-11-30 to 2026-12-06 · Admin dashboard, similar problems, trends/export/alert (plan weeks 5–7)

*Written 2026-12-08, reconstructed from my commit history, dated findings log, plan of action and my chats with Claude. Not written at the time.*

**Planned:** 32 hours (plan Week 9: security review, load test, fixes, data-retention policy). **Meetings:** Mon 30 Nov, Thu 3 Dec.

**Plan for this week:**

| Planned task | Status | Done in |
|---|---|---|
| Full security review | Not started | Week 10 |
| Load test | Not started | Week 10 |
| Fixes from the above | Not started | Week 10 |
| Data-retention policy | Not started | Week 10 |

This week caught up the backend for plan weeks 5, 6 and 7 instead.

## 1. What I worked on
- 30 Nov: pulled main and resolved conflicts first. Admin dashboard design doc; dashboard numbers (totals, breakdowns by topic/grade/difficulty, most-asked) as admin-only database functions. Tests 85/85.
- 30 Nov: embeddings for every saved problem; a catch-up script for problems missing tags or embeddings; "find similar problems" (admins only) and a search API for the frontend; most-asked v2, which groups questions with the same meaning. PR #13 merged.
- 1 Dec: plan week 7: trend over time, CSV export, and an hourly alert when Unverified answers spike. Tests 140/140. PR #14 opened.
- 1 Dec: weekly presentation, full documentation and a plain-language guide for the manager.
- 2 Dec: the frontend lead's review of PR #14: updated from main, kept every check from both sides, admin check moved before any AI call on the search, locked down two leftover test tables. PR #14 merged; applied to the live project after a dry run; full backup taken first.
- 2 Dec: invited the CI/CD lead to the Supabase project for the backup task; he confirmed the tagging model setting and checked the staging logs.
- 3 Dec: manager's sign-in access: made him app admin and checked his project membership. Staging runs an older build, so it needs a redeploy.
- 3 Dec: one-page weekly report (26 Nov – 2 Dec).

## 2. What I tried, and what I expected
- Expected the embeddings migration to apply to the live project cleanly, as it did locally.
- Expected a database reset to fix the manager's access (it was suggested to me). Checked first: a live reset deletes everything and fixes nothing.

## 3. Where it resisted, and what I did next
- First push to the live project stopped part-way: an October test had installed the vector add-on in a different place. Nothing was changed (automatic rollback). Wrote a migration to move it, rehearsed on a separate copy, then pushed.
- The CSV test compared raw text and failed on a correctly quoted value. Switched to a proper CSV reader.
- A planted mistake in the alert (minimum-problems rule removed) was caught twice by the tests.
- Merge with main had conflicts in the offline checks; kept every check from both sides.
- Manager couldn't see admin pages: the role was fixed in the database; the site he used was the older staging build.

## 4. What Claude or another person contributed — accepted, changed, rejected
- Claude wrote the migrations, code, tests, docs and the presentation and report drafts. I reviewed each step, chose the order, and approved every push to the live project.
- Rejected: resetting the live database.
- The frontend lead reviewed and merged PR #13 and #14 and built the dashboard screen; the CI/CD lead handled model settings and staging.

## 5. What I understand now, and what I still don't
- Counting in the database is correct over every row and leaks nothing; counting in the browser only sees what was loaded.
- Always dry-run and back up before changing the live database.
- Still open: plan week 9 tasks; Milestone 2 demo; backups on the free plan.

## Evidence
- PRs: https://github.com/jashshah127/humanitariansai/pull/13 · https://github.com/jashshah127/humanitariansai/pull/14
- Commits: [10fe286](https://github.com/jashshah127/humanitariansai/commit/10fe286) dashboard functions · [7ede652](https://github.com/jashshah127/humanitariansai/commit/7ede652) embeddings · [5fd3462](https://github.com/jashshah127/humanitariansai/commit/5fd3462) backfill · [56defaa](https://github.com/jashshah127/humanitariansai/commit/56defaa) similar problems · [f2fac4d](https://github.com/jashshah127/humanitariansai/commit/f2fac4d) search API · [b767b38](https://github.com/jashshah127/humanitariansai/commit/b767b38) most-asked by meaning · [1e4f4ee](https://github.com/jashshah127/humanitariansai/commit/1e4f4ee) trend · [96c0d56](https://github.com/jashshah127/humanitariansai/commit/96c0d56) CSV export · [803ac2b](https://github.com/jashshah127/humanitariansai/commit/803ac2b) spike alert · [07315f1](https://github.com/jashshah127/humanitariansai/commit/07315f1) vector add-on move · [4a7ebc1](https://github.com/jashshah127/humanitariansai/commit/4a7ebc1) review fixes
