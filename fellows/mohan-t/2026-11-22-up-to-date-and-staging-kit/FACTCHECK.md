# FACTCHECK.md — Timesheet Redesign – Week 4: Up to Date, and a Staging Kit

Checked against `nikbearbrown/humanitarians_html PR #16` and Mohan's notes. Only public GitHub data was read; no database or secret was accessed.

| Claim | Evidence | Status |
|---|---|---|
| Main removed Grant opportunities (revert 9259a5f, 24 Nov) | main commit history | VERIFIED (GitHub) |
| Conflict in 3 files; resolved by following main; branch 0 behind | commit 3393eaf; Mohan's notes for the counts | VERIFIED (GitHub) / FROM MOHAN'S NOTES |
| Main's own Developer access regression failing since the revert | main CI: failure on 9259a5f, success before | VERIFIED (GitHub) |
| PR removes the 2 stale grants tests | commit 3393eaf; Mohan's notes | VERIFIED (GitHub) |
| 84/84 and 23/23 at 3393eaf; CI green | CI runs 45708011131, 45708011128: success | VERIFIED (GitHub) |
| Requested staging-only access; names never secret values | Mohan's notes | FROM MOHAN'S NOTES |
| 13-step staging kit, staging_app login, 7 fake accounts, unusable passwords | commit 4fa5909; sql/staging/README.md | VERIFIED (GitHub) |
| Guard against real accounts; 17 permission checks; two-session test | commit 4fa5909 | VERIFIED (GitHub) |
| 90/90 and 23/23 at 4fa5909; CI green | CI runs 45711558854, 45711559293: success | VERIFIED (GitHub) |
| Not yet run on staging | Mohan's notes; PR #16 still open | VERIFIED (GitHub) |

FROM MOHAN'S NOTES = Mohan's own report with no public record to check it against. The video states these as his account and adds no numbers beyond his notes.
