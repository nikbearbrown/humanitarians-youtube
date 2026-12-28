# BUILD-LOG — The 1/N Surprise

**Week covered:** 6–12 Dec 2026
**Built:** started 7 Dec 2026 (code, script, narration), finished 12 Dec 2026 (renders; Saturday evening, New York time, which is 13 Dec in UTC), within the week; merged to main on 17 Dec

Toolkit: /home/user/nikbearbrown/brutalist.art @ a99b5323 (not modified, not updated; `git status` clean; the
Remotion "BEHIND" notice was ignored). Env: /opt/brut/bin (Python 3.13.18, numpy 2.5.5, Manim 0.20.1). The 4 CPUs
were shared with another builder; 4K renders were run one at a time.

## 7 Dec 2026 — first session (code, script, narration), paused before rendering
1. **Paper.** DeMiguel, Garlappi & Uppal, RFS 22(5) 2009: author and publisher hosts blocked; the published PDF
   was read from a public GitHub replication repository (FACTCHECK.md has the hashes and the sections read).
2. **Evidence.** `code/one_over_n.py` (numpy only, seed 20261207, single-threaded BLAS) → `code/results.json` +
   `code/run.log`, run twice, byte-identical. A one-factor prototype was dropped before the main run; four windows
   (1,320–1,680 months) were added after the first run, and the B50 line became "more than a hundred years".
3. **Beat sheets** from `make_sheet.py`: every spoken number asserted against results.json; approvals and audio
   measurements preserved on re-run, never written. 16:9: 10 beats, 423 words. Short: 6 beats, 142 words.
4. **Scenes.** `scenes.py` (7 Manim scenes) and `short/scenes.py` (5 portrait scenes): Gates A, W, B (strict) and
   the fill pre-check on isolated copies, clean (at estimated durations).
5. **Voice approval.** Boopesh approved `am_onyx` in chat ("Yes, approve am_onyx"); recorded in both sheets
   (reviewed_at 2026-12-07T23:35:54Z, subject 9fbee75c…c85e). Not written by a builder.
6. **Audio** (am_onyx, speed 1.0, pronounce Garlappi → ɡɑːɹlˈæpi): 16:9 140.95 s, Short 50.63 s.
7. Only FACTCHECK.md was written before the session was paused.

## 13 Dec 2026 — second session (renders)
1. **Rulebook** (BRUTALIST-BRIEF.md) read in full first. Its README-index step was not done (the requester adds it).
2. **Folder renamed** with plain `mv` from `2026-12-07-the-1-n-surprise` to `2026-12-13-the-1-n-surprise` (untracked;
   no git). Fixed the absolute paths in `scenes.py` and `short/scenes.py`; deleted `__pycache__`. No stale `clips/`,
   `_qc/` or `build-state.json` existed. Sheet metadata: `date` 2026-12-13, plus `week_covered` and `built`.
3. **Dates.** First set to week covered 13–19 Dec, then changed to **6–12 Dec 2026** at Boopesh's instruction
   (relayed by the coordinator) during the render. The narration and screens contain no date or week claim that
   depends on this (the only dates are "in 2009" and "next week's video"); no audio was changed for it.
4. **Code re-run.** results.json and run.log deleted, the script run twice: byte-identical and identical to the
   7 Dec outputs (results.json `b178223d9ec1cf49d3054739f0adcbddedcd0354415800791d68a12dfbb0b980`, run.log
   `6a8ded4a82202e5d5b6e682affb46cf19d87502a10a401a1c1395bade35d2aec`); a third run after the docstring's week line
   changed gave the same hashes (`code/determinism.txt`). Every on-screen number is read from results.json at
   render time; the literals checked by hand (1,000 histories, 14 models × 7 datasets, 60 or 120 months, about
   3,000 months, 250 years) match the params and the paper.
5. **B50 audio mismatch found and fixed.** `make_sheet.py` already said "more than a hundred years", but the 7 Dec
   B50 audio had been generated from a sheet that still held "a hundred and fifty years" (the old sheet text was
   recovered from the 7 Dec gate-B scratch copy; re-running make_sheet.py dropped B50's measured duration because
   its narration differed). The crossing is at 110 years, so the old audio was false. Only B50 was re-voiced
   (`generate_audio_kokoro.py --only B50`, same voice and speed): 14.52 s → **14.59 s**. FACTCHECK's 7 Dec note
   ("before any audio was used") was corrected. 16:9 narration now **141.02 s**.
6. **`./art approvals`** exited 0 on both sheets (before and after every make_sheet.py run). The approval block
   was not edited.
7. **Paperwork** written before rendering (GATE F): SHOTLIST, PROMPTS (16:9 + short/), short/FACTCHECK, PROOF,
   FRICTIONAL; FACTCHECK status line added. `factcheck_check.py`: clean on both.
8. **Fill pre-check** (`fillcheck.sh`, 1920×1080 / 1080×1920) at measured durations: Clean on all 12 scenes.
9. **Remotion**, one beat per call: B00, B10, B80 and Short B00, all exit 0. B10's last frame shows the corrected
   line fully landed: "Smart weights often lose to equal weights."
10. **`./art run`** 16:9 (`--height 1080`) then Short (`--height 1920`): Gates L, A, W and B passed on every scene
    (layout audit CLEAN); all Manim beats slotted at 4K. Review-cut Gate V: 20/20 and 12/12 BLOCKERs, all
    `edge-bleed` from the burned-in review labels (known false positive). `media/texts` cleared before each 4K run.
11. **GATE T** (`type_check.py`): PASS for both, first time (smallest runs 47 px vs 41 px floor; 77 px vs 72 px).
12. **`./art final`** 16:9 `--height 2160` → landscape/, then Short `--height 3840` → vertical/; both `ready`.
    Masters renamed to `<slug>-master.mp4` with their `.verified.json`. Skin-lint notes (informational): B90 is a
    Manim outro, and the Short's B00 is ClaudeComposerAsk916, both as the brief asks.
13. **Delivery** (video stream copied, stream MD5 identical; two-pass loudnorm I −14 / TP −1 / LRA 11, linear
    requested, ffmpeg chose dynamic mode; AAC 320k 48 kHz; faststart):
    | | master in | delivery out (ebur128) | duration |
    |---|---|---|---|
    | 16:9 | −24.63 LUFS, TP −5.79 | **−14.1 LUFS**, TP −0.9 | 141.21 s master / 141.30 s delivery |
    | Short | −24.26 LUFS, TP −7.60 | **−14.1 LUFS**, TP −0.9 | 50.75 s master / 50.80 s delivery |
    The measured true peak is −0.9 dBTP, 0.1 dB above the −1 target.
14. **Looked at** 8 evenly spaced frames of each delivery and the last frame of every beat (both formats), plus the
    4K last frame of every Manim slot: no clipping, overlap or wrapped line; numbers match results.json.
15. `description.txt` copied to `/home/user/weekly-submission/OneOverNSurprise-description.txt`. README index not
    edited.

## Hashes
| File | SHA-256 |
|---|---|
| code/results.json | b178223d9ec1cf49d3054739f0adcbddedcd0354415800791d68a12dfbb0b980 |
| code/run.log | 6a8ded4a82202e5d5b6e682affb46cf19d87502a10a401a1c1395bade35d2aec |
| landscape/the-1-n-surprise-master.mp4 (141.21 s) | 33059337f51862e003a825ae1839a60a8b2098ac4fb7a1888de4367d459ed53c |
| landscape/OneOverNSurprise_BoopeshM.mp4 (141.30 s) | 4c34a1b7ec33e852eba9994efd0ca89e33d101824334c40b4d0f13dbc4b0840c |
| vertical/the-1-n-surprise-short-master.mp4 (50.75 s) | ca532e85e00ed84817308e01672a42ad6f3958aa72f74c0d2a5935b5d1c6a1eb |
| vertical/OneOverNSurprise_BoopeshM.mp4 (50.80 s) | 230b0d949e3507c3e4a8b84d390768d02a3ea386d3e06297d29548027d793154 |

Not done: no person listened to the narration (no speech-to-text model was available offline to confirm the
re-voiced B50 by machine); pronunciation relies on the sheet's `pronounce` entries (Kokoro, Garlappi) and was not checked by ear.

## 2026-12-18 — date note (New York time)

- Dates written as "13 Dec" in this folder are UTC dates. In New York time the renders and the commit were on
  Saturday 12 Dec (commits d303bb61 at 21:31 EST and 6b12acaf at 21:33 EST), inside the week of 6–12 Dec. The folder
  name keeps its UTC date. The work reached main on Thu 17 Dec, 15:47 EST (pull request #605).
