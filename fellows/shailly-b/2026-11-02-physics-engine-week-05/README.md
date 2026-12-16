# Week 05: Milestone 1: roles, tests, classifier, problem logging

**Report by Shailly B. · for Week 05, 2 – 8 Nov 2026**

- **Group project:** Physics Engine for Medhavy · [repository](https://github.com/jashshah127/humanitariansai)
- **Individual project:** backend, database and AI layer of the Physics Engine
- **Project manager:** [Jash S.](../../jash-s/)
- **Role:** Full Stack Engineering Co-op · **GitHub:** [@Shellsss29](https://github.com/Shellsss29)
- **Hours:** 32 planned (plan of action). I did not keep a separate daily timesheet.
- **Slides: none in this folder.** The rule to upload weekly decks to the fellows folder starts on 1 December 2026; this week is before that.
- **Videos:** none linked for this week.
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)
- **Reporting pull request:** [humanitarians-youtube #564](https://github.com/nikbearbrown/humanitarians-youtube/pull/564)

## What I did

1. 3 Nov: role management (admins only; the last admin can't be removed) and GET /me; applied to the hosted project.
2. 3 Nov: database security test suite through the real API (43 checks by 4 Nov); auth architecture doc.
3. 3 Nov: AI classifier (card-first topics, schema-enforced Gemini, review flags) and accuracy tool; circuit breaker.
4. 3 Nov: removal of emails, phones, links and IDs before saving; background problem logging; frontend API contract; regression pass.
5. 4 Nov: classifier accuracy 29 of 29 on the formula-card answer key; live demo; draft PR #9; mid-term report.

## Evidence for each claim

| Claim | What backs it | Evidence class |
|---|---|---|
| Milestone 1 backend | [PR #9](https://github.com/jashshah127/humanitariansai/pull/9) | Merged pull request (merged 15 Nov) |
| Roles, tests, classifier, redaction, logging | [3a5f1ca](https://github.com/jashshah127/humanitariansai/commit/3a5f1ca) roles · [5e43e94](https://github.com/jashshah127/humanitariansai/commit/5e43e94) tests · [905df90](https://github.com/jashshah127/humanitariansai/commit/905df90) classifier · [f8eed0d](https://github.com/jashshah127/humanitariansai/commit/f8eed0d) redaction · [ec1dea2](https://github.com/jashshah127/humanitariansai/commit/ec1dea2) logging | Committed code |
| 29 of 29 accuracy | [FRICTIONAL.md](FRICTIONAL.md) and the evaluation result files | Reported by me |

**Blockers:** Free Gemini tier: 20 requests a day per model. Grade and difficulty definitions still open.

**Next:** Get PR #9 merged; roles on the live project (week 06).
