# FACTCHECK — Short

**Backfill for the week of 22–28 Nov 2026, made on 7 Dec 2026.**

Every claim in the Short is a subset of the 16:9 film's claims. Full table and sources: `../FACTCHECK.md`.
Numbers come from `../code/results.json` and are asserted in `../make_sheet.py`.

| Beat | Claim | Verdict | Evidence |
|---|---|---|---|
| B00 | "this is an AI voice reading my script" | ✓ | Kokoro am_onyx |
| B20 | 23 Nov: after the build machine was wiped, both videos for the week before were built and checked | ✓ | BUILD-LOG first lines "built 2026-11-23"; FRICTIONAL / BUILD-LOG of the 2026-11-22 folders (rows 2–3) |
| B20 | 24 Nov: PR #446 put 10 weekly folders on main, opened and merged the same day (05:40 and 18:29 UTC on screen) | ✓ | `pr446.json`; merge commit `798f0961` (rows 4–6) |
| B30 | 28 PRs merged, 77 new work folders, 68 with a frictional log, 52 dated before the week | ✓ | `summary` (rows 10–13) |
| B40 | "Work that lives on one machine can vanish." | ✓ (as a lesson) | the wiped build machine (row 2) |
| B90 | "Data: repo git history"; backfill line | ✓ | — |
