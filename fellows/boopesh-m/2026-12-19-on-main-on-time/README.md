# On Main, On Time — Boopesh M.

**Week covered:** 13–19 Dec 2026
**Built:** 18–19 Dec 2026; corrected render 28 Dec 2026

Week 10 progress update, in two native 4K formats: a 16:9 film and its own 9:16 Short. Narration is an AI voice
(Kokoro `am_onyx`) reading my script. Built during the week it covers; the week was not over at build time, so
every repository count is **so far, as of Fri 18 Dec 2026, 9:23 pm New York time**.

> **Correction (28 Dec 2026, New York time):** this is a corrected render, made on 28 Dec 2026 to replace the first
> render (18–19 Dec). The first render wrongly said "I presented my work this week" (16:9 beat B60; the Short's B30
> said "I presented my work"), in the narration and on a card. I did not present in week 10 and have not presented
> yet. The narration now says "My week ten slides are ready, but I have not presented them yet." and the card reads
> "Slides ready / not presented yet".
> Nothing else in the story or the numbers changed.

**Status:** corrected render made and verified on 28 Dec 2026. The 16:9 runs 2:06.8 and the Short 0:44.8. Both passed `./art final` (GATE T, then the final frame check; `.verified.json` status `ready`). Delivery files are normalised to −14.2 LUFS (both), true peak −1.0 dBTP.

## This week's contribution
- **Week 9 report and work merged into main (Thu 17 Dec).** My 6–12 Dec report sat in an open pull request for
  almost five days (4.8), where the weekly check, which reads main, could not see it.
  [PR #605](https://github.com/nikbearbrown/humanitarians-youtube/pull/605) merged into main on **Thu 17 Dec 2026,
  3:47 pm New York time** (20:47 UTC): 13 commits, 119 files — the
  [6–12 Dec report](../2026-12-12-weekly-report/README.md) (title marked **backfill**), the week 9 slides,
  [The 1/N Surprise](../2026-12-13-the-1-n-surprise/README.md),
  [Five Papers, One Lesson](../2026-12-13-five-papers-one-lesson/README.md) and corrections to earlier weeks.
- **The lesson:** a report counts only once it is on main. From this week, the report is posted and merged inside
  the week: the [13–19 Dec report](../2026-12-19-weekly-report/README.md) reached main in
  [PR #650](https://github.com/nikbearbrown/humanitarians-youtube/pull/650) on **Fri 18 Dec 2026, 9:22 pm New York
  time**, a day before the week ends.
- **My own account (no file in a repository):** video and code reviews for Raman Effect and AI+1 continued; I did
  not meet my new Project Manager this week, and I have not presented yet; this week's slides are ready to present.
- **This week's STEM video,** *Can AI Forecast Volatility?*, was built alongside this one (no numbers here).
- **The fellows repository so far this week** (`code/week_stats.py`; GitHub's PR and main-activity records +
  main @ `ef1e7c91`): **47** pull requests merged into main (2 squash merges) · **183** new dated work folders from
  **42** fellows (4 of them mine) · **96** new folders named for a week or a report, from **20** fellows (a name
  check) · **20** new `slides.html` files from **15** fellows.

## Human and AI work
- **My decisions and records:** the reviews and the PM meeting status (no meeting; slides not presented yet) (my own account);
  merging #605 and #650; approving the `am_onyx` narrator voice for this week's videos on 18 Dec (recorded by the
  coordinator).
- **AI tools and what they generated:** Claude Code wrote the stats script, beat-sheet generator, scenes,
  narration script and this paperwork, and ran every gate and render; Kokoro `am_onyx` generated the narration;
  Remotion rendered the Claude-composer bookends and the hesitant-writer line.
- **What remains unverified:** my own-account items; the narration was not listened to by a person. See
  FACTCHECK.md (it also notes that the 6–12 Dec report's first commit is 12 Dec 20:51 New York time, while the
  report says "written 13 Dec").

## Watch and review
| File | Link | Duration | SHA-256 |
|---|---|---|---|
| 16:9 master `landscape/on-main-on-time-master.mp4` (+ `.verified.json`), corrected render | not uploaded | 126.75 s | `243859723af2f222a1d375329b9e1811306f552cba059acdbb7d64b7f896eba3` |
| 16:9 delivery `landscape/OnMainOnTime_BoopeshM.mp4` (−14.2 LUFS, TP −1.0), corrected render | [Google Drive folder](https://drive.google.com/drive/folders/1mVKazJtelZKoM8ldQZhM9TWd-KUIoVHf?usp=drive_link) (link given by Boopesh on 28 Dec; it holds the first render — the corrected file replaces it in the same folder once Boopesh uploads it) | 126.80 s | `970fba03b91d9096fbf9edc67aee626576837b194e97dfd3a6755d6fc44cd5ed` |
| 9:16 master `vertical/on-main-on-time-short-master.mp4` (+ `.verified.json`), corrected render | not uploaded | 44.75 s | `1d46c3775da08066eb4f6e546825ff6bb843c8c8f58df113032b80cace536c4b` |
| 9:16 delivery `vertical/OnMainOnTime_BoopeshM.mp4` (−14.2 LUFS, TP −1.0), corrected render | [Google Drive folder](https://drive.google.com/drive/folders/1mVKazJtelZKoM8ldQZhM9TWd-KUIoVHf?usp=drive_link) (link given by Boopesh on 28 Dec; it holds the first render — the corrected file replaces it in the same folder once Boopesh uploads it) | 44.80 s | `8294f9b61514cd38db96a54d9599e0e24a5d270f4f8e4cd7eb71d44db9216a03` |

## Reproduce
- **Brutalist version:** `brutalist.art` @ `a99b5323`, not upgraded.
- **Source commit:** `humanitarians-youtube` main @ `ef1e7c91` (read-only), plus GitHub records saved in `code/`.
- **Files:** `make_sheet.py` → `beat_sheet.json`, `short/beat_sheet.json`; `scenes.py`, `short/scenes.py`;
  `code/week_stats.py` → `code/results.json`, `code/run.log`; `code/main_activity.json`, `code/github_prs.json`,
  `code/pr605.json`, `code/pr650.json`.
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
