# The 1/N Surprise

**Week covered:** 6–12 Dec 2026
**Built:** started 7 Dec 2026 (code, script, narration), finished 12 Dec 2026 (renders; Saturday evening, New York time, which is 13 Dec in UTC), within the week; merged to main on 17 Dec

**Boopesh M. · Humanitarians AI Fellow · Brutalist team** · weekly STEM explainer (AI in finance)
Narration: AI voice (Kokoro `am_onyx`) · 16:9 3840×2160 + native 9:16 2160×3840 Short

**Status:** rendered and verified. The 16:9 runs 2:21.2 and the Short 0:50.8. Both passed `./art final` (GATE T,
then the final frame check). Delivery files are normalised to −14.1 LUFS (true peak −0.9 dBTP).

## What it is
Why does a portfolio optimiser that learns from data often lose to splitting money equally (1/N)? In a
**synthetic market** of ten assets whose true numbers we set, an optimiser that estimates its weights from five
years of history gets each average return wrong by about 7 points a year, while neighbouring assets differ by 1.
It chases that noise: in one typical history it buys the worst asset. Scored on new months, it lands below the
equal split. One idea: **estimation error eats the optimiser's edge.** DeMiguel, Garlappi & Uppal (RFS 2009)
found the same on real data.

## Key numbers (`code/results.json`, synthetic market, seed 20261207, 1,000 histories per window)
| What | Number |
|---|---|
| Market | 10 assets, true average excess return 1%…10% a year, risk 20% a year each, correlation 0.5 |
| Sharpe ratio per year (scored with the true parameters) | knows the truth **0.74** · equal split **0.37** · optimiser, 5 years of data **0.32** (average; median 0.34) |
| Optimiser beats the equal split (5 years) | **44.5%** of 1,000 histories |
| Error of each 5-year estimate | **7.12** points a year on average (rms 8.91; true gap between neighbours 1 point) |
| One typical (median) history | asset 1 (true 1%) estimated at 19.9%; optimiser puts **+52%** in it (true best mix −80%) |
| Years of data to win 9 times out of 10 | **20 years** (90.4% at 240 months); differences halved: **110 years** (87.3% at 100 years) |
| Paper (read) | 14 models × 7 datasets, none consistently better than 1/N; ~3,000 months for 25 assets (250 years); Proposition 1 re-run in code: 3,239 months (6,470 for 50 assets) |

The experiment was run twice on 7 Dec and twice more on 13 Dec with byte-identical output (`code/determinism.txt`).

## Watch and review
| File | Link | Duration | SHA-256 |
|---|---|---|---|
| 16:9 master `landscape/the-1-n-surprise-master.mp4` (+ `.verified.json`) | not uploaded (the delivery file is on Drive) | 141.21 s | `33059337f51862e003a825ae1839a60a8b2098ac4fb7a1888de4367d459ed53c` |
| 16:9 delivery `landscape/OneOverNSurprise_BoopeshM.mp4` (−14.1 LUFS, TP −0.9) | [Google Drive](https://drive.google.com/drive/folders/11uNTIk1KKBiw-IGqpryv9zaK5no-R2Lg?usp=drive_link) | 141.30 s | `4c34a1b7ec33e852eba9994efd0ca89e33d101824334c40b4d0f13dbc4b0840c` |
| 9:16 master `vertical/the-1-n-surprise-short-master.mp4` (+ `.verified.json`) | not uploaded (the delivery file is on Drive) | 50.75 s | `ca532e85e00ed84817308e01672a42ad6f3958aa72f74c0d2a5935b5d1c6a1eb` |
| 9:16 delivery `vertical/OneOverNSurprise_BoopeshM.mp4` (−14.1 LUFS, TP −0.9) | [Google Drive](https://drive.google.com/drive/folders/11uNTIk1KKBiw-IGqpryv9zaK5no-R2Lg?usp=drive_link) | 50.80 s | `230b0d949e3507c3e4a8b84d390768d02a3ea386d3e06297d29548027d793154` |

The files live in `/home/user/weekly-submission/`. Delivery files carry the master's video stream unchanged
(stream copy, identical stream MD5) and a two-pass `loudnorm` audio track (I −14, TP −1, LRA 11), AAC 320k, faststart.

## Human and AI work
- **Boopesh:** approved the narrator voice (Kokoro `am_onyx`) in chat on 7 Dec; on 13 Dec set the week covered to 6–12 Dec (relayed by the coordinator).
- **Claude (Claude Code):** designed the synthetic market, wrote the experiment, beat-sheet generator, scenes,
  narration script and paperwork (7 Dec), and finished the renders (13 Dec).
- **Unverified:** nobody has listened to the narration; Boopesh has not reviewed the claims. See FACTCHECK.md.

## How to rebuild
```bash
export PATH=/opt/brut/bin:$PATH
python3 code/one_over_n.py                  # ~15 s; writes code/results.json + code/run.log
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
