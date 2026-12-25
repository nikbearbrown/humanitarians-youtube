# Weekly hours — 2026-12-07 to 2026-12-13

> Reconstructed from the project record and my working sessions. Hours are my own estimate. Weeks run Monday to Sunday.

**Fellow:** Chinnasurya V.  
**Project:** Medhavy Hub — Canvas LTI 1.3 integration  
**Agreement:** 1 Nov 2026 — 13 Dec 2026

| Activity | Hours | Record / artifact |
|---|---:|---|
| The LTI documentation expanded into a handbook someone can follow cold: the moving parts explained from zero, a full setup path from keypair to Developer Key to platform registration, a run-and-verify section, and a troubleshooting table of the failures actually hit | 9 | `Medhavy/medhavi-hub`, `medhavy-2.0/09-canvas-lti-integration.md` |
| Coordination with Chaitanya on Medhavy 2.0 so the LTI section fits the structure and conventions of the rest of the folder rather than sitting beside it | 1.5 | Working session (9 Dec) |
| Quiz backend filed after a build failure was traced to three routes importing a Supabase singleton the client module does not export; schema, grading, validation and routes brought type-clean | 4 | `Medhavy/medhavi-hub`, `feat/canvas-lti-quiz-backend` |
| Database scripts reconciled against the migration set: the quiz schema filed alongside the routes it backs, and the consolidated local setup script checked migration by migration, which showed it had drifted and omits the two row level security migrations | 3 | `Medhavy/medhavi-hub`, `db-migrations/` |
| Canvas platform and deployment registration scripts filed, so the database rows a launch actually reads are written by script rather than by hand in the dashboard | 1.5 | `Medhavy/medhavi-hub`, `feature/lti-integration` |
| Branch housekeeping: the hardening commits consolidated onto a single working branch and the stale branch name corrected in the November work record | 1 | `Medhavy/medhavi-hub`, `feature/lti-integration` |
| Reading and updating the project and handoff documents | 2 | My estimate |
| Connecting with other team members | 0.5 | Weekly check-ins |
| Weekly team meeting | 2 | Weekly meeting |
| **Total** | **24.5** | **22.5 project + 2 supervision** |

Week of 2026-12-07 to 2026-12-13. Total 24.5 hours. Below 20: no.
