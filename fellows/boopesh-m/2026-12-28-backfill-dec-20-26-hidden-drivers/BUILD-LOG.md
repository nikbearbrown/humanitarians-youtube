# BUILD-LOG — Can AI Find a Market's Hidden Drivers?

**Backfill.**

- **Week covered:** 20–26 Dec 2026 (week 11)
- **Built:** 28 Dec 2026, New York time

One build session, from about 17:35 to 19:15 New York time on Mon 28 Dec 2026 (22:35 UTC on 28 Dec to 00:15 UTC on
29 Dec; machine timestamps below are UTC). Toolkit: /home/user/nikbearbrown/brutalist.art @ a99b5323. This build
did not modify or update it, and the Remotion "BEHIND" notice was ignored. At the end, `git status` there shows
`runtime/remotion/package-lock.json` modified: 24 `libc` lines removed, file time 22:30:32Z. That is before this
build's first command (22:35:48Z), and this build ran no npm command, so the change came from somewhere else. It was
left as found. Env: /opt/brut/bin (Python 3.13.18, numpy 2.6.0, Manim 0.20.1). The 4 CPUs and the render lock
(`flock …/render.lock`) were shared with two other builders. Every Manim, Remotion, `./art run`, `./art final` and
ffmpeg encode step ran under the lock.

## Before audio
1. **Rulebook** (BRUTALIST-BRIEF.md) read in full first. Its README-index step was not done (the requester adds the
   index row and commits). No git write command was run in the humanitarians-youtube checkout.
2. **Papers.** Connor & Korajczyk (1986) and Avellaneda & Lee (2010) could not be read. The proxy refused
   sciencedirect, SSRN, math.nyu.edu, and the maynooth, berkeley and stanford hosts of copies (HTTP 403). GitHub code
   and repository searches found no copy. Both are cited for the idea only, marked ⚠️ in FACTCHECK.md, and nothing
   is quoted. Their surnames are on screen (B70, B90) but not spoken, because Kokoro's pronunciation could not be
   confirmed.
3. **Evidence.** `code/hidden_drivers.py` is a numpy simulation: seed 20261228, single-threaded BLAS, 50 stocks,
   3 hidden drivers, 5 learning years and 5 test years, plus 200 more markets at noise ×1 and ×2. It writes
   `code/results.json` and `code/run.log`. It was run twice with byte-identical output (`code/determinism.txt`):
   results.json `ae9e065e…85fe2d7` and run.log `c5a3b8f7…20b0c7f6`.
   - One change came before that pair. The first draft's hedge reference ("the 10 stocks' own noise") was beaten by
     the PCA hedge, so it was not a floor. It was replaced by the same projection hedge built with the true
     exposures. This was done before any narration was written. The seed and the market recipe were not changed.
   - Headline numbers:
     - Top three components explain 39.6% on the learning years, 39.1% on the test years; the true share is 35.1%.
     - Test-year correlations: 0.975 / 0.916 / 0.708.
     - Hedge: daily risk 1.13% unhedged, 0.68% with the market only (−40%), 0.38% with 3 components (−67%), 0.38%
       with the true exposures (−66%).
     - 200 markets: own-driver match 200/200 for each component; the component hedge beat the market hedge in
       200/200; mean risk cuts 69% vs 42%.
     - With twice the noise, rates match at 0.076.
4. **Beat sheets** come from `make_sheet.py`. Every spoken number is asserted against results.json. Approvals,
   build stamps and measured audio are kept on re-run, and the script never writes an approval. 16:9: 10 beats, 435
   words. Short: 6 beats, 129 words.
5. **Assets.** `assets/hai-logo-1-ink.png` (copied from the 19 Dec reel, made by `code/hai_logo_png.py`) and
   `assets/drivers-formula-ink.svg` (`code/make_formula.py`, toolkit typeset_math.py).
6. **Scenes.** `scenes.py` has 7 Manim scenes and `short/scenes.py` has 5 portrait scenes. Each was pre-checked on
   an isolated copy:
   - Gate A: static_scene_check.
   - Gate W: wcag_margin_check.
   - Gate B: manim_layout_audit `--png --curve-strict` (plus `--portrait` for the Short).
   - A low-fps 1920×1080 / 1080×1920 render with a fill check at 50 / 85 / 95% of each beat (final_frame_check
     rules).

   Fixes:
   - Long titles wrapped by Pango (16:9 B90, Short B90): split into explicit lines.
   - Text past the safe area or across card edges (B20, B30, B50 drop labels, B70 references, B90 credits; Short
     B30 subtitle, Short B90): shortened or moved.
   - The B30 headline collided with the "no labels given" chip, and its axis caption overlapped the 27% label: chip
     and caption moved, 30% tick dropped.
   - Short B40 value labels overlapped the row labels: re-laid out.

   Re-run at the measured durations: all 12 scenes A=0 W=0 B=0. Fill at 85%: 16:9 69–87%, Short 62–77% (all ≥ 55%).
7. **Paperwork** (GATE F) was written before rendering: FACTCHECK (34 rows; Short 8), SHOTLIST, PROMPTS (16:9 +
   short/), PROOF, FRICTIONAL, README and description.txt. `factcheck_check.py` was clean on both.

## Voice approval
`metadata.approvals.voice` was **not** written by this builder. The coordinator recorded it in both sheets
(reviewed_at 2026-12-28T23:05:14Z, subject 9fbee75c…c85e) from Boopesh's chat answer on 28 Dec ("Yes, approve
am_onyx"). Before that, `./art approvals` exited 1. Afterwards it exited 0 on both sheets: before audio, after the
`make_sheet.py` re-run, and before each `./art final`.

## Render (28 Dec 23:05 UTC – 29 Dec 00:10 UTC)
1. **Audio** (`generate_audio_kokoro.py`, am_onyx, speed 1.0):
   - 16:9 **138.42 s**, inside 2:00–2:40: B00 11.62, B10 10.22, B20 13.66, B30 18.24, B40 15.96, B50 15.65,
     B60 12.96, B70 19.49, B80 13.54, B90 7.08.
   - Short **47.85 s**, inside 0:40–0:55: B00 11.11, B20 8.35, B30 9.70, B40 7.58, B50 5.78, B90 5.33.
   - `make_sheet.py` was re-run so cue timings and Remotion props use the measured durations. Approvals were kept.
2. **Remotion**, one beat per call: B00, B10 and B80 (16:9) and Short B00 (ClaudeComposerAsk916), all exit 0. B10's
   last frame shows the corrected line fully landed: "Fifty stocks, a few drivers."
3. **`./art run`**, 16:9 (`--height 1080`) then Short (`--height 1920`):
   - Gates L, A, W and B passed on every scene, with the layout audit CLEAN. Gate SHAPE skipped (not a finance
     reel).
   - All Manim beats were slotted at 4K: 7/7 at 3840×2160 and 5/5 at 2160×3840. `./art final` reused these slots.
   - Review-cut Gate V: 20/20 and 12/12 BLOCKERs, all `edge-bleed` from the burned-in review labels (the known
     false positive). Contact sheets looked fine.
4. **GATE T** (`type_check.py`):
   - 16:9: PASS first time. Smallest text run 41 px against the 41 px floor (B20, individual-character fallback).
   - Short: **FAIL** first time on B20 (a "28 px text run", accent contrast 2.74:1, per-blob contrast 1.46:1).
     - Cause: the chart lines. At 75% opacity, overlapping teal and accent lines blended to a dark brown that the
       checker reads as muted text, and the accent lines blended to the checker's terracotta. No real text was too
       small.
     - Fix: the Short's B20 lines are drawn at full opacity. The design and data are otherwise unchanged; the 16:9
       already passed and was not changed.
     - Re-check: the stale slot was moved aside so `./art run` re-rendered B20, and Gates A, W and B were clean.
       GATE T then passed, smallest text run 82 px against 72 px.
5. **`./art final`**: 16:9 `--height 2160` → landscape/, then Short `--height 3840` → vertical/. Both exit 0 (GATE
   T, then the final frame check), and both `.verified.json` show status `ready`. Masters were renamed to
   `<slug>-master.mp4` along with their `.verified.json`; the `output` path inside each JSON still shows the
   pre-rename name. Skin-lint notes, informational only: B90 is a Manim outro and the Short's B00 is
   ClaudeComposerAsk916, as the brief asks.
6. **Delivery**: video stream copied, with stream MD5 identical to the master (16:9 `f6c171cb…`, Short
   `f620907c…`). Audio: two-pass loudnorm I −14 / LRA 11, linear requested (ffmpeg chose dynamic mode); AAC 320k
   48 kHz; faststart.
   - The first pass used TP −1 and measured true peak −0.88 (16:9) and −0.98 (Short) dBTP after AAC encoding. That
     is over or at the −1.0 limit, so both were redone with a −1.5 target.

   | | master in | delivery out (ebur128 / loudnorm measure) | duration |
   |---|---|---|---|
   | 16:9 | −24.55 LUFS, TP −3.40 | **−14.2 LUFS** (−14.22), TP −1.4 (−1.44) | 138.58 s master / 138.70 s delivery |
   | Short | −23.93 LUFS, TP −2.97 | **−14.2 LUFS** (−14.27), TP −1.5 (−1.47) | 47.92 s master / 48.00 s delivery |
7. **Looked at**: 8 evenly spaced frames of each delivery file and the last frame of every beat, in both formats.
   - No clipping, overlap or wrapped line. Every number matches results.json: 27% / 9% / 3%, 40%, 35%;
     0.97 / 0.92 / 0.71; 1.13% / 0.68% / 0.38% / 0.38% with −40% / −67% / −66%; 200 of 200 twice; 69% / 42%;
     1.00 · 0.99 · 0.94 then 0.52; 0.08.
   - One mid-animation frame of Short B30 catches the white "0.71" label while its bar is still growing, so part of
     the label sits on the light track for a moment. It is fully on the bar at rest.
   - The composer cards greet "Hi, Boopesh", as in the 19 Dec reel. This is the reel's own fellow; the brief's
     no-first-names rule is about other fellows and PMs.
8. `description.txt` was copied to `/home/user/weekly-submission/HiddenDrivers-description.txt`. Unlike the
   19 Dec reel, its voice line says the script was drafted with Claude for Boopesh, not "Boopesh's script". The
   README index was not edited.

Differences from the 19 Dec template, by the brief:
- The Short's description has chapter timestamps.
- The backfill labelling ("Backfill." with week covered / built) is used in every document, the description and
  the outro.

## Hashes
| File | SHA-256 |
|---|---|
| code/results.json | ae9e065e0eb1799fafa62e89f272039a8bb07fad9caa8174b01b1972485fe2d7 |
| code/run.log | c5a3b8f707a1b762bf94c371b21b826132329ecc6c668cbb5ee6d47220b0c7f6 |
| landscape/can-ai-find-hidden-drivers-master.mp4 (138.58 s) | a1e4757eb3876b59858187b105c48a15d842d80a81ff378609f3a1c0c4c0ca08 |
| landscape/HiddenDrivers_BoopeshM.mp4 (138.70 s) | ccf18efdf96a2c558cc2af4e256404bab2cb796826be232577f56268723fe17b |
| vertical/can-ai-find-hidden-drivers-short-master.mp4 (47.92 s) | bfa83001478b16573f9090e560cc2f8e2fe1a34097855e879be4e98601575876 |
| vertical/HiddenDrivers_BoopeshM.mp4 (48.00 s) | a1f69bc58226307f080dbccdbf203102e223a8ac3765dbd675afa857f4174fd3 |

Not done or not verified:
- No person has listened to the narration.
- The two papers were not read.
- Boopesh has not reviewed the claims or the script.
- Nothing was uploaded to Drive.

## Re-render, 28 Dec 2026 (New York time; 00:30–01:15 UTC on 29 Dec)
**re-render 28 Dec: build date removed from the video at Boopesh's request; recorded here and in README.**
The video no longer says when it was made. It still says "backfill" and names the week it covers. The real build
date (28 Dec 2026, New York time) stays in the records: README, this log, FACTCHECK/PROOF/FRICTIONAL and the
beat sheets' `metadata.built`/`date`. Nothing else in the content was changed: same data, seed, numbers, scenes
and voice.

What changed:
- Narration B00, 16:9: "…a backfill for the week of December twentieth to twenty-sixth. Can AI find…" (the words
  "made on December twenty-eighth" were removed). Short B00: "…This backfill covers December twentieth to
  twenty-sixth: can AI find…". No Remotion prop or composer text carried the date.
- On screen: 16:9 B90 outro credit line is now "Backfill for 20–26 Dec 2026" (it said "…, made 28 Dec 2026").
  The Short's outro already read "Backfill: 20–26 Dec 2026" and was not changed.
- `description.txt` and `short/description.txt`: the "Built: 28 Dec 2026" line and "made on 28 Dec" / "made 28 Dec"
  were removed; chapter timestamps were updated to the new cut. The FACTCHECK quoted-claim rows (16:9 rows 1 and 34,
  Short row 1) and the SHOTLIST rows and beat starts were updated so they quote what the video now says.
- `make_sheet.py` now asserts that no narration contains "twenty-eighth", "28" or "made on", that B00 still says
  "backfill" and "December twentieth to twenty-sixth", and that no Remotion prop contains the date. (It had no
  assert on the old phrase.)

Rebuilt only what changed:
1. `make_sheet.py` re-run; `./art approvals` exit 0 on both sheets (voice approval preserved; its subject is the
   voice only, so the narration edit did not invalidate it). No approval was written.
2. Audio, B00 only (Kokoro am_onyx, speed 1.0): 16:9 **10.03 s** (was 11.62), Short **9.74 s** (was 11.11). Totals:
   16:9 136.83 s (inside 2:00–2:40), Short 46.48 s (inside 0:40–0:55). `make_sheet.py` re-run so B00 props use the
   measured duration.
3. Remotion B00 (`ClaudeComposerAsk`) and Short B00 (`ClaudeComposerAsk916`), `--force`, exit 0. `remotion_scenes.py`
   also updated `runtime/remotion/_bench/consumers.json` in the toolkit (untracked bench file; toolkit `git status`
   unchanged apart from the pre-existing package-lock.json note above).
4. 16:9 `manim/B90.mp4` moved aside so `./art run` re-rendered it (3840×2160). `media/texts` cleared in both.
5. `./art run` 16:9 `--height 1080`: Gates L, A, W clean on B90; layout audit (Gate B) 9 snapshots CLEAN. Short
   `--height 1920`: nothing to render, recompiled; Gate L clean. Gate V on the review cuts: 20/20 and 12/12
   BLOCKERs, all `edge-bleed` from burned-in review labels (the known false positive, same as the first build).
6. GATE T: PASS on both (16:9 10 beats, 0 FAILs, B90 smallest run 77 px ≥ 41; Short 6 beats, 0 FAILs).
7. `./art final` 16:9 `--height 2160` and Short `--height 3840`: both exit 0, `.verified.json` status `ready`.
   Masters renamed to `<slug>-master.mp4` / `<slug>-short-master.mp4`, overwriting the first build's.
8. Delivery: video stream copied (stream MD5 identical to master: 16:9 `8bc0fd7b…`, Short `0ce549b4…`); two-pass
   loudnorm I −14 / LRA 11 / TP target −1.5 (as in the first build), AAC 320k 48 kHz, faststart.

   | | master in | delivery out (ebur128 / loudnorm measure) | duration |
   |---|---|---|---|
   | 16:9 | −24.52 LUFS, TP −3.64 | **−14.2 LUFS** (−14.22), TP −1.5 (−1.46) | 137.00 s master / 137.10 s delivery |
   | Short | −23.83 LUFS, TP −2.96 | **−14.2 LUFS** (−14.28), TP −1.5 (−1.47) | 46.54 s master / 46.60 s delivery |
9. Looked at: frames of B00 (3, 6, 9.8 s) and B90 (131, 134, 136.8 s) of the 16:9, B00 and B90 of the Short, and 8
   evenly spaced frames of each delivery. No date on screen; outro reads "Backfill for 20–26 Dec 2026"; no
   clipping or overlap; numbers unchanged (0.97 / 0.92 / 0.71, 1.13% / 0.68% / −40% / −67%, 200 of 200, 0.08,
   1.00 · 0.99 · 0.94 then 0.52).
10. `description.txt` copied again to `/home/user/weekly-submission/HiddenDrivers-description.txt`.
    `factcheck_check.py` clean on both.

Hashes after the re-render (they replace the video rows in the table above):
| File | SHA-256 |
|---|---|
| landscape/can-ai-find-hidden-drivers-master.mp4 (137.00 s) | 0f3f442b5b6aa89cdd44a58470d4e6b569476907b5f5fefae868fa8c1dfd852a |
| landscape/HiddenDrivers_BoopeshM.mp4 (137.10 s) | 51c4015c9128d3b4e6b0237c4091961146934d1f70d4f7bb576631ff9588661c |
| vertical/can-ai-find-hidden-drivers-short-master.mp4 (46.54 s) | 84ca8ed156f86a22ed20dbd2615e813a5d629f33f903b4db8d7c541a51e1fe50 |
| vertical/HiddenDrivers_BoopeshM.mp4 (46.60 s) | a5a19c0858092482f770cbf2a759312ab18fddbd306d99e29308c0475d467d21 |
| HiddenDrivers-description.txt | 7db93b5363eecbc9732aeeacb4248aa385bff55c857e7b2a2ca868451d903f2a |

Still not verified: no person has listened to the new B00 narration.
