# FACTCHECK — A Quiet Week, On the Record (16:9 + Short)

**Backfill.**

- **Week covered:** 20–26 Dec 2026 (week 11)
- **Built:** 28 Dec 2026, New York time

Status: checked 2026-12-28 (UTC; evening of Mon 28 Dec, New York) by Claude (Claude Code) for Boopesh M.

Every repository number and time in the narration and on screen comes from `code/results.json`, written by
`code/week_stats.py` (log: `code/run.log`; run twice, byte-identical, `code/determinism.txt`). `make_sheet.py`
spells the spoken numbers from results.json and asserts each claim before writing either beat sheet; the scenes
read results.json at render time. Boopesh's own account is also written into results.json (key `stated`) so that
every number the film uses lives in one file; items there are **(stated by me)**.

**Sources.**
- `/home/user/humanitarians-youtube`, local `origin/main` = `016ac45b` (Merge pull request #698, Mon 28 Dec 2026
  17:31 EST), read-only. No fetch, commit, checkout, reset or stash by this build. The clone is shallow; every
  commit the counts need (main after Sat 19 Dec 22:24 EST and after each update to main in the week) is present.
- GitHub's own records, read with `gh api` (read-only) on 28 Dec ~22:40 UTC and saved: `code/main_activity.json`
  (every update to main from 19 Dec UTC, with the commit main pointed to afterwards), `code/github_prs.json` (pull
  requests merged into main from 19 Dec UTC), `code/pr650.json`, `code/pr699.json`, and `code/pr699_on_main.json`
  (#699's merge commit `26322f05` compared to main: identical; its parents; the report files' blob ids at it).
- The week 11 report on main: `../2026-12-26-weekly-report-backfill/README.md` and `FRICTIONAL.md` (reached main
  via #699; the blobs at the merge commit equal those at its head commit `c320f4f5`, which is local).
- Boopesh's own account: his chat answers and his project manager's email of 28 Dec 2026, relayed by the
  coordinator on 28 Dec 2026 (stated by me).

**Window.** Sun 20 Dec 2026 00:00 to Sat 26 Dec 2026 23:59:59, America/New_York (the week was over at build
time). Machine clocks are UTC; every time here is converted to New York (EST, UTC−5). Why GitHub's activity record
and not main's first-parent line: a local "Merge branch 'main'" commit on 25 Dec (`7b88ef30`) rewired the
first-parent line so it jumps from 25 Dec back to 17 Dec; the activity record says exactly where main pointed at
any moment (start snapshot `af476cf5`, main after Sat 19 Dec 22:24 EST; end snapshot `dbf3e390`, main after Sat
26 Dec 12:04 EST).

**No fellow other than Boopesh is named** in any narration or on-screen string (asserted in make_sheet.py against
every fellow folder on main, and against scenes.py and short/scenes.py). His project manager is "my project
manager"; the fellows who made the videos he reviewed are not named anywhere in this folder. Folder paths in
results.json and run.log are evidence only.

## Claims

| # | Beat | Claim (as spoken / shown) | Verdict | Source / derivation | Fix |
|---|---|---|---|---|---|
| 1 | B00, B10 (shown), B90, Short B00/B90 | This is a backfill for 20–26 Dec (week 11) (re-render 28 Dec: the date is no longer said or shown, at Boopesh's request) | PASS | this build ran on 28 Dec 2026 (session clock ~22:30 UTC 28 Dec – 00:30 UTC 29 Dec = 17:30–19:30 EST 28 Dec); results.json `window_end` 2026-12-26T23:59:59-05:00; week 11 report "Written: Mon 28 Dec 2026 … so this is a backfill" | — |
| 2 | B00, B20, Short B00/B10 | During Sun 20 – Sat 26 Dec, New York time, main changed 43 times | PASS | `main_activity.json`: 43 rows in the window (25 `pr_merge`, 18 `push`); results.json `main_updates_in_window` | — |
| 3 | B00, B20, Short B10 | My folder was checked after every one of those changes and did not change once; nothing of mine reached main that week | PASS | tree id of `fellows/boopesh-m` identical at the start snapshot and after all 43 updates (44 snapshots; `my_folder_changes_in_window` 0); no merged PR by BoopeshMohanraj or on a branch named for him in the window (`my_prs_merged_in_window` []); no new folder of his (`my_new_folders_in_window` []). My last PR before the week: #652, Fri 18 Dec 23:14 EST; first after: #698, Mon 28 Dec 17:31 EST | — |
| 4 | B20 (shown), Short B10 (shown) | Pull requests merged into main per day: Sun 1, Mon 3, Tue 2, Wed 8, Thu 6, Fri 4, Sat 1 (25) | PASS | `github_prs.json`, merged_at converted to New York; every merge commit verified an ancestor of main @ 016ac45b; cross-check: 25 `pr_merge` rows | — |
| 5 | B30, Short B20 | Christmas week; I reviewed 8 videos, logged in rows 51–53 of the team's review log | EXEMPT | my own account (labelled on screen); week 11 report on main: "rows 51–53, 8 videos *(stated by me)*"; the review log is a Google Sheet, not read by this build | — |
| 6 | B30 | 4 videos of STEM Week 1, marked Needs Modifications; 2 of From Rules to RAG; 2 of Why AI Can't Count Letters | EXEMPT | my own account; report: "row 51: *STEM Week 1*, 4 videos (verdict: Needs Modifications)", rows 52, 53 (asserted by week_stats.py); 4+2+2 = 8 asserted. The makers of these videos are not named | — |
| 7 | B30, Short B20 | 20 hours, on video review and video work | EXEMPT | my own account; report "20 hours, video review and video work *(stated by me)*"; weekly-hours row Dec 20–26 | — |
| 8 | B40, Short B20 | I did not meet my new project manager, and I did not present; my week 10 slides are still not presented | EXEMPT | my own account (labelled); report "No meeting with [my PM], so my week 10 slides are still not presented *(stated by me)*" | — |
| 9 | B40 | No video was made during the week; B40 card: both week 11 videos were built after it (re-render 28 Dec: the date is no longer said or shown, at Boopesh's request) | PASS | report "No videos were made during the week (holiday); both were built after it, on 28 Dec"; this folder was created on 28 Dec (this build); no folder of mine reached main in the week (claim 3) | — |
| 10 | — (was B40) | The build machine was reset and the video tools were reinstalled (on 28 Dec) — removed from the video in the 28 Dec re-render at Boopesh's request; kept here as a record | PASS | report FRICTIONAL.md on main: "The build machine was also reset, so the video toolkit was reinstalled on 28 Dec" (asserted by week_stats.py) | — |
| 11 | B00, B50 | My week 10 report reached main on Fri 18 Dec, 9:22 pm, inside its own week (#650) | PASS | `pr650.json`: merged_at 2026-12-19T02:22:36Z = 21:22:36 EST Fri 18 Dec; merge commit `ef1e7c91` is an ancestor of main @ 016ac45b; week 13–19 Dec | — |
| 12 | B00, B50, Short B00/B10 | My week 11 report reached main after the week ended (#699) (re-render 28 Dec: the date is no longer said or shown, at Boopesh's request) | PASS | `pr699.json`: merged_at 2026-12-28T22:34:06Z = 17:34:06 EST; `pr699_on_main.json`: compare 26322f05…main = identical at read time; "two days" = Mon 28 is two calendar days after Sat 26 (1.73 days after the week's end at midnight) | — |
| 13 | B50, Short B10 | It is labelled backfill (shown: the report's title line "Weekly report — 20–26 Dec 2026 (backfill)") | PASS | title line at `c320f4f5`, whose blob equals the one at the merge commit (results.json `me.report_20_26_title`) | — |
| 14 | B60 | That week, 25 pull requests merged into main (all merge commits) | PASS | claim 4; `squash_merges` 0 (every merge_commit_sha has two parents) | — |
| 15 | B60 | 90 new dated work folders arrived, from 30 fellows | PASS | `fellows/<fellow>/<folder>/` at `dbf3e390` and not at `af476cf5`, with a date in the name (run.log lists all). 38 carry a date inside the week, 52 an earlier date | — |
| 16 | B60 | 19 new folders named for a week or a report, from 14 fellows (a name check) | PASS | name rule in week_stats.py (a word starting "week" or "report", no "hours"); every match listed in run.log | — |
| 17 | B60 | 15 new slides.html files, from 12 fellows | PASS | files named slides.html under fellows/ at the end snapshot and not at the start (run.log lists all 15) | — |
| 18 | B60 | None of them were mine | PASS | claim 3: 0 PRs, 0 new folders from fellows/boopesh-m | — |
| 19 | B70, Short B30 | Lesson: in a holiday week, work not recorded during the week has to be labelled backfill afterwards; from now on my report goes up before the Monday standup | EXEMPT | Boopesh's stated practice (coordinator brief, 28 Dec); the week 11 report and these videos are the example | — |
| 20 | B80, Short B30 | A weekly team standup on Mondays at 11 AM Eastern starts on 4 Jan (record: the 28 Dec one was postponed for the holiday; no longer shown after the re-render) | EXEMPT | my own account of my project manager's email of 28 Dec (labelled on screen); report "with the report live before the 4 Jan standup". 4 Jan 2027 is a Monday (asserted) | — |
| 21 | B80 | The dated weekly report must be live in my fellows folder before the call, under 200 words: what I shipped, what didn't work, what I'm doing next, blockers | EXEMPT | my own account of the PM's email (stated by me); the week 11 report on main uses those four headings | — |
| 22 | B80 | This week also: a short intro call with my PM, and this week's two videos, report and slides | EXEMPT | my own account; report "Reply to [my PM] with my availability for the 15-minute intro call" and "27 Dec – 2 Jan: two videos, report and slides" | — |
| 23 | B00, B90, Short B00/B90 | Narration is an AI voice (Kokoro am_onyx) | PASS | beat sheets `voice_kokoro`; Boopesh approved am_onyx on 28 Dec (recorded by the coordinator, not by this builder) | — |

## Observations (not claims of the film)
- The 43 updates to main include 18 direct pushes; none touched `fellows/boopesh-m` (claim 3 checks every one).
- One new folder in the week has no date in its name and is not counted as a work folder (run.log, "undated").
- PR #311, opened long before, merged on Tue 22 Dec and is counted (GitHub's merged_at decides the week).
- Every repository count covers the whole, finished week (built two days after it ended); none is "so far".
