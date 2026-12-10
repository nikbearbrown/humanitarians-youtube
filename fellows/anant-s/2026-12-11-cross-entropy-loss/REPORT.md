# Cross-Entropy Loss, How a Model Gets Graded — a 3:14 explainer on the loss a classifier is trained on

**Week:** 6–12 Dec · logged 2026-12-06

**Project:** STEM AI explainer series

**Toolkit:** brutalist.art

- **Drive:** https://drive.google.com/drive/folders/1Ne1QYLsgF9siv0El9qsvbvSiFzPDqNR1
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)
- **Video:** `exports/landscape/claude-liam-cross-entropy.mp4` (16:9, 3840×2160, 24 fps, 3:14)

## What this film is for

It answers one ask: when a model trains, what number is it actually shrinking? The film poses one next-word question, shows that cross-entropy reads only the probability on the right answer, typesets the cost L = −ln p, and places three answers on its curve. It explains why the log is used instead of squared error, runs a real training run, and ends on the cost of the log's harshness: one wrong label can dominate the score.

## What was built

| Part | What it does |
|---|---|
| Script / narration | 11 beats, 635 words, in `SCRIPT.md` (generated from `beat_sheet.json` by `make_sheet.py`, which asserts every spoken figure against `evidence.json` and the length budget). Kokoro `am_onyx`. Audio 193.8 s after padding. |
| Evidence demo | `demo/ce_demo.py` (NumPy, seed 7, under 2 s) writes `demo/evidence.json` and `demo/RUN-LOG.txt`. Gradients are checked against finite differences; the training run asserts the loss falls every step and starts at exactly ln 3. Two runs are byte-identical. |
| Remotion bookends | B00 `ClaudeComposerAsk` (cold open), B01 `BrutalistHesitantWriter` (summary), BVDT `ClaudeVerdictArtifact` (recap), BHTF `ClaudeComposerAsk` (Your Turn), BOUT `ClaudeTitleOutro`. |
| `B02_OneQuestion` | "The cat sat on the …": three probability bars (0.7 / 0.2 / 0.1), the right answer tagged, the wrong bars dimmed. |
| `B03_TheCost` | Typeset L = −ln p with spotlights, its curve, and −ln 0.7 = 0.357. |
| `B04_ThreeAnswers` | Three answers on the curve: 0.105, 1.099 and 4.605; 4.605 ÷ 0.105 ≈ 44. |
| `B05_WhyTheLog` | Cross-entropy vs squared error (≤ 2); slope on the right word's score for a confidently wrong model: 0.99 vs 0.039 (× 25.5). |
| `B06_TrainingRun` | 150 points in 3 classes; loss from ln 3 = 1.099; accuracy flat at 85% from step 24 while the loss keeps falling, 0.37 → 0.34. |
| `B07_OneWrongLabel` | The surest point relabelled: p ≈ 1 in 76,000, loss 11.2 = 181 typical points = 18% of the total. |
| Master | `exports/landscape/claude-liam-cross-entropy.mp4`; 11/11 slots filled (6 Manim, 5 Remotion). |

## Results

| Measure | Value |
|---|---|
| Build chain | `./art run` exit 0 · `./art final` exit 0 (third 4K run) |
| GATE V | 22 frames · BLOCKER 0 · MAJOR 0 |
| GATE T | PASS · 11 beats · 0 FAILs; one advisory: §8.10 BVDT narration recites the card (0.94) |
| Bookend check | PASS |
| Strip check (label corner + full bottom band) | PASS · 97 frames sampled every 2.0 s · 0 hits in both regions |
| Master check | PASS · 3840×2160 · 24 fps · yuv420p · h264 · 193.8 s |
| Loudness | PASS · −24.77 LUFS integrated · −3.00 dBTP true peak |
| Word clock | `align.py` aligned 11/11 beats, 0 fallbacks |
| Length | 3:14 |

## Problems found by running it

1. **Two drafting slips caught by the asserts** — "about twenty-five times" (real ratio 25.5) became "more than twenty-five times"; "seventy-seven thousand" (1/p = 76,389) became "seventy-six thousand". Both fixed before audio.
1. **Preview layouts** — labels crossed empty bar outlines (B02), collided with axis titles (B03, B04), ran off the right edge (B05) or crossed a marker line (B06); B07 was too empty at its midpoint. All fixed before the 4K run.
1. **Fonts had changed on the machine** — Windows no longer listed the per-user EB Garamond and PT Mono, so Manim and Remotion rendered fallback fonts. Fixed by registering the fonts inside `scenes.py` and loading the installed font files into the Windows session; stale caches and clips deleted.
1. **First 4K run: GATE V and GATE T failures** — B01 ran past title-safe at fontSize 180 (→ 160, later 168 for fill); the verdict card filled only 28–32% (lines lengthened, BVDT re-recorded); B07's smallest text run was 40 px.
1. **Second 4K run** — B01 filled 53% (→ fontSize 168); GATE T read B07's scatter markers as a 37 px text run (markers enlarged above the 41 px floor).

## Evidence

- `FACTCHECK.md` — 20 claims; 3 corrected (the two narration figures above, and the verdict lines rewritten for fill).
- `SOURCES.md` — Goodfellow, Bengio & Courville, *Deep Learning* (2016) §5.5, §6.2; Nielsen, *Neural Networks and Deep Learning* ch. 3; Bishop, *PRML* (2006) §4.3.4; seeds.
- `demo/ce_demo.py`, `demo/evidence.json`, `demo/RUN-LOG.txt` — Python 3.12.13, NumPy 2.5.5, Windows 11.
- `claude-liam-cross-entropy.verified.json` — status `ready`, sha256 `339464a57e7ec92a13dde6666ed4fa279a09ebee8af7fe816b70059503b92835`, 193.79 s.
- `CHECKS-REPORT.md`, `TYPECHECK.md`, `BUILD-LOG.md`.
