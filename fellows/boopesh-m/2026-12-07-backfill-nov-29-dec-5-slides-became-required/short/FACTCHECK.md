# FACTCHECK — The Week Slides Became Required (Short)

**Backfill for the week of 29 Nov – 5 Dec 2026, made on 7 Dec 2026.**

Every claim in the Short is a subset of the 16:9 film's claims. Full table, sources and limits:
`../FACTCHECK.md`. Numbers come from `../code/results.json` and are asserted in `../make_sheet.py`.

| Beat | Claim | Verdict | Evidence |
|---|---|---|---|
| B00 | "this is an AI voice reading my script"; composer lines "102 of the 142 dated before the week", "10 slides.html files, from 4 fellows" | ✓ | Kokoro am_onyx; work_by_date, slides_after_rule |
| B10 | "From December first, fellows save each weekly deck as slides dot H T M L" | ✓ | fellows/README.md rule (added 20 Nov 2026, `9278e113`) |
| B10 | "In that first week, ten arrived on main, from four fellows, and all of them came on Friday" | ✓ code | +10 slides.html between the 1 Dec and end-of-week snapshots, 4 fellows, all Fri 4 Dec EST |
| B20 | "forty pull requests merged, and a hundred and forty-two dated work folders landed. But a hundred and two of them carry dates from before the week" | ✓ code | merged_prs 40; new_work_folders 142; work_by_date before week 102 |
| B30 | "My own week, by my own account: reviews for Raman Effect and AI plus one, and research on AI-in-finance papers. No meeting with my project manager, so nothing presented. No video finished, and no deck saved." | ✓ his own account | `../../2026-12-05-weekly-report-backfill/README.md` (items marked "stated by me"; "No video was finished during the week itself"; "no deck was saved during the week"; "there was no PM meeting this week") and Boopesh's own 8 Dec correction |
| B90 | "Data: fellows git history"; "Backfill: 29 Nov – 5 Dec 2026, made 7 Dec 2026" | ✓ | — |
