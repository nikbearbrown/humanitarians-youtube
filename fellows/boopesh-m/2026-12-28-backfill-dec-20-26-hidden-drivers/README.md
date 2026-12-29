# Can AI Find a Market's Hidden Drivers?

**Backfill.**

- **Week covered:** 20–26 Dec 2026 (week 11)
- **Built:** 28 Dec 2026, New York time

No video was made during 20–26 Dec (Christmas week, by Boopesh's account); this folder was made on 28 Dec 2026 to
cover that week. Nothing in it was made during 20–26 Dec.

**Boopesh M. · Humanitarians AI Fellow · Brutalist team** · weekly STEM explainer (AI in finance)
Narration: AI voice (Kokoro `am_onyx`) · 16:9 3840×2160 + native 9:16 2160×3840 Short

**Status:** rendered and verified (evening of 28 Dec 2026, New York time); re-rendered on the evening of 28 Dec 2026 (New York time; 29 Dec UTC) with the build date removed from the video at Boopesh's request (see BUILD-LOG.md). The 16:9 runs 2:17.1 and the Short 0:46.6. Both passed `./art final` (GATE T, then the final frame check). Delivery files are normalised to −14.2 LUFS (16:9 and Short), true peak −1.5 dBTP (16:9 and Short).

## What it is
Stock returns move together because a few hidden forces push many stocks at once. In a **synthetic market** of 50
stocks driven by three hidden drivers I chose (the whole market, a sector, interest rates) plus each stock's own
noise, principal component analysis (PCA), an unsupervised method that sees only the returns, is fitted on the
first five years and checked on the last five against the truth. It finds the strong drivers (correlation 0.97
with the market, 0.92 with the sector) and only partly the weakest (0.71 with rates), and hedging a one-sector
portfolio with its three components cuts risk by 67%, against 40% with the market alone, about as much as a hedge
built from the true drivers (66%). Limits: PCA overstates the share it explains (40% vs a true 35%), with twice
the noise the rates driver is lost (0.08), components after the third are noise, and PCA cannot name what it
finds. The ideas come from Connor & Korajczyk (1986) and Avellaneda & Lee (2010); neither paper could be read from
the build machine (⚠️ in FACTCHECK.md).

## Key numbers (`code/results.json`, synthetic market, seed 20261228, 5 years learn + 5 years test)
| What | Number |
|---|---|
| Market | 50 stocks; drivers with sd 1.0 / 0.7 / 0.5% a day; own noise sd 1.0–2.0% a day; 2,520 days |
| Share of movement explained by the top 3 components (learning years) | **40%** (39.6%); true share 35% (35.2%); test years 39.1%; components 4–10 about 2% each |
| Correlation of each component with its true driver (test years) | market **0.97** · sector **0.92** · rates **0.71** |
| Re-learned on the test years (similarity of loadings) | 1.00 · 0.99 · 0.94, then 0.52 for component 4 |
| 10-stock, one-sector portfolio, daily risk on the test years | unhedged 1.13% · market only 0.68% (**−40%**) · 3 components 0.38% (**−67%**) · true drivers 0.38% (−66%) |
| 200 more markets | each component matched its own driver in 200/200 (median 0.98 / 0.93 / 0.77); components beat the market-only hedge in 200/200 (mean −69% vs −42%); top-3 share above the true share in 200/200 |
| Twice the noise (same seed) | correlations 0.91 / 0.75 / **0.08** (rates lost); median over 200 markets 0.92 / 0.76 / 0.25 |
| Learning from only 21 days (B80 answer) | rates 0.15 here, median 0.32 over 200 markets; market still 0.97 |

The experiment was run twice with byte-identical output (`code/determinism.txt`).

## Watch and review
| File | Link | Duration | SHA-256 |
|---|---|---|---|
| 16:9 master `landscape/can-ai-find-hidden-drivers-master.mp4` (+ `.verified.json`) | not uploaded | 137.00 s | `0f3f442b5b6aa89cdd44a58470d4e6b569476907b5f5fefae868fa8c1dfd852a` |
| 16:9 delivery `landscape/HiddenDrivers_BoopeshM.mp4` (−14.2 LUFS, TP −1.5) | to be added when uploaded | 137.10 s | `51c4015c9128d3b4e6b0237c4091961146934d1f70d4f7bb576631ff9588661c` |
| 9:16 master `vertical/can-ai-find-hidden-drivers-short-master.mp4` (+ `.verified.json`) | not uploaded | 46.54 s | `84ca8ed156f86a22ed20dbd2615e813a5d629f33f903b4db8d7c541a51e1fe50` |
| 9:16 delivery `vertical/HiddenDrivers_BoopeshM.mp4` (−14.2 LUFS, TP −1.5) | to be added when uploaded | 46.60 s | `a5a19c0858092482f770cbf2a759312ab18fddbd306d99e29308c0475d467d21` |

The files live in `/home/user/weekly-submission/`. Delivery files carry the master's video stream unchanged
(stream copy) and a two-pass `loudnorm` audio track (I −14, LRA 11, true-peak target −1.5 so the measured
peak stays under −1.0 after AAC encoding), AAC 320k 48 kHz, faststart. The description is copied to
`/home/user/weekly-submission/HiddenDrivers-description.txt`.

## Human and AI work
- **Boopesh:** approved the narrator voice (Kokoro `am_onyx`) on 28 Dec 2026 (recorded by the coordinator); the
  "no video during Christmas week" account is his.
- **Claude (Claude Code):** designed the synthetic market, wrote the experiment, beat-sheet generator, scenes,
  narration script and paperwork, and ran the gates and renders (28 Dec 2026).
- **Unverified:** nobody has listened to the narration; Boopesh has not reviewed the claims; the two papers were
  not read. See FACTCHECK.md and BUILD-LOG.md.

## How to rebuild
```bash
export PATH=/opt/brut/bin:$PATH
python3 code/hidden_drivers.py              # ~7 s; writes code/results.json + code/run.log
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
