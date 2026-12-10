# FACTCHECK — The Week Slides Became Required (16:9 + Short)

**Backfill for the week of 29 Nov – 5 Dec 2026, made on 7 Dec 2026.**

Boopesh M. · checked 2026-12-07

Every repository number in the narration and on screen comes from `code/results.json`, written by
`code/week_stats.py` (log: `code/run.log`). The script reads commit metadata and trees only, with
`git log`, `git ls-tree` and `git rev-parse`; it never changes the repository. `make_sheet.py`
spells the spoken numbers from results.json and asserts each claim before writing either beat sheet.

**Source.** `/home/user/humanitarians-youtube`, `origin/main` = `48909251` (Merge pull request #543,
Mon 7 Dec 2026 14:52 EST). History was deepened first with the one permitted command,
`git -C /home/user/humanitarians-youtube fetch --depth=400 origin main`; after it the first-parent
line reaches back to 27 Aug 2026 (1,389 commits; committer times strictly ordered). No commit,
checkout, reset or stash was made.

**Window.** Sun 29 Nov 2026 00:00:00 to Sat 5 Dec 2026 23:59:59, America/New_York (EST, −05:00,
Python `zoneinfo`). The slide rule counts from Tue 1 Dec 00:00:00 New York time. Snapshots of main:
start `25809255` (Sat 28 Nov 18:23 EST), just before the rule `b2f7d6a2` (Mon 30 Nov 19:29 EST),
end `a563cb14` (Sat 5 Dec 22:56 EST).

**Determinism.** Run twice; results.json and run.log byte-identical (`code/determinism.txt`).

**No fellow is named** in the narration (asserted in make_sheet.py against every fellow folder in the
week) or on screen. Folder paths appear below only as evidence.

## Claims

| Beat | Claim (as spoken / shown) | Verdict | Evidence |
|---|---|---|---|
| B00 | "this is an AI voice reading my script"; "I asked Claude to count that week in the git history" | ✓ | Kokoro `am_onyx`; Claude Code wrote and ran `code/week_stats.py` |
| B00 | composer: "40 merged PRs · 142 new work folders · 29 fellows", "102 of the 142 dated before the week", "10 slides.html files, from 4 fellows" | ✓ code | see the rows below |
| B10 | "On November twentieth, the fellows' guide gained a rule" | ✓ git | `9278e113`, Fri 20 Nov 2026 14:17 EST, "Fellows README: requirements at a glance — … weekly HTML decks (slides.html) from Dec 1" (oldest commit on main whose diff adds "Starting December 1, 2026" to fellows/README.md) |
| B10 | "Starting December first, each weekly presentation deck goes into the repository, in its own dated folder, as a file named slides dot H T M L" + the on-screen quote | ✓ quoted | fellows/README.md at `48909251`, lines 30–32: "**Starting December 1, 2026, upload each weekly presentation deck to your fellows folder**, in its own dated folder like every other piece of work. Name the file `slides.html`". The screen drops the bold and backticks |
| B10 | "This was the first week under that rule" | ✓ | the rule starts Tue 1 Dec, inside the Sun 29 Nov – Sat 5 Dec week |
| B20 | "forty pull requests merged into main, six of them as squash merges" | ✓ code | 40 first-parent commits in the window: 33 "Merge pull request #N" merges, 6 squash merges (one parent, subject ends "(#N)": #301 #352 #448 #452 #464 #481, all Fri 4 Dec 12:27 EST), and 1 PR merged with a custom title (#469, two parents, "Week 33: … (#469)"). List below |
| B20 | two merges not counted | ✓ code | "ameya-p/Adding docs for week 9" (`9cabdf62`) and "… week 11" (`10083460`): merges on main with no PR number |
| B20 | "a hundred and forty-two new dated work folders landed, from twenty-nine fellows" | ✓ code | 154 folders `fellows/<fellow>/<folder>/` present at `a563cb14` and absent at `25809255`; 142 carry a date in their name (YYYY-MM-DD, MM-DD-YYYY or MMDDYYYY); 12 undated ones are listed in run.log and not counted as work; 0 removed. 29 distinct fellows among the 142 (31 among all 154) |
| B20 | screen footnote "154 new folders in all" | ✓ code | `new_folders` |
| B30 | "Only forty are dated inside the week. A hundred and two carry earlier dates, some from September" | ✓ code | dates read from the folder names: 40 in 29 Nov – 5 Dec, 102 earlier, 0 later; by month: Sep 11, Oct 32, Nov 74 (1–28 Nov: 59; 29–30 Nov: 15), Dec 25 (all in the week). Chart bars Sep 11 · Oct 32 · Nov 1–28 59 · the week 40 (computed in the scene from `work_folders`, asserted to sum to 142) |
| B30 | "they reached main after the dates they carry" | ✓ by construction | each of the 102 was absent from main before 29 Nov and carries a date before 29 Nov |
| B30 | "This video is the same kind of thing: a backfill, made on December seventh" | ✓ | this folder; made 7 Dec 2026 for the week of 29 Nov – 5 Dec |
| B40 | "Thirty-eight new folders, from twelve fellows, have week or report in their name" | ✓ code | rule: a word of the folder name (split on non-letters/digits) starts with "week" or "report", and no word is "hours". 38 matches, 12 fellows; listed in run.log. Includes 7 undated folders |
| B40 | "That's a name check, not a reading, so treat it as a rough count of weekly reports" | ✓ honest limit | one match is clearly not a report (`mohan-t/2026-09-24-sign-in-and-weekly-history`, a video about a feature), several are progress videos ("weekly-recap", "progress-week-…"), and report folders named only by date (e.g. `sanjana-a/2026-…`, `chinombe-s/…` with REPORT.md) are missed |
| B50 | "Before December first that week, none arrived" | ✓ code | slides.html files on main: 6 at the start snapshot (all six in one fellow's 14 Aug 2026 folders), 6 at the 1 Dec snapshot → 0 added on 29–30 Nov |
| B50 | "From December first to the end of the week, ten slides dot H T M L files reached main, from four fellows, and all ten came on Friday" | ✓ code | 16 at the end snapshot → +10, from 4 fellows; the first-parent commit that brought each in: `5dccb179` PR #486 (00:17), `111047a0` direct upload (01:55, six files), `e470ee99` PR #490 (12:38), `ca7b2bd1` PR #501 (18:36), all Fri 4 Dec EST (asserted). Four sit in folders named "…-weekly-presentation"; six in folders dated inside the week, four in folders dated 20 or 27 Nov |
| B50 | "One more deck was saved under another name, so a strict check misses it" | ✓ code + read | `anjana-n/2026-12-04-weekly-work-progress/presentation-slides.html`, merged in PR #508 (Sat 5 Dec 00:20 EST); its `<title>` is "ECIS Week 23 Progress" and it has 10 `class="slide…"` blocks (read once with `git show`, for this check only) |
| B50 | "By Monday afternoon, ten more had arrived" / screen "+10 more by Mon 7 Dec (after the week)" | ✓ code | slides.html at the ref `48909251` (Mon 7 Dec 14:52 EST) but not at the end-of-week snapshot: 10, from 6 fellows (context only) |
| B50 | screen "(29 fellows added work)" | ✓ code | fellows_with_work |
| B60 | "I reviewed videos and code for the Raman Effect and AI plus one projects" | ✓ his own account | `../2026-12-05-weekly-report-backfill/README.md`: "Video and code review for Raman Effect and AI+1. Logged in the Video Review Logs (stated by me)". The Video Review Logs spreadsheet was not opened in this build |
| B60 | "I read back through my AI-in-finance papers, and planned the next one" | ✓ his own account | same README: "Read back through the five papers behind my STEM videos and planned the next paper and the literature review (stated by me)" |
| B60 | "There was no meeting with my project manager that week, so nothing was presented" | ✓ his own account (correction) | Boopesh's own correction on 8 Dec 2026, relayed by the coordinator: no meeting with his Project Manager in 29 Nov – 5 Dec, nothing presented. The weekly report's Slides section agrees ("These slides were **not presented**: there was no PM meeting this week"); its "Work this week" list still has an older "Team meeting. Attended and presented …" item, which this film no longer uses ⚠️ (the report is not edited by this build) |
| B60 | "All of that is my own account" | ✓ | the README marks the review and research items "(stated by me)"; "Items marked (stated by me) have no file in a repository". The no-meeting item is Boopesh's own correction |
| B60 | "I finished no video that week, and saved no slide deck" | ✓ | same README: "No video was finished during the week itself" and "no deck was saved during the week" (a backfill deck was prepared on 7 Dec, after the week). git: no new `fellows/boopesh-m` folder on main in the window (`boopesh_m_new_in_week` = 0) |
| B70 | "In that first week, ten decks did, and mine didn't" | ✓ | B50 + B60 |
| B70 | "As my report says, from the week of December sixth, I log each week in the week itself" + on-screen quote "… to log each week in the week itself; from the week of 6 Dec I do." | ✓ quoted | same README (Backfill line): "This also misses the commitment in my renewal request to log each week in the week itself; from the week of 6 Dec I do." (asserted in make_sheet.py). Changed on 8 Dec: the earlier quote "From 7 Dec each week's deck is saved as slides.html" is no longer in the report |
| B90 | "Data: humanitarians-youtube git history (code/week_stats.py)"; "Backfill for 29 Nov – 5 Dec 2026, made 7 Dec 2026" | ✓ | — |

Merged PRs, 29 Nov – 5 Dec (from `run.log`): #301 #352 #416 #448 #452 #453 #463 #464 #466 #467 #469
#470 #471 #472 #474 #475 #477 #478 #479 #480 #481 #484 #486 #487 #488 #490 #497 #498 #500 #501 #502
#504 #505 #506 #507 #508 #509 #510 #511 #514 — 40. Direct (non-PR) commits on main in the window: 53.

## Limits

- Counts describe what reached **main**, by committer time on main's first-parent line. Work pushed to
  branches or forks and not merged by Sat 5 Dec 23:59 EST is not counted, and a PR merged later
  (for example over the weekend) counts in the week it merged.
- A file-name check shows a file exists, not what is in it (except the one deck read for B50).
- The weekly-report count is a name rule and is said to be rough (B40).
- Folder dates come from folder names, which fellows choose; one undated-looking name
  (`pooja-b/2026_12_2`) uses underscores and is not counted as dated.
- Boopesh's own items (B60) rest on his own report and his 8 Dec correction; no repository file shows them.
