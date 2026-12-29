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

**Re-render (28 Dec 2026, New York time; about 00:40–01:15 UTC 29 Dec):** at Boopesh's request the video no
longer mentions 28 December anywhere — not the build date and not the date/time of the #699 merge — in narration
(16:9 and Short), on-screen text, Remotion props, outro credits or either description. The week 11 report is
said and shown only as reaching main "after the week ended". The true dates stay recorded in this README and in
BUILD-LOG.md.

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
| 16:9 master `landscape/a-quiet-week-master.mp4` (+ `.verified.json`) | not uploaded | 132.88 s | −24.4 LUFS, peak −3.8 | `32df59e0befb10472539a41ebe9022a4ef630daa9cd7bc5044e3a1681640bea6` |
| 16:9 delivery `landscape/AQuietWeek_BoopeshM.mp4` (3840×2160) | to be added when uploaded | 132.90 s (2:13) | −14.2 LUFS, true peak −1.4 | `3c529a849f864d22cffe636411a79f7322634ad64344a7b19e2de0b10f0c52be` |
| 9:16 master `vertical/a-quiet-week-short-master.mp4` (+ `.verified.json`) | not uploaded | 43.42 s | −24.1 LUFS, peak −6.6 | `7712620f8de3e5317f89ad0cb9019ce4349fe15668d116f8e9c2d19bdd46555a` |
| 9:16 delivery `vertical/AQuietWeek_BoopeshM.mp4` (2160×3840) | to be added when uploaded | 43.50 s | −14.2 LUFS, true peak −1.4 | `6a3782f6de920e29ed62a7f2a5c155bc1a297382beff1c142133137f75fc7df7` |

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
