# Week 06 · 2026-11-09 to 2026-11-15 · Mid-term report, roles on the live project, admin tag edits

*Written 2026-12-08, reconstructed from my commit history, dated findings log, plan of action and my chats with Claude. Not written at the time.*

**Planned:** 32 hours (plan Week 6: embeddings for every logged problem, "find similar problems", search API, tests). **Meetings:** Mon 9 Nov, Thu 12 Nov.

**Plan for this week:**

| Planned task | Status | Done in |
|---|---|---|
| pgvector embeddings for every logged problem | Not started | Week 09 |
| "Find similar problems" | Not started | Week 09 |
| Search API for the frontend | Not started | Week 09 |
| Tests | Not started | Week 09 |

This week went to the mid-term report, getting PR #9 merged, and the admin rules the frontend's new history page needed.

## 1. What I worked on
- 10 Nov: mid-term report finished; frictional logs for weeks 1–5 written from my records.
- 10 Nov: set app roles on the live project: the frontend lead and I as admins.
- 11 Nov: worked out what was needed for the history page to show real data (the live server needs the database server key; owned by the CI/CD lead) and drafted the message.
- 15 Nov: PR #9 (Milestone 1 backend) merged into main by the frontend lead, with a small merge fix to the sign-in check. I reviewed the fix: correct.
- 15 Nov: admin tag edits for the history page: admins can correct a problem's topic, grade and difficulty; nothing else can be changed, and each edit is stamped. Applied to the live project. Tests 57/57.

## 2. What I tried, and what I expected
- Expected the history page to fill up once PR #9 was merged. It needs the server key on the live server first.
- Expected admin edits to need only an update rule. They also needed column limits, so admins can change the tags but not the problem text.

## 3. Where it resisted, and what I did next
- The manager wasn't answering questions, so I routed decisions through the frontend and CI/CD leads.
- The server key on the live server belongs to the CI/CD lead; I asked him to add it.

## 4. What Claude or another person contributed — accepted, changed, rejected
- Claude wrote the migration, tests and report draft. I reviewed each step and approved applying it to the live project.
- The frontend lead merged PR #9 and fixed the merge.

## 5. What I understand now, and what I still don't
- Row rules decide which rows; column privileges decide which fields. Both were needed for safe admin edits.
- Still open: server key on the live server; the embeddings work (moved to week 09).

## Evidence
- PR #9: https://github.com/jashshah127/humanitariansai/pull/9
- Commits: [5f9ad68](https://github.com/jashshah127/humanitariansai/commit/5f9ad68) admin tag edits · [b661718](https://github.com/jashshah127/humanitariansai/commit/b661718) applied to the live project
