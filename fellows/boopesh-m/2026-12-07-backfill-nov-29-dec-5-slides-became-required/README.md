# The Week Slides Became Required

**Backfill.**

- **Week covered:** 29 Nov – 5 Dec 2026
- **Built:** 7 Dec 2026, New York time (commit 9a285261 at 8 Dec 01:41 UTC = 7 Dec 20:41 EST); merged to main on 9 Dec, 19:25 EST (10 Dec 00:25 UTC), in [#545](https://github.com/nikbearbrown/humanitarians-youtube/pull/545); corrected and re-rendered later the same evening (commit eb34ae81 at 8 Dec 03:28 UTC = 7 Dec 22:28 EST): no PM meeting that week

**Boopesh M. · Humanitarians AI Fellow · Brutalist team** · progress update
Narration: AI voice (Kokoro `am_onyx`) · 16:9 3840×2160 + native 9:16 2160×3840 Short

No video was submitted for 29 Nov – 5 Dec at the time (Boopesh had an interview that week, by his own
account in [his weekly report](../2026-12-05-weekly-report-backfill/README.md)). This folder was made
on 7 Dec 2026 to cover that week; nothing in it was made during 29 Nov – 5 Dec.

**Status: rendered and verified.** The 16:9 runs 2:06.9 and the Short 0:45.4. Both passed `./art final`
(GATE T, then the final frame check). Delivery files are normalized to −14.1 / −14.1 LUFS.

## This week's record (29 Nov – 5 Dec 2026, America/New_York)
- **Question.** In the first week of the rule that weekly decks go into the repository as `slides.html`
  (from 1 Dec), what reached main, and how many decks?
- **What was built.** `code/week_stats.py` reads the git history of `humanitarians-youtube` (main @
  `48909251`, read-only) and counts merged PRs (merge commits, squash merges and custom-title merges),
  new dated work folders (by diffing main at the start and end of the week), folders named for a week
  or a report, and `slides.html` files that reached main after 1 Dec 00:00 New York time.
- **Observed result.** 40 merged PRs (6 squash merges); 142 new dated work folders from 29 fellows, but
  only 40 dated inside the week (102 carry earlier dates); 38 new folders named for a week or a report
  (a rough name count); **10 `slides.html` files from 4 fellows, all arriving on Friday 4 Dec**, none on
  29–30 Nov; one more deck saved as `presentation-slides.html` (not counted); 10 more by Mon 7 Dec.
- **Boopesh's own week (his own account, from his weekly report):** reviews of videos and code for
  Raman Effect and AI+1; reading back through his AI-in-finance papers and planning the next one.
  **No meeting with his PM that week, so nothing was presented** (corrected at Boopesh's request on 8 Dec
  2026). No video was finished that week and no slide deck was saved during it. None of these items has a
  file in a repository.
- **Next.** As his report says, he logs each week in the week itself from the week of 6 Dec.

No fellow is named in the narration or on screen. Folder paths appear only in FACTCHECK.md and run.log.

## Human and AI work
- **What was set by people:** the topic, the stats to count and the backfill label came with the build
  request; Boopesh's week comes only from his own weekly report; Boopesh approved the `am_onyx` voice
  himself in chat on 7 Dec 2026 (recorded in `beat_sheet.json → metadata.approvals.voice` by the
  coordinator, not by Claude).
- **AI tools and what they generated:** Claude Code wrote the stats script, the beat-sheet generator,
  both scene files and this paperwork, and ran every gate; Kokoro `am_onyx` generated the narration;
  Remotion rendered the Claude-composer bookends.
- **Unverified or failed:** Boopesh's three items rest on his own account (the Video Review Logs were not
  opened); the weekly-report count is by folder name only; the narration was not re-listened to by a
  person in this build. See FACTCHECK.md.

## Watch and review
| File | Link | Duration | SHA-256 |
|---|---|---|---|
| 16:9 master `landscape/slides-became-required-master.mp4` (+ `.verified.json`) | not uploaded (the delivery file is on Drive) | 126.92 s | `40b147b947814529ce6da5583cdd3fd3d40c507edb43d40e2b85f420072e15de` |
| 16:9 delivery `landscape/SlidesBecameRequired_BoopeshM.mp4` (−14.1 LUFS, TP −1.0) | [Google Drive](https://drive.google.com/drive/folders/1mKIvPvL4xBsKymINx9llMyn3K7wppFUd?usp=drive_link) | 127.00 s | `b9e48ee07ba9a75dea32a96ac2a13e683df774ea88efcf77d64030484dece1c4` |
| 9:16 master `vertical/slides-became-required-short-master.mp4` (+ `.verified.json`) | not uploaded (the delivery file is on Drive) | 45.42 s | `1e84c1e22d93a2af9ede2749d9dbeaad3d00cdcb76f38c3e1e54e117fc4fa64f` |
| 9:16 delivery `vertical/SlidesBecameRequired_BoopeshM.mp4` (−14.1 LUFS, TP −1.0) | [Google Drive](https://drive.google.com/drive/folders/1mKIvPvL4xBsKymINx9llMyn3K7wppFUd?usp=drive_link) | 45.50 s | `0b15384dd5617e466965f9acbfcedb84228a2531745a20979675c2067749c82e` |

The files live in `/home/user/weekly-submission/`. Delivery files carry the master's video stream unchanged
(stream copy) and a two-pass `loudnorm` audio track (I −14, TP −1, LRA 11, linear requested), AAC 320k, faststart.

## How to rebuild
```bash
export PATH=/opt/brut/bin:$PATH
git -C /home/user/humanitarians-youtube fetch --depth=400 origin main   # if the checkout is shallow
python3 code/week_stats.py              # ~2 s; results.json + run.log (deterministic, read-only git)
python3 make_sheet.py                   # both beat sheets; keeps approvals + measured audio, never writes approvals
cd /home/user/nikbearbrown/brutalist.art
python3 runtime/scripts/generate_audio_kokoro.py <reel>; python3 <reel>/make_sheet.py
python3 runtime/scripts/remotion_scenes.py <reel> --only B00   # then B80 (Short: B00)
./art run <reel>; python3 runtime/scripts/type_check.py <reel>
./art final <reel> --height 2160 --out /home/user/weekly-submission/landscape
```
The same steps apply to `<reel>/short` (with `--height 3840`, output to `vertical/`).

Files: `beat_sheet.json`, `scenes.py`, `make_sheet.py`, `code/`, `assets/`, `short/`, FACTCHECK.md,
SHOTLIST.md, PROMPTS.md, PROOF.md, FRICTIONAL.md, BUILD-LOG.md, description.txt.
