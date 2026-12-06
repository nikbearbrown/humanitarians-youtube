# FACTCHECK.md — Timesheet Redesign – Staging, Part 1: Setting Up the Safe Way

Checked against `nikbearbrown/humanitarians_html PR #16` and Mohan's notes. Only public GitHub data was read; no database or secret was accessed.

| Claim | Evidence | Status |
|---|---|---|
| Procedure: base schema, preflight, 4 migrations, staging_app via SQL, grants, checks, seed, isolation | https://github.com/nikbearbrown/humanitarians_html/blob/4fa5909e81ed8670678840a8937b2eea57ad15a4/sql/staging/README.md (commit 4fa5909) | VERIFIED (GitHub) |
| Safety checks 0 of 16 before → 16 of 16 after | Mohan's notes (Neon console) | FROM MOHAN'S NOTES |
| app_role_check 10/10; verify-app-role 17/17 | Mohan's notes; expected counts in the guide | FROM MOHAN'S NOTES |
| 7 example accounts, 2 projects; isolation check passed | Mohan's notes; seed and check in the guide | FROM MOHAN'S NOTES |
| A guard stopped the first login attempt | Mohan's notes | FROM MOHAN'S NOTES |
| Password changed after appearing in a screenshot | Mohan's notes | FROM MOHAN'S NOTES |

FROM MOHAN'S NOTES = Mohan's own report with no public record to check it against. The video states these as his account and adds no numbers beyond his notes.
