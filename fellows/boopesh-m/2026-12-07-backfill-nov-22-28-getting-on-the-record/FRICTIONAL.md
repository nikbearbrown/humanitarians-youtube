# FRICTIONAL — Getting on the Record

_Drafted by Claude (Claude Code) from the build session on 7 Dec 2026, for Boopesh to read, correct and add his
own notes. Nothing here is Boopesh's first-person reflection unless he adds it._

**Backfill for the week of 22–28 Nov 2026, made on 7 Dec 2026.** No video was submitted for that week at the
time (Boopesh had an interview that week, by his own account in `../2026-11-28-weekly-report-backfill/`).

## 2026-12-07 — building the backfill progress video (New York time)

- **What was being worked on:** the progress update for 22–28 Nov, built from evidence only: the git history of
  the fellows repository, pull request #446, and `fellows/boopesh-m`. Code: [`code/week_stats.py`](code/week_stats.py)
  → [`code/results.json`](code/results.json); PR record: [`code/pr446.json`](code/pr446.json).
- **What was tried, and what was expected:** reuse the definitions of the 2026-11-22 progress video (New York
  weeks, merge commits plus squash merges, new dated folders by snapshot diff) and add one count: the date in
  each new folder's name against the week. The expectation was that Boopesh's own ten folders would show up as
  late arrivals.
- **Where it resisted, and what was done next:**
  - The local clone only reached back to 4 Dec on main. One read-only `git fetch --depth=400 origin main`
    brought the history back to August; by the time the script ran the repository was no longer shallow (not
    changed by this build). The script records the shallow state and the ref it read (`48909251`).
  - The recount of 15–21 Nov had to match the published 18 / 54 / 19 / 45 before this week's numbers were
    trusted. It did, exactly.
  - Two of Boopesh's ten folders are named 2026-11-22, inside this window, so "late arrivals" for him is 8, not
    10. The narration says eight.
  - The renewal report's "24–25 Nov" has git evidence for 24 Nov only; 25 Nov is from Boopesh's own weekly report.
    The reviews and the team meeting have no file in a repository. The film labels them as his own account.
  - Layout: the same fill pre-check and text-width checks as the STEM backfill video (see BUILD-LOG.md).
  - The narrator-voice approval is Boopesh's own; it was recorded in both beat sheets by the coordinator on
    7 Dec (19:05 New York time), not by Claude.
- **What Claude contributed, and what was accepted, changed or rejected:** Claude wrote the stats script, the
  beat-sheet generator, the scenes, the narration script and this paperwork, and ran the gates and renders.
  Boopesh approved the narrator voice; the facts of his week come from his commits, his PR and his own reports.
  *Boopesh: add what you checked, changed or rejected.*
- **What is understood now, and what is still open:**
  - Understood: in 22–28 Nov, 52 of the 77 new work folders on main carried a date from before the week (44 of 67
    without Boopesh's); the week before, 30 of 54. Late arrival is common, not unusual.
  - Open: the Video Review Logs were not opened in this build; the narration has not been listened to by a person.

## 2026-12-07 (later, New York time) — render stage

- The first 16:9 `./art run` hit the session's 10-minute command limit after every scene had rendered; a second run
  only recompiled. The Short's outro failed GATE T once because the SUBSCRIBE pill was caught mid-fade; it now
  fades in with the logo. Details in BUILD-LOG.md.
