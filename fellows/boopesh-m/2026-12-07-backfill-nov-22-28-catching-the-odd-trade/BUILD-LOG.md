# BUILD-LOG — Catching the Odd Trade

**Backfill for the week of 22–28 Nov 2026, made on 7 Dec 2026.**

Built on 7 Dec 2026, New York time (the session clock is UTC: work ran from about 23:50 UTC on 7 Dec to about
01:10 UTC on 8 Dec, i.e. 18:50–20:10 on 7 Dec in New York). Nothing in this folder was made during 22–28 Nov.
Toolkit: /home/user/nikbearbrown/brutalist.art @ a99b5323 (not modified, not updated; `git status` clean after).
Env: /opt/brut/bin (Python 3.13.18, numpy 2.5.5, scikit-learn 1.9.1, Manim 0.20.1). CPUs shared with another builder.

## Done, in order
1. **Source.** Liu, Ting & Zhou (ICDM 2008) unreachable (all hosts refused by the proxy; no GitHub copy) → ⚠️ cited
   only. The method and score formula were read in the installed scikit-learn 1.9.1 source (`_iforest.py`).
2. **Evidence.** `code/isolation_forest.py` (numpy + scikit-learn, seed 20261128) → `code/results.json` + `code/run.log`.
   Run twice, byte-identical (`code/determinism.txt`): results.json `7dcd4bb93bfacd95c3b801d846ec3c83ae0a55a9a4162cba2bfe83e221f0009b`,
   run.log `b3121f80cc19a4cd08a557e0a33409b9ce220f137743fa14c07b4d2564800bc5`. The data design was not changed after
   the first run. Path length from `score_samples` matches a direct tree walk to 3.6e−15.
   Headline: flag 20 → 14 of 20 planted caught, 6 false alarms; flag 40 → all 16 off-cloud caught, 24 false alarms
   (19 block trades); 4 quiet planted trades rank 483–1,841 of 2,000; mean paths 4.7 (off-cloud) vs 13.2 (everyday).
3. **Assets.** `code/hai_logo_png.py` (copied from the 2026-11-22 reel) → `assets/hai-logo-1-ink.png`;
   `code/make_formula.py` (toolkit `typeset_math.py`) → `assets/score-formula-ink.svg`; both copied to `short/assets/`.
4. **Beat sheets** from `make_sheet.py`; every spoken number asserted against results.json; approvals and audio
   measurements preserved, never written. 16:9: 10 beats, 441 words. Short: 5 beats, 144 words.
5. **Voice approval.** Not written by this builder. Boopesh approved `am_onyx` for the backfill videos in chat; the
   coordinator recorded it in both sheets (reviewed_at 2026-12-08T00:05:03Z, subject 9fbee75c…c85e).
   `./art approvals` exited 0 for both before audio.
6. **Audio** (`generate_audio_kokoro.py`, speed 1.0, pronounce Liu → ljˈuː, Zhou → dʒˈoʊ): 16:9 132.80 s
   (B00 8.47 · B10 9.29 · B20 15.82 · B30 16.63 · B40 15.84 · B50 15.70 · B60 12.72 · B70 15.60 · B80 16.63 · B90 6.10);
   Short 47.05 s. `make_sheet.py` re-run to carry the measured durations into the Remotion props.
7. **Pre-checks before any 4K render** (all standalone, in scratch copies so the reel's Manim text cache stayed clean):
   - fill pre-check (`fillcheck.sh`, 1920×1080 / 1080×1920) until Clean; last frame of every scene rendered and
     checked too (end states are not sampled by the 50 %/85 % check);
   - Gate A and Gate W: clean on all 11 scenes; Gate B (strict, `--portrait` for the Short): clean after fixes.
   Fixes along the way: `ndarray.ptp` (gone in NumPy 2) → `np.ptp`; right-edge bleed on B20/B40/B70; B20 y-label on the
   headline and x-label 0.12 below the safe area; B30 counters over panel titles, the odd trade on the panel edge,
   and a text counter that showed garbled glyphs mid-morph (now swaps instantly); B40 tree grid touching the
   headline; B60 caption collision; B70 and Short B40 Venn labels crossed by the other circle's arc (Gate B
   "label on a curve"); Short B20 kicker too long; Short outro credit line 0.09 outside the portrait safe area.
   Lines that `fit()` would have shrunk below ~24 pt were shortened (GATE T floor). Every Clock now refuses to render
   a scene whose animations end after its narration; it caught Short B20 (13.10 s > 12.94 s) once.
8. **Remotion**, one beat per call: B00, B10, B80 (16:9) and Short B00. B10's last frame shows the corrected line
   fully landed: "Catch odd trades by isolating them."
9. **`./art run`** (16:9, then Short): Gates L, A, W, B passed; all slots filled. Gate V on the review cuts: only
   `edge-bleed` BLOCKERs on every frame from the burned-in review labels (known false positive).
   4K last frames looked at: no wrapped lines.
   Rendered Manim lengths vs narration: B30 16.92 s vs 16.63 s (+1.7 %) and Short B20 13.38 s vs 12.94 s (+3.4 %),
   from Manim rounding each short `play()` up to whole frames; the compiler retimes these silently (±5 %).
10. **GATE T.** 16:9 PASS first time (smallest run 44 px vs 41 px floor). Short failed twice:
    B40 "different/wrong" serif labels 53 px then 64 px (< 72 px) → Inter at 30; B90 "terracotta accent text":
    cream-on-ACCENT glyph edges on the SUBSCRIBE pill blend to within ±40 of #D97757 at portrait scale (an INK edge
    stroke did not help) → the Short's pill is TEAL. Then PASS (smallest 72 px vs 72 px floor on B30).
11. **`./art final`**, one after the other: 16:9 `--height 2160` → landscape/, Short `--height 3840` → vertical/.
    Both `ready` (GATE T, then the final frame check). Masters renamed to `<slug>-master.mp4` with `.verified.json`.
12. **Delivery**: video stream copied (stream MD5 identical to the master), two-pass loudnorm I −14 / TP −1 / LRA 11
    (`linear=true` requested; ffmpeg used dynamic mode), AAC 320k 48 kHz, `+faststart`.
    | | master in | delivery out (ebur128) |
    |---|---|---|
    | 16:9 | −24.69 LUFS, TP −4.73 | **−14.1 LUFS**, TP −1.0 dBTP, 133.10 s |
    | Short | — | **−14.1 LUFS**, TP −0.9 dBTP, 47.20 s |
13. **Looked at** 8 evenly spaced frames and the last frame of every beat in both delivery files: no clipping,
    overlap or wrap. Description copied to `/home/user/weekly-submission/CatchingTheOddTrade-description.txt`.
    The fellows README index was not edited (the coordinator adds the rows).

## Hashes
| File | SHA-256 |
|---|---|
| code/results.json | 7dcd4bb93bfacd95c3b801d846ec3c83ae0a55a9a4162cba2bfe83e221f0009b |
| code/run.log | b3121f80cc19a4cd08a557e0a33409b9ce220f137743fa14c07b4d2564800bc5 |
| landscape/catching-the-odd-trade-master.mp4 (133.04 s) | 0015b5ef668c107cb6bb8daa9c8943148bcaac760d3e9585d801f01dbcdb45be |
| landscape/CatchingTheOddTrade_BoopeshM.mp4 (133.10 s) | 5b69c0f8b4d5c7cc32e144a2d2499eb4b0cb31fab3002eb80a717b6ae8b4f46c |
| vertical/catching-the-odd-trade-short-master.mp4 (47.13 s) | a196db6522f31215945ba2a1d68fadc7349dc9387d6d1544c5489ce0a0dc5906 |
| vertical/CatchingTheOddTrade_BoopeshM.mp4 (47.20 s) | 1c1e9393f9d07d1fb45589f924e3c8297488adfe1f2b267f771f95dafbfb24ac |

Not done: no person listened to the narration; pronunciation checked with Kokoro's phonemizer only.
Skin lint (informational): B90 is a Manim outro, not ClaudeTitleOutro, as the brief asks.
