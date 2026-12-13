# Catching the Odd Trade

**Backfill.**

- **Week covered:** 22–28 Nov 2026
- **Built:** 7 Dec 2026, New York time (commit 9a285261 at 8 Dec 01:41 UTC = 7 Dec 20:41 EST); merged to main on 9 Dec, 19:25 EST (10 Dec 00:25 UTC), in [#545](https://github.com/nikbearbrown/humanitarians-youtube/pull/545)

**Boopesh M. · Humanitarians AI Fellow · Brutalist team** · STEM explainer (AI in finance)
Narration: AI voice (Kokoro `am_onyx`) · 16:9 3840×2160 + native 9:16 2160×3840 Short

No video was submitted for 22–28 Nov at the time (Boopesh had an interview that week, by his own account).
This film was made on 7 Dec 2026 to cover that week and is labelled as a backfill everywhere it is described.

**Status:** rendered and verified. The 16:9 runs 2:13.0 and the Short 0:47.1. Both passed `./art final` (GATE T, then the final frame check). Delivery files are normalised to −14.1 LUFS.

## What it is
Anomaly detection with an **Isolation Forest**. Cut the data at random: pick a column and a random point between
its lowest and highest value, keep the side with your trade, and repeat. An odd trade ends up alone after a few
cuts; an ordinary one takes many. A forest of 100 random trees averages the cuts (the path length), and the
shortest paths are flagged. All on **2,000 synthetic trades** with 20 planted odd ones. One honest limitation:
it finds what looks *different*, not what is *wrong*.

## Key numbers (`code/results.json`, synthetic trades, seed 20261128)
| What | Number |
|---|---|
| Trades | 2,000: 1,960 everyday, 20 legitimate block trades, 20 planted odd (16 off the cloud, 4 quiet) |
| One random tree (B30) | planted off-price trade alone after **7** cuts; a trade from the middle after **14** (1,000 trees: 3.8 vs 16.1) |
| Forest average path length | planted off-cloud **4.7** · block trades 6.0 · everyday **13.2** (c(256) = 10.24) |
| Flag the 20 shortest | **14** of 20 planted caught, **6** false alarms (4 block, 2 everyday) |
| Flag the 40 shortest | all **16** off-cloud caught, **24** false alarms, **19** of them block trades |
| The 4 quiet planted trades | ranks 483, 1,372, 1,629, 1,841 of 2,000: never flagged |
| scikit-learn default (s > 0.5) | flags 189: 16 caught, 173 false alarms (not in the film; FACTCHECK) |
| ROC AUC | 0.866 all planted · 0.999 off-cloud only · 0.337 quiet only |

The experiment was run twice with byte-identical output (`code/determinism.txt`).
The paper (Liu, Ting & Zhou, ICDM 2008) could not be read from this machine: ⚠️ in FACTCHECK.md, nothing quoted.

## Watch and review
| File | Link | Duration | SHA-256 |
|---|---|---|---|
| 16:9 master `landscape/catching-the-odd-trade-master.mp4` (+ `.verified.json`) | not uploaded (the delivery file is on Drive) | 133.04 s | `0015b5ef668c107cb6bb8daa9c8943148bcaac760d3e9585d801f01dbcdb45be` |
| 16:9 delivery `landscape/CatchingTheOddTrade_BoopeshM.mp4` (−14.1 LUFS, TP −1.0) | [Google Drive](https://drive.google.com/drive/folders/1mKIvPvL4xBsKymINx9llMyn3K7wppFUd?usp=drive_link) | 133.10 s | `5b69c0f8b4d5c7cc32e144a2d2499eb4b0cb31fab3002eb80a717b6ae8b4f46c` |
| 9:16 master `vertical/catching-the-odd-trade-short-master.mp4` (+ `.verified.json`) | not uploaded (the delivery file is on Drive) | 47.13 s | `a196db6522f31215945ba2a1d68fadc7349dc9387d6d1544c5489ce0a0dc5906` |
| 9:16 delivery `vertical/CatchingTheOddTrade_BoopeshM.mp4` (−14.1 LUFS, TP −0.9) | [Google Drive](https://drive.google.com/drive/folders/1mKIvPvL4xBsKymINx9llMyn3K7wppFUd?usp=drive_link) | 47.20 s | `1c1e9393f9d07d1fb45589f924e3c8297488adfe1f2b267f771f95dafbfb24ac` |

The files live in `/home/user/weekly-submission/`. Delivery files carry the master's video stream unchanged
(stream copy) and a two-pass `loudnorm` audio track (I −14, TP −1, LRA 11), AAC 320k, faststart.

## Human and AI work
- **Boopesh:** approved the narrator voice (Kokoro `am_onyx`) for the backfill videos; the coordinator recorded it.
- **Claude (Claude Code):** designed the synthetic data, wrote the experiment, beat-sheet generator, scenes,
  narration script and paperwork, and ran every gate and render.
- **Unverified:** the paper itself; nobody has listened to the narration in this build. See FACTCHECK.md.

## How to rebuild
```bash
export PATH=/opt/brut/bin:$PATH
python3 code/isolation_forest.py            # ~2 s; writes code/results.json + code/run.log
python3 code/make_formula.py; python3 make_sheet.py
# metadata.approvals.voice holds Boopesh's approval of am_onyx (make_sheet.py keeps it, never writes it)
cd /home/user/nikbearbrown/brutalist.art
python3 runtime/scripts/generate_audio_kokoro.py <reel>; python3 <reel>/make_sheet.py   # durations -> props
python3 runtime/scripts/remotion_scenes.py <reel> --only B00   # then B10, B80 (Short: B00)
./art run <reel>; python3 runtime/scripts/type_check.py <reel>
./art final <reel> --height 2160 --out /home/user/weekly-submission/landscape
```
The same steps apply to `<reel>/short` (with `--height 3840`, output to `vertical/`).

Files: `beat_sheet.json`, `scenes.py`, `make_sheet.py`, `code/`, `assets/`, `short/`, FACTCHECK.md,
SHOTLIST.md, PROMPTS.md, PROOF.md, FRICTIONAL.md, BUILD-LOG.md, description.txt.
