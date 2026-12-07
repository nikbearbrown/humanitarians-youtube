# Dropout, Training With Missing Pieces — a 3:24 explainer on the regularizer that switches neurons off

**Week:** 6–12 Dec · logged 2026-12-06

**Project:** STEM AI explainer series

**Toolkit:** brutalist.art

- **Drive:** https://drive.google.com/drive/folders/1Ne1QYLsgF9siv0El9qsvbvSiFzPDqNR1
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)
- **Video:** `exports/landscape/claude-liam-dropout.mp4` (16:9, 3840×2160, 24 fps, 3:24)

## What this film is for

It answers one ask: how can switching off random neurons make a network better? The film starts from the Overfitting episode's problem (a network far too big for 20 noisy points), shows the dropout masks and the bookkeeping that keeps each neuron's average output unchanged, runs the same network with dropout on ten datasets, explains the "crowd of thinned networks" view, and ends on where dropout stops helping.

## What was built

| Part | What it does |
|---|---|
| Script / narration | 11 beats, 673 words, in `SCRIPT.md` (generated from `beat_sheet.json` by `make_sheet.py`, which asserts every spoken figure against `evidence.json` and the length budget). Kokoro `am_onyx`. Audio 203.6 s after padding. |
| Evidence demo | `demo/dropout_demo.py` (NumPy; 1 → 100 → 100 → 1 ReLU network, Adam, 10,000 full-batch steps, inverted dropout) writes `demo/evidence.json` and `demo/RUN-LOG.txt`. 60 training runs: 6 dropout rates × 10 datasets. |
| Remotion bookends | B00 `ClaudeComposerAsk` (cold open), B01 `BrutalistHesitantWriter` (summary), BVDT `ClaudeVerdictArtifact` (recap), BHTF `ClaudeComposerAsk` (Your Turn), BOUT `ClaudeTitleOutro`. |
| `B02_TooBig` | A drawn network beside 20 noisy points and its overfit curve: training 0.0063, test 0.58. |
| `B03_CoinFlips` | Six recorded masks switch a different half of the neurons off each step. |
| `B04_Bookkeeping` | Typeset out = m·h/(1 − p); h = 0.8, p = ½ → 1.6 or 0; running mean of 200,000 draws → 0.8002. |
| `B05_WithDropout` | The two fits side by side (test 0.58 vs 0.083), then ten paired results: median 0.106 → 0.069, 7 of 10 wins. |
| `B06_ManyNetworks` | 2²⁰⁰ ≈ 10⁶⁰ thinned networks; five of them, their average of 1,000, and the full network 0.033 from that average (one thinned network: 0.14). |
| `B07_HowMuch` | Median train and test error across dropout rates 0–0.9; flat near 0.07 from 0.1 to 0.7; p = 0.9 underfits at 0.147. |
| Master | `exports/landscape/claude-liam-dropout.mp4`; 11/11 slots filled (6 Manim, 5 Remotion). |

## Results

| Measure | Value |
|---|---|
| Build chain | `./art run` exit 0 · `./art final` exit 0 (fourth 4K run) |
| GATE V | 22 frames · BLOCKER 0 · MAJOR 0 |
| GATE T | PASS · 11 beats · 0 FAILs; one advisory: §8.10 BVDT narration recites the card (0.94) |
| Bookend check | PASS |
| Strip check (label corner + full bottom band) | PASS · 102 frames sampled every 2.0 s · 0 hits in both regions |
| Master check | PASS · 3840×2160 · 24 fps · yuv420p · h264 · 203.6 s |
| Loudness | PASS · −24.73 LUFS integrated · −2.87 dBTP true peak |
| Word clock | `align.py` aligned 11/11 beats, 0 fallbacks |
| Length | 3:24 |

## Problems found by running it

1. **The first training setup showed no benefit** — at 3,000 steps the plain network had not memorized its points, and dropout tied (0.0718 vs 0.0720, 5 of 10). The film uses training to convergence and reports the losses as well as the wins.
1. **The thinned-network demo was wrong** — it drew a fresh mask for every input point, so its curves were jagged and not single networks. Fixed with one shared mask per network; the gap figure moved from 0.036 to 0.033 and B06 was re-recorded.
1. **Measured audio fields were dropped** by re-running `make_sheet.py`; the whole audio pass was re-run, and Kokoro reproduced every duration exactly.
1. **Preview layouts** — B04 labels crowded, B05's ○ ● legend glyphs rendered as missing-glyph boxes (now drawn shapes), two cues ran late.
1. **Verdict lines lengthened before render**, after the Cross-Entropy film's verdict card failed the fill check; BVDT re-recorded.
1. **4K runs** — GATE B flagged labels past the safe edge in B04 and B07 (shortened, axis moved in); GATE T read B06 data dots sliced by the curves drawn over them as a 38 px text run (dots now draw above every curve; verified 44 px at 4K before the final run).

## Evidence

- `FACTCHECK.md` — 17 claims; corrections in #10 (disclosed configuration), #13 (thinned-network gap) and #14 ("always" removed).
- `SOURCES.md` — Srivastava et al. (2014), *JMLR* 15; Hinton et al. (2012), arXiv:1207.0580; Goodfellow et al., *Deep Learning* §7.12; PyTorch `nn.Dropout` documentation; seeds.
- `demo/dropout_demo.py`, `demo/evidence.json`, `demo/RUN-LOG.txt` — Python 3.12.13, NumPy 2.5.5, Windows 11.
- `claude-liam-dropout.verified.json` — status `ready`, sha256 `877749d50f452b5800a77aeecb01960f8ce82bb59957308866a961279113071f`, 203.63 s.
- `CHECKS-REPORT.md`, `TYPECHECK.md`, `BUILD-LOG.md`.
