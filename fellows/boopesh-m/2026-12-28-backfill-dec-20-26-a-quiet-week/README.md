# A Quiet Week, On the Record

**Backfill.**

- **Week covered:** 20–26 Dec 2026 (week 11)
- **Built:** 28 Dec 2026, New York time

No video was made during 20–26 Dec (Christmas week, by Boopesh's account); this folder was made on 28 Dec to
cover that week.

**Boopesh M. · Humanitarians AI Fellow · Brutalist team** · progress update
Narration: AI voice (Kokoro `am_onyx`), reading my script · 16:9 3840×2160 + native 9:16 2160×3840 Short

**Status:** rendered and verified, 28 Dec 2026 (all gates passed; GATE T PASS on both; Gate V review-cut BLOCKERs are
the known `edge-bleed` false positive). Not uploaded to Drive yet. Narration voice `am_onyx` approved by Boopesh on
28 Dec (recorded by the coordinator). Build details: BUILD-LOG.md.

## This week's record (20–26 Dec 2026, America/New_York)
- **Nothing of mine reached main during the week.** Main changed **43** times (25 pull-request merges, 18 pushes;
  GitHub's activity record); the tree of `fellows/boopesh-m` was the same at the start and after every one of
  them (44 snapshots, **0** changes). No pull request of mine merged in the week, and no folder of mine was added.
- **When each report reached main.** The [13–19 Dec report](../2026-12-19-weekly-report/README.md) reached main
  inside its own week, in [PR #650](https://github.com/nikbearbrown/humanitarians-youtube/pull/650), **Fri 18 Dec
  2026, 9:22 pm New York time**. The [20–26 Dec report](../2026-12-26-weekly-report-backfill/README.md) reached
  main in [PR #699](https://github.com/nikbearbrown/humanitarians-youtube/pull/699) on **Mon 28 Dec 2026, 5:34 pm
  New York time** (22:34 UTC), two days after the week ended, and is labelled backfill.
- **My own account (no file in a repository):** Christmas week. Video reviews in the team's review log, rows
  51–53, **8 videos**: *STEM Week 1* (4 videos, verdict Needs Modifications), *From Rules to RAG* (2), *Why AI
  Can't Count Letters* (2). **20 hours**, video review and video work. No meeting with my new project manager and
  no presentation, so my week 10 slides are still not presented. No video was made during the week; both week 11
  videos were built on 28 Dec, after the build machine was reset and the video toolkit reinstalled (recorded in
  the report's [frictional log](../2026-12-26-weekly-report-backfill/FRICTIONAL.md)).
- **The fellows repository that week** (`code/week_stats.py`; the same counting as the week 10 video): **25** pull
  requests merged into main (all merge commits) · **90** new dated work folders from **30** fellows · **19** new
  folders named for a week or a report, from **14** fellows (a name check) · **15** new `slides.html` files from
  **12** fellows. None of them mine.
- **The lesson:** in a holiday week, work that is not recorded during the week has to be labelled backfill
  afterwards. From now on, the report goes up before the Monday standup.
- **What's next** (my own account of my project manager's email of 28 Dec): a weekly team standup on Mondays at
  11 AM Eastern from 4 Jan (the 28 Dec one was postponed for the holiday); my dated weekly report live in my
  fellows folder before each call, under 200 words (what I shipped, what didn't work, what I'm doing next,
  blockers); a short intro call with my project manager this week; this week's (27 Dec – 2 Jan) two videos,
  report and slides.

No fellow other than me is named in the narration or on screen.

## Human and AI work
- **My decisions and records:** the reviews, hours, PM-meeting and presentation status (my own account); merging
  #699; approving the `am_onyx` narrator voice for this week's videos on 28 Dec (recorded by the coordinator).
- **AI tools and what they generated:** Claude Code wrote the stats script, beat-sheet generator, scenes,
  narration script and this paperwork, and ran every gate and render; Kokoro `am_onyx` generated the narration;
  Remotion rendered the Claude-composer bookends and the hesitant-writer line.
- **What remains unverified:** my own-account items (the review log was not read by this build); the narration was
  not listened to by a person. See FACTCHECK.md.

## Watch and review
| File | Link | Duration | Loudness | SHA-256 |
|---|---|---|---|---|
| 16:9 master `landscape/a-quiet-week-master.mp4` (+ `.verified.json`) | not uploaded | 145.21 s | −24.5 LUFS, peak −3.8 | `1fa199a209a379dc52cd78820de58f683a604c5cf58a8d14d86eee08105f28fd` |
| 16:9 delivery `landscape/AQuietWeek_BoopeshM.mp4` (3840×2160) | to be added when uploaded | 145.30 s (2:25) | −14.2 LUFS, true peak −1.5 | `52719b92b47c75effaf5b7a9ba6c9460500f09a02f6ed53aabbc5d71a6b82fdb` |
| 9:16 master `vertical/a-quiet-week-short-master.mp4` (+ `.verified.json`) | not uploaded | 47.00 s | −24.3 LUFS, peak −6.5 | `aad9c80757c46b527f992ece82f5a11bfeb88e965f16d669ba1578730d90dcc0` |
| 9:16 delivery `vertical/AQuietWeek_BoopeshM.mp4` (2160×3840) | to be added when uploaded | 47.10 s | −14.2 LUFS, true peak −1.5 | `081ccbbce823693902e2ecc3072c2a17e3879ff67fe855892474f9cd881ba138` |

Paths are under `/home/user/weekly-submission/`. Description: `description.txt` (copy at
`/home/user/weekly-submission/AQuietWeek-description.txt`).

## Reproduce
- **Brutalist version:** `brutalist.art` @ `a99b5323`, not upgraded.
- **Source commit:** `humanitarians-youtube` origin/main @ `016ac45b` (read-only), plus GitHub records saved in
  `code/`.
- **Files:** `make_sheet.py` → `beat_sheet.json`, `short/beat_sheet.json`; `scenes.py`, `short/scenes.py`;
  `code/week_stats.py` → `code/results.json`, `code/run.log`; `code/main_activity.json`, `code/github_prs.json`,
  `code/pr650.json`, `code/pr699.json`, `code/pr699_on_main.json`.
- **Commands:**
  ```bash
  export PATH=/opt/brut/bin:$PATH
  python3 code/week_stats.py                    # results.json + run.log (deterministic, run twice)
  python3 make_sheet.py                         # both beat sheets; keeps approvals + measured audio
  cd /home/user/nikbearbrown/brutalist.art
  python3 runtime/scripts/generate_audio_kokoro.py <reel>        # and <reel>/short
  python3 runtime/scripts/remotion_scenes.py <reel> --only B00   # B10; <reel>/short --only B00
  ./art run <reel> ; ./art run <reel>/short
  ./art final <reel> --height 2160 --out /home/user/weekly-submission/landscape
  ./art final <reel>/short --height 3840 --out /home/user/weekly-submission/vertical
  ```
