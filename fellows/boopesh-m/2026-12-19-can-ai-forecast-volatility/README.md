# Can AI Forecast Volatility?

**Week covered:** 13–19 Dec 2026
**Built:** 18–19 Dec 2026

**Boopesh M. · Humanitarians AI Fellow · Brutalist team** · weekly STEM explainer (AI in finance)
Narration: AI voice (Kokoro `am_onyx`) · 16:9 3840×2160 + native 9:16 2160×3840 Short

**Status:** rendered and verified. The 16:9 runs 2:22.0 and the Short 0:48.6. Both passed `./art final` (GATE T, then the final frame check). Delivery files are normalised to −14.1 LUFS (16:9) and −14.2 LUFS (Short), true peak −1.0 dBTP.

## What it is
Daily returns are close to unpredictable, but their size clusters: calm follows calm, storms follow storms. In a
**synthetic GARCH(1,1) market** whose true volatility we know for every day, a learned model calls tomorrow's
direction right on 49.6% of test days (a coin flip), while three forecasts of tomorrow's volatility all beat simply
using the long-run average: a 20-day average, a GARCH model fitted by maximum likelihood, and a small learned
model (ridge regression on the last 20 squared returns). GARCH wins by far, which is no surprise in a market built
by GARCH; the learned model does worse than the plain 20-day average on the main market and never beats GARCH in
200 more. One idea: **the size of a move is forecastable; its direction is not.** The ideas come from Engle (1982,
ARCH) and Bollerslev (1986, GARCH); neither paper could be read from the build machine (⚠️ in FACTCHECK.md).

## Key numbers (`code/results.json`, synthetic market, seed 20261218, 10 years train + 10 years test)
| What | Number |
|---|---|
| Market | GARCH(1,1), ω 0.02, α 0.08, β 0.90, normal shocks, zero mean; long-run volatility 1% a day |
| Direction (2,520 test days) | learned logistic 49.6% right; same-as-today 49.2%; always-up 49.3%; fair-coin 95% range 48.0–52.0% |
| Correlation with the next day | returns −0.02 (all 20 lags within ±0.03); size of the move 0.15 (lags 1–20: 0.09–0.16) |
| GARCH fit (training years) | ω 0.0175, α 0.092, β 0.889 |
| Error vs the true volatility, cut vs the long-run average | 20-day average **54%** · GARCH **89%** · learned ridge **35%** |
| Stormiest 10% of test days (mean abs. error) | GARCH 0.017 · ridge 0.273 points of volatility |
| 200 more markets (10 training years) | mean cut 60.0% / 91.3% / 61.9%; ridge beats the 20-day average in **127**, beats GARCH in **0** |
| Same, 40 training years (B80 answer) | ridge 73.7%, GARCH 95.5%; ridge beats GARCH in 0 of 200 |
| Same, 2 training years | ridge 28.5%, GARCH 76.8% |
| Scored against actual squared returns (MSE) | cuts only 4.8% / 6.6% / 4.4% |

The experiment was run twice with byte-identical output (`code/determinism.txt`).

## Watch and review
| File | Link | Duration | SHA-256 |
|---|---|---|---|
| 16:9 master `landscape/can-ai-forecast-volatility-master.mp4` (+ `.verified.json`) | not uploaded | 141.92 s | `51f14cd26c98914dc92f66847a5d3daa2324bae00bf6d167a055b413662ed38d` |
| 16:9 delivery `landscape/CanAIForecastVolatility_BoopeshM.mp4` (−14.1 LUFS, TP −1.0) | [Google Drive folder](https://drive.google.com/drive/folders/1mVKazJtelZKoM8ldQZhM9TWd-KUIoVHf?usp=drive_link) (link given by Boopesh on 28 Dec) | 142.00 s | `cabfb8b61be52423bbab3263e8786625ff87e9587e0335d182f70ba5cc3be202` |
| 9:16 master `vertical/can-ai-forecast-volatility-short-master.mp4` (+ `.verified.json`) | not uploaded | 48.54 s | `676f96975b7bae44be256edb02322a0fdf2e7c7c51df470170d0c431d81d6420` |
| 9:16 delivery `vertical/CanAIForecastVolatility_BoopeshM.mp4` (−14.2 LUFS, TP −1.0) | [Google Drive folder](https://drive.google.com/drive/folders/1mVKazJtelZKoM8ldQZhM9TWd-KUIoVHf?usp=drive_link) (link given by Boopesh on 28 Dec) | 48.60 s | `f4c4781da6acfb1f382d17ff71f196124ca72aaa854f5e80a66e29ab431f3d03` |

The files live in `/home/user/weekly-submission/`. Delivery files carry the master's video stream unchanged
(stream copy, identical stream MD5) and a two-pass `loudnorm` audio track (I −14, TP −1, LRA 11), AAC 320k, faststart.

## Human and AI work
- **Boopesh:** approved the narrator voice (Kokoro `am_onyx`) in chat on 18 Dec (recorded by the coordinator).
- **Claude (Claude Code):** designed the synthetic market, wrote the experiment, beat-sheet generator, scenes,
  narration script and paperwork, and ran the gates and renders (18–19 Dec).
- **Unverified:** nobody has listened to the narration; Boopesh has not reviewed the claims; the two papers were
  not read. See FACTCHECK.md.

## How to rebuild
```bash
export PATH=/opt/brut/bin:$PATH
python3 code/volatility.py                  # ~40 s; writes code/results.json + code/run.log
python3 code/make_formula.py; python3 make_sheet.py
# metadata.approvals.voice holds Boopesh's approval of am_onyx (make_sheet.py keeps it, never writes it)
cd /home/user/nikbearbrown/brutalist.art
python3 runtime/scripts/generate_audio_kokoro.py <reel>; python3 <reel>/make_sheet.py   # durations -> props
python3 runtime/scripts/remotion_scenes.py <reel> --only B00   # then B10, B80 (Short: B00)
./art run <reel> --height 1080; python3 runtime/scripts/type_check.py <reel>
./art final <reel> --height 2160 --out /home/user/weekly-submission/landscape
```
The same steps apply to `<reel>/short` (`--height 1920` for the review cut, `--height 3840` for the final, output to
`vertical/`).

Files: `beat_sheet.json`, `scenes.py`, `make_sheet.py`, `code/`, `assets/`, `short/`, FACTCHECK.md, SHOTLIST.md,
PROMPTS.md, PROOF.md, FRICTIONAL.md, BUILD-LOG.md, description.txt.
