# Week 02: Supabase sandbox, AI-tagging research, local setup

**Report by Shailly B. · for Week 02, 12 – 18 Oct 2026**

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

1. 13 Oct: onboarding review of the code; ran the offline checks (all passed).
2. 13 Oct: Supabase sandbox: sign-in, token checks, a test table with 3 row-level security rules (5 of 5 security tests passed), pgvector enabled.
3. 14 Oct: semantic-search prototype: compared two Gemini embedding models on the 16 golden-set problems; 768-number embeddings, index and search function; checked that row rules apply to search.
4. 14–15 Oct: structured-output and confidence tests for AI tagging (schema-enforced output 3 of 3 valid; prompt-only 0 of 3).
5. 15 Oct: local Supabase with the CLI and Docker; first migration (roles and profiles), 6 of 6 behaviour tests.

## Evidence for each claim

| Claim | What backs it | Evidence class |
|---|---|---|
| Tagging test scripts and first migration | [ab66da2](https://github.com/jashshah127/humanitariansai/commit/ab66da2) (committed 20 Oct) | Committed code |
| Test results above | [FRICTIONAL.md](FRICTIONAL.md) and my findings log (kept outside the repo) | Reported by me |

**Blockers:** Gemini free-tier errors (503, 404, 429). Grade and difficulty have no definitions in the repo; raised for the manager.

**Next:** Server sign-in with Supabase tokens and the de-identified problem log (week 03).
