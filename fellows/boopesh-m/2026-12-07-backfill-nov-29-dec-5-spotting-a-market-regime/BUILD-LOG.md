# BUILD-LOG — Spotting a Market Regime

**Backfill for the week of 29 Nov – 5 Dec 2026, made on 7 Dec 2026.**

Built on 7 Dec 2026 (New York time; the build session ran from about 18:45 EST, which is already 8 Dec
in UTC, so some machine timestamps below read 2026-12-08 UTC). Nothing here was made during 29 Nov – 5 Dec.
Toolkit: /home/user/nikbearbrown/brutalist.art @ a99b5323 (not modified, not updated; the Remotion
"BEHIND" notice was ignored as the brief says). Env: /opt/brut/bin (Python 3.13.18, numpy 2.5.5,
Manim 0.20.1). The 4 CPUs were shared with another builder.

## Done before audio
1. **Rulebook** read in full first (BRUTALIST-BRIEF.md). Its step 6 (add a README index row) was **not**
   done: the request says the index rows will be added by the requester.
2. **Paper.** Hamilton (1989) not reachable: JSTOR, econometricsociety.org, RePEc/IDEAS and econweb.ucsd.edu
   refused by the proxy; GitHub code search found citations and one R replication repo (code and data only).
   ⚠️ in FACTCHECK.md; nothing quoted.
3. **Evidence.** `code/regime_hmm.py` (numpy only, seed-locked) writes `code/results.json` + `code/run.log`.
   Run twice, byte-identical: results.json `1bbfbed4bc00bcef098c3c44176dd453139a113dd56495a79078c3f5c0d41111`,
   run.log `0e76de9aa8c43e6d2762e8e26df2d044715fd6b6e0e4b5f47c0b719244be41da` (`code/determinism.txt`).
   Iteration: the first run (stormy σ 2.4 = 3× calm) gave a median delay of 0 days; changed to 2× before any
   narration was written; a sensitivity table (1.5×, 2×, 3×) is now produced by the same script.
   Headline: learned σ 0.813 / 1.559 (true 0.80 / 1.60); held-out accuracy real time 89.25%, hindsight
   94.44%, always-calm 76.11%; median delay 2 days (max 11, 21 of 27 storms caught); 5 of 8 short storms missed.
4. **Beat sheets** from `make_sheet.py`: every spoken number asserted against results.json; approvals,
   build stamps and measured audio preserved on re-run; it never writes an approval. 16:9: 10 beats
   (B00…B90), 430 words. Short: 6 beats, 134 words.
5. **Assets.** `assets/hai-logo-1-ink.png` (1024 px, `code/hai_logo_png.py`, from logos/humanitarians/
   humanitarians-logo-1.svg; identical bytes to the 22 Nov reel's); `assets/forward-formula-ink.svg`
   (`code/make_formula.py`, toolkit typeset_math.py).
6. **Scenes.** `scenes.py` (7 Manim scenes) and `short/scenes.py` (5 portrait scenes), pre-checked on isolated
   copies (so no low-resolution text cache landed in the reel): Gate A (static_scene_check), Gate W
   (wcag_margin_check), Gate B (manim_layout_audit --png --curve-strict, --portrait for the Short) and
   fillcheck.sh (final_frame_check at 50%/85%, 1920×1080 / 1080×1920 drafts), first at estimated and again
   at measured durations: all clean. Draft stills looked at by eye.
   Fixes along the way: `add_line_to` needed numpy arrays and an explicit `import numpy as np` (Gate A's
   sandbox); B40 needed a shape change (Gate A "shapes never change"); B50 caption and B60 "100%" past the
   safe area; B20 axis labels at the safe edge; two portrait titles too wide; every landscape line kept under
   10 units after finding that Manim wraps lines wider than ~10.5 units at 854 px; the storm tint was scored
   as low-contrast ink by the frame check (lighter tint + a solid accent strip); B60 label crowding (moved
   into the legend); Short B40/B50 underfill (ghost tiles, card outlines kept).
7. **Paperwork** written before rendering (GATE F): FACTCHECK, SHOTLIST, PROMPTS (16:9 + short/), PROOF,
   FRICTIONAL.

## Voice approval
`metadata.approvals.voice` was **not** written by this builder. The coordinator reported that Boopesh
approved am_onyx for the four backfill videos himself in chat ("Yes, approve am_onyx") and recorded it in
both sheets (reviewed_at 2026-12-08T00:05:03Z = 7 Dec 19:05 EST; subject_sha256 9fbee75c…). Before audio,
`./art approvals` was run on both sheets and exited 0. `make_sheet.py` preserves the block.

## Render (7 Dec 2026, evening New York time; shared CPUs)
1. **Audio** (`generate_audio_kokoro.py`, am_onyx, speed 1.0): 16:9 **136.12 s** of narration (B00 8.66,
   B10 9.34, B20 13.61, B30 16.03, B40 21.98, B50 14.76, B60 13.61, B70 18.79, B80 12.96, B90 6.38), inside
   2:00–2:40, no trim. Short **46.08 s** (B00 7.18, B20 11.78, B30 10.13, B40 6.12, B50 6.38, B90 4.49).
   `make_sheet.py` re-run so cue timings and Remotion props use the measured durations; the fillcheck was
   re-run at measured durations (clean, both formats).
2. **Remotion**, one beat per call: B00, B10, B80 (16:9) and short B00 (ClaudeComposerAsk916). B10's last
   frame shows the corrected line fully landed: "Spot a storm a few days in." The "BEHIND" notices were
   ignored. `remotion_scenes.py` updates the git-ignored `runtime/remotion/_bench/consumers.json` in the
   toolkit; `git status` there stays clean.
3. **`./art run`** (16:9 `--height 1080`, Short `--height 1920`): Gates L, A, W and B passed on every scene
   and all Manim beats were slotted at 4K. Review-cut Gate V: 20/20 and 10/10 BLOCKERs, all `edge-bleed`
   from the burned-in review labels (the known false positive); the final frame check in `./art final` is
   the binding one. `media/texts` was cleared before each 4K run.
4. **GATE T** (`type_check.py`): 16:9 PASS first time. The Short failed twice on B20 (§8.1 "text run"
   31 px): first the separate return spikes (fixed by a teal zero line joining them; the 16:9 already had
   one), then the isolated "~" glyph in "~0.8%" / "= " in "one spike = one day" (labels reworded:
   "calm: 0.8% a day", "one spike per day"). B20 alone re-rendered each time; then PASS.
5. **`./art final`** 16:9 then Short, one after the other; both exited 0 (GATE T, then final_frame_check).
   Masters renamed to `<slug>-master.mp4` with their `.verified.json`. Skin-lint notes (informational):
   B90 is a Manim outro, not ClaudeTitleOutro, as the brief asks; the Short's B00 is ClaudeComposerAsk916, as
   the brief asks.
6. **Delivery** (`deliver.py`: video stream copied, two-pass loudnorm I −14 / TP −1 / LRA 11 linear requested,
   AAC 320k, faststart; ffmpeg chose dynamic mode for both):
   | | master in | delivery out (ebur128) | duration |
   |---|---|---|---|
   | 16:9 | −24.43 LUFS, TP −2.93 | **−14.2 LUFS**, TP −0.9 | 136.33 s master / 136.40 s delivery |
   | Short | −23.85 LUFS, TP −6.61 | **−14.1 LUFS**, TP −0.9 | 46.21 s master / 46.30 s delivery |
   Both inside −14 ± 0.5 LUFS and under 180 s. The measured true peak is −0.9 dBTP, 0.1 dB above the −1 target.
7. **Looked at** 8 evenly spaced frames of each delivery file and the last frame of every beat (both
   formats), at 4K for the 16:9 Manim beats: no clipping, overlap or wrapped line.
8. `description.txt` copied to `/home/user/weekly-submission/SpottingAMarketRegime-description.txt`.
   The README index row was not added (left to the requester).

## Hashes
| File | SHA-256 |
|---|---|
| code/results.json | 1bbfbed4bc00bcef098c3c44176dd453139a113dd56495a79078c3f5c0d41111 |
| code/run.log | 0e76de9aa8c43e6d2762e8e26df2d044715fd6b6e0e4b5f47c0b719244be41da |
| landscape/spotting-a-market-regime-master.mp4 | fad3cd0247b08191067e90c1e325ce917da5541d94c60be11682e50cceed7d3b |
| landscape/SpottingAMarketRegime_BoopeshM.mp4 | 57efd322a08e9a4c8d2d1b65596a2724f01be2419f156fbb6f4faad90a5f2b9a |
| vertical/spotting-a-market-regime-short-master.mp4 | 7ebad00e4190bd827218abfda1a536096e28e602fdce4b9360cfc01482a03cdb |
| vertical/SpottingAMarketRegime_BoopeshM.mp4 | 4dbe5ad9b10ecff07589dfdd9bbe5a058765b6d9a40e91bca3bd39fb155fa54e |
