# BUILD-LOG — Getting on the Record

**Backfill for the week of 22–28 Nov 2026, made on 7 Dec 2026.**

Built on 7 Dec 2026, New York time (session clock UTC: about 23:50 UTC 7 Dec to 01:20 UTC 8 Dec, i.e. 18:50–20:20
on 7 Dec in New York). Nothing in this folder was made during 22–28 Nov.
Toolkit: brutalist.art @ a99b5323 (not modified, not updated). Data repo: humanitarians-youtube main @ 48909251,
read-only (one `git fetch --depth=400 origin main`; no checkout, commit, reset or stash; not shallow at run time).

## Done, in order
1. **Evidence.** `code/pr446.json` saved from `gh api …/pulls/446`. `code/week_stats.py` (same definitions as the
   2026-11-22 progress video, plus the name-date count) → `code/results.json` + `code/run.log`. Run twice,
   byte-identical (`code/determinism.txt`): results.json `efac96dafb1ebb747dda7e1f298f94745e84518ad309d04a62d9b7020fec228a`,
   run.log `721445532bd28db799d72ee12186724857718832575e01b1db55f57ebf395590`. Recount of 15–21 Nov reproduces the
   published 18 / 54 / 19 / 45 exactly. 22–28 Nov: 28 merged PRs (2 squash), 77 new dated work folders, 21 fellows,
   68 frictional logs, 52 dated before the week (8 of them Boopesh's).
2. **Beat sheets** from `make_sheet.py`, every number asserted; approvals preserved, never written. 16:9: 10 beats,
   412 words. Short: 5 beats, 129 words. No fellow other than Boopesh named in the narration.
3. **Voice approval** recorded by the coordinator from Boopesh's chat approval (2026-12-08T00:05:03Z, subject
   9fbee75c…c85e); `./art approvals` exited 0 for both sheets before audio.
4. **Audio** (speed 1.0, pronounce Raman → ɹˈɑːmən): 16:9 127.32 s (B00 9.86 · B10 8.50 · B20 14.28 · B30 15.94 ·
   B40 17.62 · B50 14.30 · B60 11.28 · B70 12.72 · B80 14.95 · B90 7.87); Short 44.14 s.
5. **Pre-checks** (fill pre-check, last frames, Gates A/W/B standalone) until clean. Fixes: B30 "UTC" label on the
   06:00 tick, facts line colliding with a hint, chip grid past the safe edge; B40 hours line overflowing its card;
   B50 sub-label overflow and a third card landing after the 85 % sample; B60 overrunning its narration (caught by
   the Clock guard: 12.10 s > 11.28 s; cue moved) and a footnote that would bleed once fully faded in; Short B20 line
   fitted after positioning and a label off the right edge; Short B30 fourth row landing late; long method / data
   lines shortened so nothing is scaled below ~24 pt.
6. **Remotion**: B00, B10, B80, Short B00. B10's last frame: "Work counts when it is on the record." fully landed.
7. **`./art run`**: all gates passed, slots filled; Gate V review-cut `edge-bleed` only (known false positive). The
   first 16:9 run hit this session's 10-minute command limit after all seven scenes were rendered and slotted; a
   second `./art run` recompiled only. 4K last frames looked at: no wrapped lines.
8. **GATE T**: 16:9 PASS (smallest 47 px vs 41 px). Short: B90 failed once (a low-contrast blob: the SUBSCRIBE pill
   caught mid-fade at a sample point) → the pill now fades in right after the logo and only pulses at "Subscribe"
   (a static pill failed Gate A's "shapes never change"). Then PASS. The Short's pill is TEAL, as in the STEM Short.
9. **`./art final`** 16:9 then Short; both `ready`. Masters renamed `<slug>-master.mp4` + `.verified.json`.
10. **Delivery** (video stream copied, MD5 identical; two-pass loudnorm, AAC 320k, faststart):
    16:9 **−14.2 LUFS**, TP −0.9 dBTP, 127.50 s; Short **−14.2 LUFS**, TP −1.0 dBTP, 44.30 s.
11. **Looked at** 8 frames + every beat's last frame of both deliveries. Description copied to
    `/home/user/weekly-submission/GettingOnTheRecord-description.txt`. README index not edited.

## Hashes
| File | SHA-256 |
|---|---|
| code/results.json | efac96dafb1ebb747dda7e1f298f94745e84518ad309d04a62d9b7020fec228a |
| code/run.log | 721445532bd28db799d72ee12186724857718832575e01b1db55f57ebf395590 |
| landscape/getting-on-the-record-master.mp4 (127.83 s, 13 Dec) | dbe6b6043e3cf8dca4bdb7cf548830d1e919f72ec6e4d325959f6d171f71981c |
| landscape/GettingOnTheRecord_BoopeshM.mp4 (127.90 s, 13 Dec) | ec7c52b523fc8796f186f95b24e0f889ddc2598bf3bea685c3c9e0c21883e18c |
| vertical/getting-on-the-record-short-master.mp4 (44.25 s) | 2a7076584371d6b7ffeaa89f654bc369e1a420f68251e1224e4346b47a94f420 |
| vertical/GettingOnTheRecord_BoopeshM.mp4 (44.30 s) | dae852df347fec7f17fd7951eb4ea4394f4d2a606f55e3f433acedaa9a2d40a5 |

Not done: no person listened to the narration; the Video Review Logs were not opened.

## 13 Dec 2026 — correction (13 Dec: corrected at Boopesh's request: no PM meeting that week)
Boopesh said there was no meeting with his Project Manager in 22–28 Nov and nothing was presented; the first version
said he presented his work at the team meeting. Changes:
1. `make_sheet.py`: B40 narration now ends "My video and code reviews for Raman Effect and AI plus one rest on my own
   account, with no file in the repository. And there was no meeting with my project manager that week, so nothing was
   presented."; the metadata source line no longer lists a team meeting (both sheets). Approvals untouched;
   `./art approvals` exits 0 for both sheets.
2. `scenes.py` B40: the "presented my work / at the team meeting" lines and their cue are replaced by "No meeting with
   my PM" / "this week · nothing presented" (cue "no meeting with my"). The Short never mentioned a meeting.
3. Re-voiced B40 only (`generate_audio_kokoro.py --only B40`): 17.62 s → 17.98 s; 16:9 narration 127.68 s.
   Pre-checked in scratch (Gate B strict, last frame); removed `manim/B40.mp4` and `./art run` re-rendered B40 only
   (17.96 s at 4K); Gates A/W/B clean, Gate V review-cut `edge-bleed` only. 4K last frame looked at: no wrap.
4. `./art final` 16:9: GATE T PASS (B40 smallest run 60 px), ready, 127.83 s → delivery −14.1 LUFS, TP −0.9 dBTP,
   127.90 s, video stream MD5 identical to the master. Then the Short: `./art run` + `./art final`, GATE T PASS; the
   re-exported master is byte-identical to the 7 Dec one (`2a707658…`), delivery re-made: −14.2 LUFS, TP −1.0,
   44.30 s, same SHA-256 (`dae852df…`).
5. FACTCHECK row 9 corrected, 9b added (no PM meeting, Boopesh's own account), 9a records the withdrawn claim;
   SHOTLIST, README, both descriptions and FRICTIONAL updated; description chapters recomputed and copied to
   `/home/user/weekly-submission/GettingOnTheRecord-description.txt`. The weekly report and hours page were not edited.
