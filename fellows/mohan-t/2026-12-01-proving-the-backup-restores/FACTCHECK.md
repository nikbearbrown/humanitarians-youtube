# FACTCHECK.md — Timesheet Redesign – Staging, Part 2: Proving the Backup Restores

Checked against `nikbearbrown/humanitarians_html PR #16` and Mohan's notes. Only public GitHub data was read; no database or secret was accessed.

| Claim | Evidence | Status |
|---|---|---|
| Restore procedure: before, after, point-in-time branch, compare | https://github.com/nikbearbrown/humanitarians_html/blob/4fa5909e81ed8670678840a8937b2eea57ad15a4/sql/staging/README.md step 12; sql/staging/04_restore_check.sql | VERIFIED (GitHub) |
| Restore result 0 → 1 → restored 0 | Mohan's notes (Neon console) | FROM MOHAN'S NOTES |
| Converted between UTC and local time for the restore point | Mohan's notes | FROM MOHAN'S NOTES |
| 27 Nov: variable names and branch sent, never values | Mohan's notes; guide section B says names, never values | FROM MOHAN'S NOTES |
| 1–3 Dec: meeting, Mailtrap test inbox, safe value hand-over | Mohan's notes | FROM MOHAN'S NOTES |
| Preview tests not yet run | Mohan's notes; PR #16 unchanged since 4fa5909 | VERIFIED (GitHub) |

FROM MOHAN'S NOTES = Mohan's own report with no public record to check it against. The video states these as his account and adds no numbers beyond his notes.
