# FACTCHECK — Getting on the Record (16:9 + Short)

**Backfill for the week of 22–28 Nov 2026, made on 7 Dec 2026.**

Boopesh M. · checked 2026-12-07 (New York time). No video was submitted for this week at the time; this progress
update was made on 7 Dec 2026 and is labelled as a backfill. Nothing in this folder was made during 22–28 Nov.

**13 Dec: corrected at Boopesh's request: no PM meeting that week.** The first version said (from his weekly report)
that he presented his work at the team meeting. Boopesh corrected this himself on 13 Dec: there was no meeting with
his Project Manager in 22–28 Nov and nothing was presented. B40 was re-voiced and re-rendered; row 9 below is the
corrected claim, and row 9a records the withdrawn one.

Every number in the narration and on screen comes from `code/results.json`, written by `code/week_stats.py`
(log: `code/run.log`), and `make_sheet.py` asserts the story's claims against it before writing either beat sheet.
Sources used, and nothing else:
- the git history of `humanitarians-youtube`, `origin/main` = `48909251` (Merge pull request #543,
  2026-12-07 11:52 −08:00), read-only: one `git fetch --depth=400 origin main`, no checkout, commit, reset or
  stash. The repository was not shallow when the script ran (`shallow_clone: false`);
- pull request #446, saved as `code/pr446.json` from `gh api repos/nikbearbrown/humanitarians-youtube/pulls/446`
  on 2026-12-07;
- `fellows/boopesh-m`: `renewal-requests/`, `weekly-hours/README.md`, `2026-11-28-weekly-report-backfill/README.md`,
  and the BUILD-LOG.md / FRICTIONAL.md of the two `2026-11-22-*` folders as committed in PR #446.

Window: Sun 22 Nov 2026 00:00:00 to Sat 28 Nov 23:59:59, America/New_York (zoneinfo; EST, −05:00).
Determinism: the script was run twice; `results.json` and `run.log` were byte-identical (`code/determinism.txt`).

## Claims

| # | Beat | Claim (as spoken / shown) | Verdict | Evidence |
|---|---|---|---|---|
| 1 | B00 | "this is an AI voice reading my script" | ✓ | Kokoro `am_onyx`; Boopesh's approval in `metadata.approvals.voice`, recorded by the coordinator on 2026-12-08 00:05 UTC (7 Dec 19:05 New York) |
| 2 | B20 | On Monday 23 Nov "the cloud build machine had been wiped, so the toolkit was reinstalled first" | ✓ | `2026-11-22-ai-sells-a-big-order/FRICTIONAL.md` ("The cloud build machine had been wiped since the previous week, so the Brutalist toolkit was reinstalled…") and `2026-11-22-what-a-finished-folder-looks-like/BUILD-LOG.md` §1 "Setup after the wipe", both committed in PR #446 on 24 Nov |
| 3 | B20 | "both videos for the week before were built and checked: How an AI Sells a Big Order, and What a Finished Folder Looks Like. Each is a 4K film with its own Short." | ✓ | first lines of both BUILD-LOG.md files at the PR #446 merge commit: "built 2026-11-23" (`my_week.build_log_first_lines`); both READMEs list a 3840×2160 film and a 2160×3840 Short that passed `./art final`. Supporting only: the delivery files in `/home/user/weekly-submission/` have modification times of 23 Nov 19:38–20:05 UTC |
| 4 | B30 | On Tuesday 24 Nov "my fellows folder went into the main repository" | ✓ | `fellows/boopesh-m` is absent from main at the week's start snapshot (`on_main_at_week_start: false`) and present after merge commit `798f0961` (Tue 24 Nov 13:29 New York) |
| 5 | B30 | "Pull request four forty-six opened at five-forty in the morning, UTC, and was merged at six twenty-nine that evening" | ✓ | `pr446.json`: created_at 2026-11-24T05:40:27Z, merged_at 2026-11-24T18:29:04Z, author BoopeshMohanraj. On screen: "opened 05:40", "merged 18:29" on a UTC day bar |
| 6 | B30 | "It carried ten weekly folders, two a week from late October, plus my hours table" | ✓ | 10 dated folders under `fellows/boopesh-m` at `798f0961`, names dated 2026-10-24, 11-01, 11-08, 11-15, 11-22 (two each); `weekly-hours/README.md` arrived in the same PR. On screen: 6 commits, 360 files (`pr446.json`). The STEM / progress row split follows `weekly-hours/README.md` |
| 7 | B40 | "Between the twenty-fourth and the twenty-fifth, I wrote my renewal report" | ✓ / ⚠️ | ✓ 24 Nov: the renewal request (`renewal-requests/2026-11-24-renewal-request.md`) was committed on 24 Nov between 05:40 and 06:29 UTC (all six PR commits, `f421600d` to `2322a9d1`, touch `renewal-requests/`) and is in PR #446. ⚠️ 25 Nov: no commit on 25 Nov touches the folder; the "24–25 Nov" span comes from Boopesh's own weekly report (`2026-11-28-weekly-report-backfill/README.md`, written 7 Dec) |
| 8 | B40 | "with an hours table: twenty hours for each week, my own figures" | ✓ (his figures) | `weekly-hours/README.md`: 20 h for each week from Oct 13–17 to Nov 15–21, "entered by Boopesh on 2026-11-24"; the hours are his own report, not measured |
| 9 | B40 | "My video and code reviews for Raman Effect and AI plus one rest on my own account, with no file in the repository" | ⚠️ own account | `2026-11-28-weekly-report-backfill/README.md` marks the reviews "(stated by me)". The Video Review Logs sheet it links was not opened in this build |
| 9b | B40 | "there was no meeting with my project manager that week, so nothing was presented"; on screen "No meeting with my PM this week · nothing presented" | ⚠️ own account (13 Dec correction) | Boopesh's own correction, relayed by the coordinator on 13 Dec. No file records a meeting either way |
| 9a | — | *Withdrawn 13 Dec:* "presenting my work at the team meeting" | ✗ withdrawn | Boopesh: no PM meeting that week, nothing presented. Removed from narration, screen and paperwork; the weekly report and hours page are the coordinator's to correct |
| 10 | B50 | 28 pull requests merged into main, 2 as squash merges | ✓ | first-parent "Merge pull request #N" merges (26) plus squash commits "(#N)" (2: #444, #445) with committer time in the window; list in `run.log` and `this_week.pr_numbers`. No other merge commits on main that week (`excluded_merges: []`) |
| 11 | B50 | 77 new dated work folders, from 21 fellows | ✓ | folders `fellows/<fellow>/<folder>/` present at the end snapshot `25809255` and absent at the start snapshot `5d7df2bb`, with a date in the name. 84 new folders in all; the 7 undated ones (renewal and hours folders, two undated video folders) are listed in `run.log` and not counted. 10 of the 77 are Boopesh's own (`without_my_folders`: 67 folders, 20 fellows, 58 logs) |
| 12 | B50 | 68 of the 77 carry a frictional log | ✓ | any file whose name contains "frictional" (same rule as the 2026-11-22 progress video) |
| 13 | B60 | 52 of the 77 carry a date from before the week | ✓ | the first date in each folder name (YYYY-MM-DD, MM-DD-YYYY or MMDDYYYY) is before 22 Nov for 52 folders, inside the week for 25, after for 0 (`name_date_vs_week`) |
| 14 | B60 | "So a lot of work reaches main after the date it was named for" | ✓ (wording) | follows from #13. It says nothing about why; a name date can be a week label rather than the day the work was made |
| 15 | B60 | "Eight of those fifty-two are mine" | ✓ | `my_week.new_work_folders_this_week_by_name_date.before` = 8 (the 10-24, 11-01, 11-08 and 11-15 pairs); the two 2026-11-22 folders are dated inside the window |
| 16 | B60 (screen) | without my folders: 44 of 67; the week before, same code: 30 of 54 | ✓ | `without_my_folders.name_date_vs_week.before`; `week_before_recount.name_date_vs_week.before` |
| 17 | B70 | "this video itself is a backfill, made in December"; on screen "made on 7 Dec 2026" | ✓ | this folder was created on 7 Dec 2026 (New York time) |
| 18 | — | The script agrees with last week's published numbers | ✓ | recount of 15–21 Nov at `48909251`: 18 PRs, 54 folders, 19 fellows, 45 frictional logs, identical to the numbers published in "What a Finished Folder Looks Like" (`recount_minus_published` all zero) |

No fellow other than Boopesh is named in the narration. Other fellows' folders are counted, never named on screen;
their names appear only in `code/results.json` / `run.log` as raw data.

## Unverified / limits
- Row 7's "25 Nov", row 9 and row 9b rest on Boopesh's own account.
- A folder name's date is a label chosen by its author, not a timestamp.
- Snapshots are taken on main's first-parent line by committer time; work merged after Sat 28 Nov 23:59:59
  New York time counts in a later week even if it was finished earlier.
