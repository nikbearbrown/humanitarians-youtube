# The Week Slides Became Required

**Backfill for the week of 29 Nov – 5 Dec 2026, made on 7 Dec 2026.**

**Boopesh M. · Humanitarians AI Fellow · Brutalist team** · progress update
Narration: AI voice (Kokoro `am_onyx`) · 16:9 3840×2160 + native 9:16 2160×3840 Short

No video was submitted for 29 Nov – 5 Dec at the time (Boopesh had an interview that week, by his own
account in [his weekly report](../2026-12-05-weekly-report-backfill/README.md)). This folder was made
on 7 Dec 2026 to cover that week; nothing in it was made during 29 Nov – 5 Dec.

**Status: rendered and verified.** The 16:9 runs 2:06.5 and the Short 0:43.2. Both passed `./art final`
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
  Raman Effect and AI+1; reading back through his AI-in-finance papers and planning the next one; the
  team meeting (attended and presented). No video was finished that week and no slide deck was saved.
  None of these items has a file in a repository.
- **Next.** As his report says, from 7 Dec each week's deck is saved as `slides.html`.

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
| 16:9 master `landscape/slides-became-required-master.mp4` (+ `.verified.json`) | (Drive link: TBD) | 126.50 s | `281a826f138962214699183962554c371cffbd025457d21e5505e1b4ac885023` |
| 16:9 delivery `landscape/SlidesBecameRequired_BoopeshM.mp4` (−14.1 LUFS, TP −1.0) | (Drive link: TBD) | 126.60 s | `6bb8e522cc3517fd76835acac25e5ebbdf901d9efbbc71a832955489eb796cad` |
| 9:16 master `vertical/slides-became-required-short-master.mp4` (+ `.verified.json`) | (Drive link: TBD) | 43.21 s | `f95f8bd72eb19125bcf00db106043c9453342f430940de1c5100807d5d590b88` |
| 9:16 delivery `vertical/SlidesBecameRequired_BoopeshM.mp4` (−14.1 LUFS, TP −1.0) | (Drive link: TBD) | 43.30 s | `aabcf452447bd7d1a3182337a648fab8874eb73dd09de88236a31afeedb26625` |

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
