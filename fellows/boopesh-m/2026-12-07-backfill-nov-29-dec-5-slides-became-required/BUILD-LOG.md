# BUILD-LOG — The Week Slides Became Required

**Backfill for the week of 29 Nov – 5 Dec 2026, made on 7 Dec 2026.**

Built on 7 Dec 2026 (New York time; the build session ran from about 18:45 EST, which is already 8 Dec
in UTC, so some machine timestamps below read 2026-12-08 UTC). Nothing here was made during 29 Nov – 5 Dec.
Toolkit: /home/user/nikbearbrown/brutalist.art @ a99b5323 (not modified, not updated). Env: /opt/brut/bin
(Python 3.13.18, Manim 0.20.1). The 4 CPUs were shared with another builder.

## Done before audio
1. **Rulebook** read in full first. Its step 6 (add a README index row) was **not** done: the request says
   the index rows will be added by the requester.
2. **Repository (read-only).** `/home/user/humanitarians-youtube` was shallow. The only command run against
   it beyond reads was the permitted `git -C /home/user/humanitarians-youtube fetch --depth=400 origin main`.
   It was found re-shallowed (38-line `.git/shallow`, 91 first-parent commits) a few minutes later by
   another process, so the same fetch was run once more; after it the repository was complete (no
   `.git/shallow`, 1,389 first-parent commits back to 27 Aug 2026). No commit, checkout, reset or stash.
   The pinned ref is `48909251` (origin/main, PR #543, Mon 7 Dec 14:52 EST); the script refuses to run if
   history does not reach before the week.
3. **Evidence.** `code/week_stats.py` writes `code/results.json` + `code/run.log`. Run twice, byte-identical:
   results.json `f64808d0bcbf0a658c512e4744f8a1a03da43b6b8c8dfa212781e5eb5f753b76`, run.log
   `fccfc7035c4d964591326ec1af86c75e975c91debd150b996de056dcffa7ce80` (`code/determinism.txt`).
   Headline: 40 merged PRs (33 merge commits, 6 squash merges, 1 custom-title merge, #469 — the 22 Nov rule
   would have missed it); 154 new folders, 142 dated work folders from 29 fellows (40 dated in the week,
   102 earlier); 38 weekly-report-named folders from 12 fellows; slides.html: 6 before the week, 0 on
   29–30 Nov, 10 from 1 Dec to 5 Dec (4 fellows, all Fri 4 Dec), 10 more by Mon 7 Dec 14:52 EST.
4. **Boopesh's week** only from `../2026-12-05-weekly-report-backfill/README.md`; make_sheet.py asserts the
   phrases it relies on are in that file, and that no fellow folder's first name appears in any narration.
   One wording was tightened before audio: "researched and planned the next AI-in-finance papers" became
   "read back through my AI-in-finance papers, and planned the next one" (the report says "planned the
   next paper").
5. **Beat sheets** from `make_sheet.py` (approvals preserved, never written). 16:9: 10 beats, 414 words.
   Short: 5 beats, 128 words.
6. **Scenes.** `scenes.py` (8 Manim scenes) and `short/scenes.py` (4 portrait scenes), pre-checked on
   isolated copies: Gates A, W, B (strict; portrait for the Short) and fillcheck.sh, at estimated and again
   at measured durations. Draft stills looked at by eye. Fixes: B40 tag coordinates (Gate A), B30/B50
   right-column overflow, outro title over 10 units (would wrap at low resolution), B30 and B50 label
   collisions seen only in the stills, B20 third tile cued too late, B50/B60 and Short B20/B30 underfill
   (ghost outlines from the start), one portrait title too wide.
   A FACTCHECK figure was wrong in the first draft (Nov 1–28 written as 63; the scene's own count is 59)
   and was corrected before rendering.
7. **Paperwork** written before rendering (GATE F): FACTCHECK, SHOTLIST, PROMPTS (16:9 + short/), PROOF,
   FRICTIONAL.

## Voice approval
`metadata.approvals.voice` was **not** written by this builder. The coordinator reported that Boopesh
approved am_onyx for the four backfill videos himself in chat ("Yes, approve am_onyx") and recorded it in
both sheets (reviewed_at 2026-12-08T00:05:03Z = 7 Dec 19:05 EST). `./art approvals` exited 0 on both
sheets before audio. `make_sheet.py` preserves the block.

## Render (7 Dec 2026, evening New York time; shared CPUs)
1. **Audio** (am_onyx, speed 1.0; lexicon "Raman" → ɹˈɑːmən): 16:9 **126.26 s** (B00 14.02, B10 14.18,
   B20 9.84, B30 13.49, B40 9.14, B50 16.61, B60 17.35, B70 12.19, B80 12.60, B90 6.84), inside 2:00–2:40.
   Short **43.11 s** (B00 7.78, B10 10.25, B20 9.34, B30 10.15, B90 5.59). Fillcheck re-run at measured
   durations: clean.
2. **Remotion**, one beat per call: B00, B80 (16:9) and short B00. All read cleanly; the B00 ask wraps as
   "… after the Dec / 1 rule" (cosmetic, left as is).
3. **`./art run`** 16:9 and Short: Gates L, A, W, B passed; all Manim beats slotted at 4K. Review-cut
   Gate V BLOCKERs (20/20, 10/10) are all `edge-bleed` from the burned-in review labels (known false positive).
4. **GATE T**: 16:9 PASS. Short failed once on B20 (§8.3b local contrast 1.77:1 on the teal label
   "40 dated in the week"); the label became INK (teal stays on the bar) and B20 was re-rendered: PASS.
5. **`./art final`** 16:9 then Short; both exited 0. Looking at the first vertical delivery showed the B20
   ghost box's top edge running through "40 dated in the week" (no gate catches a line under a label's
   baseline); the box was moved down, B20 re-rendered, and the vertical final re-run (exit 0). The first
   vertical master/delivery were replaced. Masters renamed `<slug>-master.mp4` with `.verified.json`.
6. **Delivery** (video stream copied, two-pass loudnorm I −14 / TP −1 / LRA 11, linear requested; ffmpeg chose
   dynamic mode; AAC 320k; faststart):
   | | master in | delivery out (ebur128) | duration |
   |---|---|---|---|
   | 16:9 | −24.60 LUFS, TP −5.91 | **−14.1 LUFS**, TP −1.0 | 126.50 s master / 126.60 s delivery |
   | Short | −24.33 LUFS, TP −6.55 | **−14.1 LUFS**, TP −1.0 | 43.21 s master / 43.30 s delivery |
7. **Looked at** 8 evenly spaced frames of each delivery and the last frame of every beat (both formats).
8. `description.txt` copied to `/home/user/weekly-submission/SlidesBecameRequired-description.txt`. README
   index row not added (left to the requester).

## Hashes
| File | SHA-256 |
|---|---|
| code/results.json | f64808d0bcbf0a658c512e4744f8a1a03da43b6b8c8dfa212781e5eb5f753b76 |
| code/run.log | fccfc7035c4d964591326ec1af86c75e975c91debd150b996de056dcffa7ce80 |
| landscape/slides-became-required-master.mp4 | 40b147b947814529ce6da5583cdd3fd3d40c507edb43d40e2b85f420072e15de |
| landscape/SlidesBecameRequired_BoopeshM.mp4 | b9e48ee07ba9a75dea32a96ac2a13e683df774ea88efcf77d64030484dece1c4 |
| vertical/slides-became-required-short-master.mp4 | 1e84c1e22d93a2af9ede2749d9dbeaad3d00cdcb76f38c3e1e54e117fc4fa64f |
| vertical/SlidesBecameRequired_BoopeshM.mp4 | 0b15384dd5617e466965f9acbfcedb84228a2531745a20979675c2067749c82e |

## 8 Dec: corrected at Boopesh's request: no PM meeting that week
Boopesh corrected the record himself on 8 Dec 2026 (relayed by the coordinator): there was no meeting with his
Project Manager in 29 Nov – 5 Dec, so nothing was presented. Changed:
- **B60 (16:9)** narration and scene: the "attended and presented at the team meeting" line and card became
  "There was no meeting with my project manager that week, so nothing was presented" and an outlined card
  "No meeting with my PM this week · nothing presented"; title "Two things done, three not".
- **B30 (Short)**: same correction ("No meeting with my project manager, so nothing presented"; card "No PM meeting").
- **B70 (16:9)**: the weekly report had been revised and no longer contains the quoted line "From 7 Dec each
  week's deck is saved as slides.html"; B70 now quotes its current commitment ("… to log each week in the week
  itself; from the week of 6 Dec I do."). make_sheet.py's report-phrase assertions were updated to the
  current report text.
- Gates A, W, B and fillcheck re-run on the three changed scenes: clean. `./art approvals` exit 0 on both sheets
  (approval record untouched). Only B60, B70 and Short B30 were re-voiced (`generate_audio_kokoro.py --only`):
  B60 18.38 s, B70 11.57 s, Short B30 12.36 s. Narration now 126.67 s (16:9) and 45.32 s (Short).
- Those three beats re-rendered at 4K with `./art run` (Gate V review-cut BLOCKERs: `edge-bleed` from burned-in
  labels only); GATE T PASS (16:9 and Short); `./art final` 16:9 then Short, both exit 0; deliveries re-made.
  | | master in | delivery out (ebur128) | duration |
  |---|---|---|---|
  | 16:9 | -24.59 LUFS, TP -5.91 | **-14.1 LUFS**, TP -1.0 | 126.92 s master / 127.00 s delivery |
  | Short | -24.35 LUFS, TP -6.55 | **-14.1 LUFS**, TP -1.0 | 45.42 s master / 45.50 s delivery |
- The Hashes table above now lists the corrected files. Previous (superseded) SHA-256s: 16:9 master
  281a826f138962214699183962554c371cffbd025457d21e5505e1b4ac885023, 16:9 delivery 6bb8e522cc3517fd76835acac25e5ebbdf901d9efbbc71a832955489eb796cad, Short master f95f8bd72eb19125bcf00db106043c9453342f430940de1c5100807d5d590b88, Short delivery aabcf452447bd7d1a3182337a648fab8874eb73dd09de88236a31afeedb26625.
- Still open: the weekly report's "Work this week" list still has "Team meeting. Attended and presented …",
  which contradicts its own Slides section; not edited by this build.

- 8 Dec (later): the weekly report `2026-12-05-weekly-report-backfill/README.md` was corrected on the same day to say there was no PM meeting, so it no longer contradicts this film.
