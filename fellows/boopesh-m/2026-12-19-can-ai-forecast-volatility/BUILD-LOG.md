# BUILD-LOG — Can AI Forecast Volatility?

**Week covered:** 13–19 Dec 2026
**Built:** 18–19 Dec 2026

One build session, from about 21:20 New York time on Fri 18 Dec 2026 (02:20 UTC on 19 Dec; machine timestamps below
are UTC). Toolkit: /home/user/nikbearbrown/brutalist.art @ a99b5323 (not modified, not updated; `git status`
clean; the Remotion "BEHIND" notice was ignored). Env: /opt/brut/bin (Python 3.13.18, numpy 2.5.5, scipy 1.18.1,
Manim 0.20.1). The 4 CPUs were shared with another builder; the 4K renders were run one at a time.

## Before audio
1. **Rulebook** (BRUTALIST-BRIEF.md) read in full first. Its README-index step was not done (the requester adds
   the index row and commits). No git command was run in the humanitarians-youtube checkout.
2. **Papers.** Engle (1982) and Bollerslev (1986) could not be read: JSTOR, econometricsociety.org, RePEc and the
   free EERI working-paper host (eeri.eu, HTTP 403 from the proxy) are blocked; GitHub code/filename searches found
   no copy. Both are cited for the idea only, ⚠️ in FACTCHECK.md, nothing quoted.
3. **Evidence.** `code/volatility.py` (numpy simulation, seed 20261218, single-threaded BLAS; scipy Nelder-Mead for
   the GARCH likelihood, `lfilter` for the variance recursion) → `code/results.json` + `code/run.log`. Run twice,
   byte-identical (`code/determinism.txt`): results.json `ea0d8d59…521d3b`, run.log `c30e424f…e60e35d`.
   Iteration before that pair: a draft with a 60-day ridge look-back was tried on the main market and 20 test
   markets (worse than 20 days); the look-back was set to 20 days and a 40-year training run added before any
   narration was written. The main market's seed was not changed after seeing its results (on it the learned
   model does worse than the 20-day average; that is reported).
   Headline: direction 49.6% (coin-flip range 48.0–52.0%); size correlation 0.15; error cut vs the long-run
   average 54% (20-day) / 89% (GARCH) / 35% (ridge); 200 more markets: ridge beats the 20-day average in 127,
   GARCH in 0; scored on squared returns the cuts are 4.8% / 6.6% / 4.4%.
4. **Beat sheets** from `make_sheet.py`: every spoken number asserted against results.json; approvals, build
   stamps and measured audio preserved on re-run; it never writes an approval. 16:9: 10 beats, 433 words.
   Short: 6 beats, 130 words.
5. **Assets.** `assets/hai-logo-1-ink.png` (copied from the 13 Dec reel; made by `code/hai_logo_png.py` from
   logos/humanitarians/humanitarians-logo-1.svg); `assets/garch-formula-ink.svg` (`code/make_formula.py`,
   toolkit typeset_math.py).
6. **Scenes.** `scenes.py` (7 Manim scenes) and `short/scenes.py` (5 portrait scenes), pre-checked on isolated
   copies (Gate A static_scene_check, Gate W wcag_margin_check, Gate B manim_layout_audit `--png --curve-strict`
   (+ `--portrait`), and fillcheck.sh at 1920×1080 / 1080×1920). Fixes: B50 headline too long (wrapped), labels
   past the safe area (B20, B30, B50; Short B20, B90), overlapping labels (B30, B40, B70; Short B20), Gate A
   "shapes never change" (B70 and Short B40: an accent rule added), Short B40 underfill (ghost card). Re-run at
   the measured durations: all 12 scenes clean on every check.
7. **Paperwork** written before rendering (GATE F): FACTCHECK, SHOTLIST, PROMPTS (16:9 + short/), PROOF,
   FRICTIONAL, README, description.txt. `factcheck_check.py`: clean on both (one FC-2 empty-source cell fixed).

## Voice approval
`metadata.approvals.voice` was **not** written by this builder. It was recorded by the coordinator in both sheets
(reviewed_at 2026-12-19T02:29:46Z, subject 9fbee75c…c85e) from Boopesh's chat answer on 18 Dec ("Yes, approve
am_onyx"). `./art approvals` exited 0 on both sheets before audio and before every render step.

## Render (19 Dec 2026 UTC)
1. **Audio** (`generate_audio_kokoro.py`, am_onyx, speed 1.0): 16:9 **141.70 s** (B00 9.89, B10 11.42, B20 15.41,
   B30 17.14, B40 18.77, B50 13.99, B60 14.21, B70 20.66, B80 13.44, B90 6.77), inside 2:00–2:40. Short
   **48.47 s** (B00 7.99, B20 12.62, B30 9.19, B40 5.62, B50 8.11, B90 4.94). `make_sheet.py` re-run so cue
   timings and Remotion props use the measured durations.
2. **Remotion**, one beat per call: B00, B10, B80 (16:9) and short B00 (ClaudeComposerAsk916), all exit 0. B10's
   last frame shows the corrected line fully landed: "Forecast how much prices move."
3. **`./art run`** 16:9 (`--height 1080`) then Short (`--height 1920`): Gates L, A, W and B passed on every scene
   (layout audit CLEAN); all Manim beats slotted at 4K (7/7 at 3840×2160, 5/5 at 2160×3840; `./art final` reused
   these slots). Review-cut Gate V: 20/20 and 12/12 BLOCKERs, all `edge-bleed` from the burned-in review labels
   (the known false positive). `media/texts` was cleared before each `./art run`; the gate pre-checks rendered in
   a scratch media folder, so no low-resolution text cache was in the reel.
4. **GATE T** (`type_check.py`): PASS for both, first time. Smallest text runs: 16:9 41 px vs the 41 px floor
   (B60, individual-character fallback), Short 73 px vs 72 px.
5. **`./art final`** 16:9 `--height 2160` → landscape/, then Short `--height 3840` → vertical/; both exit 0
   (GATE T, then the final frame check). Masters renamed to `<slug>-master.mp4` with their `.verified.json`.
   Skin-lint notes (informational): B90 is a Manim outro and the Short's B00 is ClaudeComposerAsk916, as the
   brief asks.
6. **Delivery** (video stream copied, stream MD5 identical; two-pass loudnorm I −14 / TP −1 / LRA 11, linear
   requested, ffmpeg chose dynamic mode; AAC 320k 48 kHz; faststart):
   | | master in | delivery out (ebur128) | duration |
   |---|---|---|---|
   | 16:9 | −24.62 LUFS, TP −2.83 | **−14.1 LUFS**, TP −1.0 | 141.92 s master / 142.00 s delivery |
   | Short | −23.97 LUFS, TP −5.09 | **−14.2 LUFS**, TP −1.0 | 48.54 s master / 48.60 s delivery |
7. **Looked at** 8 evenly spaced frames of each delivery file and the last frame of every beat (both formats):
   no clipping, overlap or wrapped line; numbers match results.json.
8. `description.txt` copied to `/home/user/weekly-submission/CanAIForecastVolatility-description.txt`. README
   index not edited.

## Hashes
| File | SHA-256 |
|---|---|
| code/results.json | ea0d8d590814c39da86be3338804e89e09076c4057a14a7800fb452c30521d3b |
| code/run.log | c30e424ffcd982ece10077fbccebef04191cb4915a7841a1bff4dc2d5f60e35d |
| landscape/can-ai-forecast-volatility-master.mp4 (141.92 s) | 51f14cd26c98914dc92f66847a5d3daa2324bae00bf6d167a055b413662ed38d |
| landscape/CanAIForecastVolatility_BoopeshM.mp4 (142.00 s) | cabfb8b61be52423bbab3263e8786625ff87e9587e0335d182f70ba5cc3be202 |
| vertical/can-ai-forecast-volatility-short-master.mp4 (48.54 s) | 676f96975b7bae44be256edb02322a0fdf2e7c7c51df470170d0c431d81d6420 |
| vertical/CanAIForecastVolatility_BoopeshM.mp4 (48.60 s) | f4c4781da6acfb1f382d17ff71f196124ca72aaa854f5e80a66e29ab431f3d03 |

Not done: no person listened to the narration (pronunciation of GARCH, Bollerslev and Engle was checked only with
Kokoro's phonemizer: ɡˈɑːɹtʃ, bˈɑːlɚslˌɛv, ˈɪŋɡəl); the two papers were not read; nothing was uploaded to Drive.
