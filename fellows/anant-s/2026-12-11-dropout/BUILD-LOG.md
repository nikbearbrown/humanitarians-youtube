# BUILD-LOG — Dropout, Training With Missing Pieces

## 2026-12-06 — planning (film 10 of the series)
- **Choices:** Anant picked the topic and asked for the series format: ai-explainer, default claude-liam / @NikBearBrown branding, greeting "Hello, Liam", no footer or bottom strip.
- **Title and slug:** "Dropout, Training With Missing Pieces", slug `claude-liam-dropout`.
- **Evidence:** `demo/dropout_demo.py` (NumPy; a hand-written 1 → 100 → 100 → 1 ReLU network trained with Adam) is the only source of on-screen numbers. Results are medians over 10 datasets; the illustrated dataset (seed 0) was fixed in the script before any result was seen.
- **First configuration, disclosed:** 3,000 steps at learning rate 0.01. The unregularized network had not yet memorized its points (median training error 0.010), and dropout at ½ tied (median test 0.0718 vs 0.0720, 5 of 10 wins). The film uses training to convergence (10,000 steps, lr 0.003), where dropout cut the median test error from 0.106 to 0.069 and won 7 of 10. The narration says plainly that it lost on 3 of 10. FACTCHECK #10.
- **Gates passed:** `bookend_check` PASS; `beat_lint` clean. **Length:** 651 words.

## 2026-12-06 — GATE P: narration approved
- Anant approved both films' narration as previewed in chat ("Approve both").
- One wording fix made with the approval pass: "Training error always goes up" → "goes up" (FACTCHECK #14); the last verdict line reworded for grammar.

## 2026-12-06 — audio
- **GATE 0:** Kokoro am_onyx, 11 beats, **198.9 s (3:19)** after `pad_silence.py` (B01 lead 0.8 s, BVDT lead 0.5 s, BOUT tail 1.0 s). Align 11/11, 0 fallbacks.
- **Whisper check:** no mispronunciations. "Thinned" is heard as "thin" before "network", where the d merges into the n as in natural speech; flagged for a human listen. "One half" confirmed with the larger model.
- **Slip, fixed:** re-running `make_sheet.py` after the audio dropped the measured audio fields from `beat_sheet.json`. The whole audio pass was re-run (generate → pad → align); Kokoro is deterministic and every duration came back identical.

## 2026-12-06 — evidence fixes before render
- **B04 running mean:** the convergence plot's values were added to the demo (`scaling.running_mean`, same draws) so the scene computes nothing itself. Every existing value was unchanged (key-by-key diff).
- **B06 thinned networks (a real error, caught in the preview):** the demo had drawn a fresh dropout mask for every input point, so each "thinned network" was not a single network and its curve was jagged. Fixed: one mask per hidden layer per thinned network, shared across all inputs. The gap figure moved from 0.036 to **0.033** (spread 0.141, still about a quarter). B06's narration changed by that one number ("about a quarter"), and only B06 was re-recorded and re-aligned (19.16 s). FACTCHECK #13. Every other evidence key is unchanged.

## 2026-12-06 — scenes and previews
- **scenes.py:** six Manim scenes on the house chassis, with the in-process font registration added on the Cross-Entropy film (see that film's BUILD-LOG: Pango had stopped seeing the per-user EB Garamond and PT Mono).
- **Previews (-ql):** clip vs audio within +0.1 to +0.6%. Frames at 50% and 85% inspected by eye.
- **Fixes:** B04 label spacing and plot moved up; B05's legend markers drawn as shapes (the ○ ● glyphs rendered as missing-glyph boxes); two timings trimmed so no cue runs late.

## 2026-12-06 — verdict lengthened before render
- The Cross-Entropy film's first 4K run failed GATE V on its verdict card (six short lines → 28–32% fill). This film's recap lines were as short, so they were lengthened before render, and BVDT was re-recorded (23.71 s after its 0.5 s lead) and re-aligned. New lines: "Dropout switches off a random set of neurons at every training step." · "Each step trains a different thinned network that shares the same weights." · "What survives is scaled up, so each neuron's average output stays the same." · "At test time every neuron is on, with no mask and no scaling at all." · "It trades higher training error for lower test error, on most datasets." · "With too much dropout, the network underfits and test error rises again."
- The fonts were loaded into the Windows session (see the Cross-Entropy BUILD-LOG), so this film's Remotion beats render in EB Garamond.

## 2026-12-06 — 4K runs and final
- **Run 1:** GATE B (strict) on B04: the layout audit measured "running mean of what the neuron sends" past the right safe edge (the audit measures text wider than the final render). Shortened to "running mean of its output"; the B06/B07 right-column labels were tightened at the same time.
- **Run 2:** GATE B on B07 (y-axis tick labels at x −6.33; axis moved in) and GATE T §8.1 on B06 (38 px).
- **Run 3:** GATE V clean; GATE T §8.1 on B06 still 38 px. GATE T's own blob code on the 4K midpoint showed the "text run" was a pair of data dots sliced by the grey thinned-network curves drawn over them. Fix: the dots draw above every curve (`set_z_index`), radius 0.09. A 4K render of B06 then measured 44 px at 50% and 85% before the full run.
- **B06 layout:** the legend moved inside the plot and the right column re-spaced ("gap from the average": full network 0.033, one thinned net 0.14) so nothing overlaps.
- **Master:** `exports/landscape/claude-liam-dropout.mp4`, 3840×2160, 24 fps, 203.6 s, SHA-256 `877749d50f452b58…071f`. It matches `.verified.json` (`ready`).
- **Gates and checks:** GATE V clean (22 frames, 0/0); GATE T PASS (advisory only: §8.10 BVDT recites its card, 0.94); bookend PASS; strip check PASS, 102 samples, 0 hits; master check PASS; loudness PASS, −24.73 LUFS.
- **Hand QC:** every beat at 15/50/85% on the final contact sheets; all text in EB Garamond; nothing clipped or overlapping. Known and accepted: the locked outro wraps the title onto two lines.
- **Delivered:** copied to `Videos\New\` with the Cross-Entropy master (checksums verified). **Not published.**
