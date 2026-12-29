# FRICTIONAL — A Quiet Week, On the Record

**Backfill.**

- **Week covered:** 20–26 Dec 2026 (week 11)
- **Built:** 28 Dec 2026, New York time

## 2026-12-28 — Week of 20–26 Dec: "A Quiet Week, On the Record" (week 11 progress update, backfill)

**Record provenance:** Drafted on 2026-12-28 (evening of Mon 28 Dec, New York time) by Claude (Claude Code) from
the build session, for Boopesh to read, correct and add his own notes. Nothing here is his first-person
reflection unless he adds it below.

- **What was being worked on:** the week 11 progress video, in 16:9 4K and a native 9:16 4K Short, built two days
  after the week it covers (no video was made during 20–26 Dec, Christmas week, by Boopesh's account). Code:
  [`code/week_stats.py`](code/week_stats.py) → [`code/results.json`](code/results.json),
  [`code/run.log`](code/run.log); beat sheets: [16:9](beat_sheet.json), [9:16](short/beat_sheet.json).
- **What was tried, and what was expected:** count the week the same way as the week 10 progress video: GitHub's
  record of every update to main gives the start and end snapshots, and Boopesh's folder is compared at each.
- **Where it resisted, and what was done next:**
  - *main's first-parent line skipped again.* A local "Merge branch 'main'" commit on 25 Dec (`7b88ef30`) rewired
    main's first-parent line, which jumps from 25 Dec back to 17 Dec. The activity record was used, as in week 10.
  - *A shallow clone.* The local clone does not reach back to every commit in the saved activity record (it starts
    in late August, and some December side commits are missing). Every commit this count needs (the start snapshot
    and the 43 updates in the week) is present; the script checks them and nothing older.
  - *The week 11 report merged during the build.* PR #699 merged at 17:34 EST, minutes before the evidence was
    read; its merge commit is not in the local clone. It was checked with `gh api` instead (compare with main:
    identical; the report files' blob ids equal those of its head commit, which is local), without a fetch.
  - *An empty week to film.* The honest picture is a flat line: nothing of Boopesh's on main all week. The film
    shows it as it is, next to the rest of the repository, and labels the week's work as his own account.
  - *Text too small mid-clip.* GATE T samples each beat in the middle of its clip. The "What's next" list (B80) was
    set in the serif at a size that measured 39 px, then 37 px, against a 41 px floor; it now uses the sans face
    with a larger card. The Short's review labels (B20) measured 69 px against 72 px; they were shortened to
    "rows 51–53" and enlarged. Both passed after a re-render.
  - *A loud peak.* Loudness normalisation with a −1 dBTP target left a −0.9 dBTP peak; the deliveries use −1.5,
    and both measure −14.2 LUFS and −1.5 dBTP.
  - *Names.* The makers of the videos he reviewed and his project manager are not named anywhere in this folder.
- **What is understood now, and what is still open:** in a holiday week, work that is not recorded during the week
  has to be labelled backfill afterwards; from now on the report goes up before the Monday standup (from 4 Jan).
  Still open: no person has listened to the narration; the review log (a Google Sheet) was not read by this build.
