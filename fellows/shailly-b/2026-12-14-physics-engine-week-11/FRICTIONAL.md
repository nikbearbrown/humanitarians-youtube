# Week 11 · 2026-12-14 to 2026-12-20 (logged up to 16 Dec) · Final regression pass, live checks, demo preparation

*Written 2026-12-16 from my commit history, pull requests, plan of action and my chats with Claude.*

**Planned:** 32 hours (plan Week 11: final regression pass, fix what it finds, production deployment check, final milestone on 19 Dec). **Meetings:** Mon 14 Dec, Thu 17 Dec.

**Plan for this week:**

| Planned task | Status | Done in |
|---|---|---|
| Final regression pass (sign-in, tagging, dashboard, search) | Done | Week 11 (14 Dec) |
| Fix anything the regression pass finds | Nothing new found so far | Week 11 |
| Production deployment check | Mostly done; manual click-through still to do | Week 11 |
| Final milestone: full backend/AI system live and demoed by 19 Dec | Upcoming | — |

## 1. What I worked on
- 14 Dec: final regression pass. Offline checks 42/42, database tests 196/196 on a fresh database with all 21 migrations, golden set 16/16, frontend tests 530/530. Wrote it up in `docs/final-regression.md`. PR #32 merged 15 Dec.
- 14 Dec: checked the live project. The live site runs main at `c76d07a`. Security headers, deep links, the request size limit and signed-out refusals all work. All 4 scheduled database jobs ran without errors. I also went through the Supabase advisor warnings; each one is either intended or already known.
- This week: reviewed the CI/CD lead's pull request for scheduled jobs (daily backfill, weekly digest), PR #36, merged 16 Dec.
- This week: the CI/CD lead could not create a database key, because that needs owner access. I created a separate key just for GitHub Actions and saved it straight into the repository's secrets, so it was never pasted into chat or a document.
- This week: gave the frontend lead admin access to the app.
- This week: wrote a summary of all my backend work for the team's final presentation.
- 16 Dec: restyled the final demo deck, changing only colours, layout and visuals, not the wording. At the team's request, slide 6 now names one presenter.

## 2. What I tried, and what I expected
- Expected the regression pass to show whether anything had broken since the week 9 and 10 changes went live.
- Expected the scheduled weekly digest to have a first run before the demo.
- Expected the CI/CD lead to be able to create the key the scheduled jobs need himself.

## 3. Where it resisted, and what I did next
- The first scheduled digest run falls on Mon 21 Dec, after the 19 Dec deadline. For the demo it has to be run once by hand.
- The CI/CD lead's account could not create keys. I created one for GitHub Actions only and stored it as a repository secret, so it can be removed later without touching anything else.
- Deck: the logo in the footer was invisible on my screen, because the colour effect used on it did not render in my browser. I replaced it with a plain white copy of the logo, which shows everywhere.

## 4. What Claude or another person contributed — accepted, changed, rejected
- Claude ran the test suites and live checks, wrote the regression document and the work summary, restyled the deck and drafted messages. I reviewed the results, decided what counted as an open item, and approved the key and access changes.
- Changed: the deck styling went through several rounds of my feedback (colours, logo, short lines, presenter labels).
- The frontend lead merged PR #32. The CI/CD lead's PRs #30 and #33–#36 were merged this week.

## 5. What I understand now, and what I still don't
- A regression pass is a snapshot. It only means something with the commit and date written next to it.
- Keys go through the secret store, never through chat, and each tool gets its own key so it can be revoked on its own.
- Still open: manual click-through on the live site (admin, user, guest, password reset); one manual digest run for the demo; final demo and sign-off on 19 Dec.

## Evidence
- PR #32: https://github.com/jashshah127/humanitariansai/pull/32
- Commits: [677a522](https://github.com/jashshah127/humanitariansai/commit/677a522) final regression pass- PR #36 (scheduled jobs, CI/CD lead): https://github.com/jashshah127/humanitariansai/pull/36
