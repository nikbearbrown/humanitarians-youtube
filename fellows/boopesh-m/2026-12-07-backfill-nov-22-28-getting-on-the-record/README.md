# Getting on the Record — Boopesh M.

**Backfill.**

- **Week covered:** 22–28 Nov 2026
- **Built:** 7 Dec 2026, New York time (commit 9a285261 at 8 Dec 01:41 UTC = 7 Dec 20:41 EST); merged to main on 9 Dec, 19:25 EST (10 Dec 00:25 UTC), in [#545](https://github.com/nikbearbrown/humanitarians-youtube/pull/545); corrected and re-rendered on 13 Dec 2026: no PM meeting that week

Progress update for the week of **22–28 Nov 2026** (America/New_York), in two native 4K formats: a 16:9 film
and its own 9:16 Short. Narration is an AI voice (Kokoro `am_onyx`) reading my script.
No video was submitted for this week at the time (I had an interview that week, *stated by me*); this pair was
made on 7 Dec 2026 and covers that week only from evidence.

**Status:** rendered and verified. The 16:9 runs 2:07.9 and the Short 0:44.3. Both passed `./art final` (GATE T, then the final frame check). Delivery files are normalised to −14.1 LUFS (16:9) and −14.2 LUFS (Short). 13 Dec: corrected at Boopesh's request: no PM meeting that week; B40 re-voiced and re-rendered, both formats re-exported (the Short's picture and sound are unchanged).

## This week's contribution
- **My week, from the record.**
  - **Mon 23 Nov:** the cloud build machine had been wiped; the toolkit was reinstalled, then the 15–21 Nov pair
    ([How an AI Sells a Big Order](../2026-11-22-ai-sells-a-big-order/README.md),
    [What a Finished Folder Looks Like](../2026-11-22-what-a-finished-folder-looks-like/README.md)) was built and
    checked (both BUILD-LOGs: "built 2026-11-23").
  - **Tue 24 Nov:** my fellows folder reached main through
    [PR #446](https://github.com/nikbearbrown/humanitarians-youtube/pull/446): opened 05:40 UTC, merged 18:29 UTC;
    6 commits, 360 files, ten weekly folders (Oct 24 – Nov 22 folder dates) and the hours index.
  - **24–25 Nov:** the [renewal request](../renewal-requests/2026-11-24-renewal-request.md) (committed 24 Nov;
    the 25th is from my weekly report) with the [hours table](../weekly-hours/README.md) (20 h a week, my own figures).
  - **My own account, no file in a repository:** video and code reviews for Raman Effect and AI+1
    ([weekly report](../2026-11-28-weekly-report-backfill/README.md)). There was no meeting with my project
    manager that week, and nothing was presented (13 Dec: corrected at Boopesh's request: no PM meeting that week).
- **The fellows repository that week** (`code/week_stats.py`, main @ `48909251`, New York time):
  **28** merged PRs (2 squash merges) · **77** new dated work folders from **21** fellows · **68** with a frictional log ·
  **52** of the 77 carry a date from before the week (8 of them mine; without mine, 44 of 67; the week before, 30 of 54).
  The same code reproduces last week's published 18 / 54 / 19 / 45 exactly.

## Human and AI work
- **My decisions and records:** the work itself on 23–25 Nov, my hours and the reviews (my own account); the 13 Dec correction (no PM meeting that week);
  approving the `am_onyx` narrator voice for these backfill videos (recorded by the coordinator).
- **AI tools and what they generated:** Claude Code wrote the stats script, beat-sheet generator, scenes, narration
  script and this paperwork, and ran every gate and render; Kokoro `am_onyx` generated the narration; Remotion
  rendered the Claude-composer bookends.
- **What remains unverified:** the 25 Nov part of the renewal dates, the reviews and the absence of a PM meeting rest on my
  own account; the Video Review Logs were not opened in this build; the narration was not listened to by a person.
  See FACTCHECK.md.

## Watch and review
| File | Link | Duration | SHA-256 |
|---|---|---|---|
| 16:9 master `landscape/getting-on-the-record-master.mp4` (+ `.verified.json`) | not uploaded (the delivery file is on Drive) | 127.83 s | `dbe6b6043e3cf8dca4bdb7cf548830d1e919f72ec6e4d325959f6d171f71981c` |
| 16:9 delivery `landscape/GettingOnTheRecord_BoopeshM.mp4` (−14.1 LUFS, TP −0.9) | [Google Drive](https://drive.google.com/drive/folders/1mKIvPvL4xBsKymINx9llMyn3K7wppFUd?usp=drive_link) | 127.90 s | `ec7c52b523fc8796f186f95b24e0f889ddc2598bf3bea685c3c9e0c21883e18c` |
| 9:16 master `vertical/getting-on-the-record-short-master.mp4` (+ `.verified.json`) | not uploaded (the delivery file is on Drive) | 44.25 s | `2a7076584371d6b7ffeaa89f654bc369e1a420f68251e1224e4346b47a94f420` |
| 9:16 delivery `vertical/GettingOnTheRecord_BoopeshM.mp4` (−14.2 LUFS, TP −1.0) | [Google Drive](https://drive.google.com/drive/folders/1mKIvPvL4xBsKymINx9llMyn3K7wppFUd?usp=drive_link) | 44.30 s | `dae852df347fec7f17fd7951eb4ea4394f4d2a606f55e3f433acedaa9a2d40a5` |

## Reproduce
- **Brutalist version:** `brutalist.art` @ `a99b5323`, not upgraded.
- **Source commit:** `humanitarians-youtube` main @ `48909251` (read-only).
- **Files:** `make_sheet.py` → `beat_sheet.json`, `short/beat_sheet.json`; `scenes.py`, `short/scenes.py`;
  `code/week_stats.py` → `code/results.json`, `code/run.log`; `code/pr446.json`.
- **Commands:**
  ```bash
  export PATH=/opt/brut/bin:$PATH
  python3 code/week_stats.py                    # results.json + run.log (deterministic, run twice)
  python3 make_sheet.py                         # both beat sheets; keeps approvals + measured audio
  cd /home/user/nikbearbrown/brutalist.art
  python3 runtime/scripts/generate_audio_kokoro.py <reel>        # and <reel>/short
  python3 runtime/scripts/remotion_scenes.py <reel> --only B00   # B10, B80; <reel>/short --only B00
  ./art run <reel> ; ./art run <reel>/short
  ./art final <reel> --height 2160 --out /home/user/weekly-submission/landscape
  ./art final <reel>/short --height 3840 --out /home/user/weekly-submission/vertical
  ```
