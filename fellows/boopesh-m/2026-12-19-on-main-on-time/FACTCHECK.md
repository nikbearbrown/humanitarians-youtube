# FACTCHECK — On Main, On Time (16:9 + Short)

- **Week covered:** 13–19 Dec 2026
- **Built:** 18–19 Dec 2026; corrected render 28 Dec 2026

Status: checked 2026-12-19 (UTC; evening of Fri 18 Dec, New York) by Claude (Claude Code) for Boopesh M.
Re-checked 28 Dec 2026 (New York time) for the corrected render: only row 18 changed (B60 and Short B30 had
said "I presented my work this week", which was false); the row 19 quote was updated to the report's current wording.

Every repository number and time in the narration and on screen comes from `code/results.json`, written by
`code/week_stats.py` (log: `code/run.log`; run twice, byte-identical, `code/determinism.txt`). `make_sheet.py`
spells the spoken numbers from results.json and asserts each claim before writing either beat sheet; the scenes
read results.json at render time.

**Sources.**
- `/home/user/humanitarians-youtube`, `origin/main` = `ef1e7c91` (Merge pull request #650, Fri 18 Dec 2026
  21:22:36 EST), fetched with the one permitted command `git fetch --depth=400 origin main` (afterwards not
  shallow). Read-only: no commit, checkout, reset or stash by this build.
- GitHub's own records, read with `gh api` (read-only) on 19 Dec 02:2x UTC and saved: `code/main_activity.json`
  (every update to main, with the commit main pointed to afterwards), `code/github_prs.json` (pull requests merged
  into main in the window), `code/pr605.json`, `code/pr650.json`.
- Boopesh's own account: his chat answers relayed by the coordinator on 18 Dec 2026, and his weekly report
  `../2026-12-19-weekly-report/README.md` (on main via #650). `make_sheet.py` asserts the phrases it relies on.

**Window.** Sun 13 Dec 2026 00:00 to Fri 18 Dec 2026 21:23, America/New_York. The week is not over; every repo
count is "so far". Why GitHub's activity record and not main's first-parent line: a local "Merge branch 'main'"
commit on 16 Dec (`824cd3c0`/`974f0f94`) rewired the first-parent line so it skips 7–16 Dec; the activity record
says exactly where main pointed at any moment (start snapshot `3950913f`, main after Sat 12 Dec 22:46 EST).

**No fellow other than Boopesh is named** in any narration (asserted in make_sheet.py against every fellow
folder on main, which includes `tanmay-k`), so his new PM is not named in the film. Folder paths below are
evidence only.

## Claims

| # | Beat | Claim (as spoken / shown) | Verdict | Source / derivation | Fix |
|---|---|---|---|---|---|
| 1 | B00, B20, B30, Short B00/B10 | PR #605 merged into main on Thu 17 Dec 2026, 3:47 pm New York time | PASS | `pr605.json`: merged_at 2026-12-17T20:47:10Z = 15:47:10 EST; merge commit `c3b18f2f` is an ancestor of main @ `ef1e7c91` (`git merge-base --is-ancestor`) | — |
| 2 | B20, Short B10 | It sat in an open pull request for almost five days (shown: open · 4.8 days) | PASS | `pr605.json`: created 2026-12-13T01:51:47Z, merged 2026-12-17T20:47:10Z → 4.79 days (results.json `me.605.days_open`) | — |
| 3 | B20, Short B10 | The weekly check reads main | PASS | `fellows/boopesh-m/2026-12-12-weekly-report/FRICTIONAL.md` on main: "it was not on main, where the weekly check reads. Nik Bear Brown flagged it on 17 Dec." (asserted by week_stats.py); his email asked for the reports "on main" | — |
| 4 | B20 | "Professor Brown's weekly check" | PASS | the same FRICTIONAL entry; `2026-12-19-weekly-report/README.md` ("Professor Brown's feedback that his weekly check reads main"). Nik Bear Brown is the programme lead, not a fellow | — |
| 5 | B30 | That merge carried 13 commits and 119 files | PASS | `pr605.json`: commits 13, changed_files 119 | — |
| 6 | B30 | It carried the 6–12 Dec report, the week 9 slides, the two week 9 videos and the corrections to earlier weeks | PASS | PR #605 body (gh api pulls/605); run.log: new on main in the window `2026-12-12-weekly-report` (with `slides.html`), `2026-12-13-five-papers-one-lesson`, `2026-12-13-the-1-n-surprise`; corrections listed in the PR body | — |
| 7 | B00, B30, Short B10 | The 6–12 Dec report is marked backfill, as Professor Brown asked | PASS | title line on main: "# Weekly report — 6–12 Dec 2026 (backfill)" (results.json `me.report_6_12_title`); his email: "Mark older entries you add now as backfilled"; last PR commit `3b0b353c` "mark the 6–12 Dec report as backfilled, as Nik asked" | — |
| 8 | B00, B40, Short B00/B20 | This week's report reached main on Fri 18 Dec 2026 at 9:22 pm (#650), inside the week | PASS | `pr650.json`: merged_at 2026-12-19T02:22:36Z = 21:22:36 EST Fri 18 Dec; merge commit `ef1e7c91` = main at the ref; week ends Sat 19 Dec 23:59:59 | — |
| 9 | B40 | "a day before the week ends" | PASS | 21:22 Fri to 23:59 Sat = about 26.6 hours | — |
| 10 | B40, B10 | Lesson: a report counts only once it is on main; from this week, posted and merged inside the week | EXEMPT | Boopesh's stated practice (coordinator brief, 18 Dec); this week's report is evidence that it was done once (#650) | — |
| 11 | B50, Short B20 | 47 pull requests merged into main so far this week (as of Fri 18 Dec, 9:23 pm New York) | PASS | `github_prs.json` (GitHub record, base main, merged_at in window); each merge commit verified on main; the activity record shows 41 `pr_merge` updates (a push can carry several PRs, e.g. #492–#496 at one time) | — |
| 12 | B50 | 2 of them as squash merges | PASS | merge_commit_sha with one parent: #496, #630 (run.log). A rebase merge would also show one parent; counted as squash | — |
| 13 | B50 | 183 new dated work folders, from 42 fellows | PASS | `fellows/<fellow>/<folder>/` at `ef1e7c91` and not at `3950913f`, with a date in the name (run.log). Includes 17 `asheesh-n/week-…` folders deleted and re-added on 17 Dec | — |
| 14 | B50 | 4 of them are mine | PASS | results.json `my_new_work_folders`: 2026-12-12-weekly-report, 2026-12-13-five-papers-one-lesson, 2026-12-13-the-1-n-surprise, 2026-12-19-weekly-report | — |
| 15 | B50 | 96 new folders named for a week or a report, from 20 fellows (a name check) | PASS | name rule in week_stats.py (a word starting "week" or "report", no "hours"); every match listed in run.log | — |
| 16 | B50 | 20 new slides.html files, from 15 fellows | PASS | files named slides.html under fellows/ at the end snapshot and not at the start (run.log lists all 20) | — |
| 17 | B60, Short B30 | Kept reviewing videos and code for Raman Effect and AI+1 | EXEMPT | my own account (labelled on screen); weekly report: "Video and code review for Raman Effect and AI+1 … (stated by me)" | — |
| 18 | B60, Short B30 | My week ten slides are ready, but I have not presented them yet (card: "Slides ready / not presented yet") | EXEMPT | my own account (labelled); weekly report "Presentation: not yet … The slides below are ready, and I will present them later (stated by me)"; its `slides.html` + `slides.pdf` reached main in `d5f77f3f` (Fri 18 Dec, 10:31 pm New York); still not presented as of 28 Dec (correction relayed by the coordinator) | Corrected 28 Dec: the first render said "I presented my work this week" (false) |
| 19 | B60, Short B30 | Did not meet my new project manager this week | EXEMPT | my own account (labelled); weekly report "I did not meet my new Project Manager, Tanmay, this week" (stated by me). Not named in the film (fellow-name rule) | — |
| 20 | B60 | This week's STEM video, "Can AI Forecast Volatility?", is being built alongside this one | PASS | the coordinator's brief (built in parallel on 18–19 Dec); named in the weekly report. No result of it is shown | — |
| 21 | B00, B90 | Narration is an AI voice (Kokoro am_onyx) | PASS | beat sheets `voice_kokoro`; approval recorded by the coordinator in both sheets (reviewed_at 2026-12-19T02:27:26Z) from Boopesh's chat answer "Yes, approve am_onyx" on 18 Dec | — |

## Observations (not claims of the film)
- The 6–12 Dec report says "Written: 13 Dec 2026, the day after the week ended". Its first commit in #605
  (`47d14e17`) is 2026-12-13T01:51:43Z, which is **Sat 12 Dec, 20:51 EST** in New York, still inside 6–12 Dec.
  The "13 Dec" is the UTC date. This film avoids the open date; Boopesh may want to correct the report line.
- The 13–19 Dec report on main says its links and slides are "added … when the two videos are finished"; those
  later edits need their own merge into main before the week ends.

- Note (18 Dec, later): the 6–12 Dec report header has since been corrected to "Written: Sat 12 Dec 2026, 20:51 New York time".
