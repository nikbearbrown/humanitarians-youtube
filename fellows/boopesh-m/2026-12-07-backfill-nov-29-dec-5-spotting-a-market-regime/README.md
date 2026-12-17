# Spotting a Market Regime

**Backfill.**

- **Week covered:** 29 Nov – 5 Dec 2026
- **Built:** 7 Dec 2026, New York time (commit 9a285261 at 8 Dec 01:41 UTC = 7 Dec 20:41 EST); merged to main on 9 Dec, 19:25 EST (10 Dec 00:25 UTC), in [#545](https://github.com/nikbearbrown/humanitarians-youtube/pull/545)

**Boopesh M. · Humanitarians AI Fellow · Brutalist team** · STEM explainer (AI in finance)
Narration: AI voice (Kokoro `am_onyx`) · 16:9 3840×2160 + native 9:16 2160×3840 Short

No video was submitted for 29 Nov – 5 Dec at the time (Boopesh had an interview that week, by his own
account in [his weekly report](../2026-12-05-weekly-report-backfill/README.md)). This folder was made
on 7 Dec 2026 to cover that week; nothing in it was made during 29 Nov – 5 Dec.

**Status: rendered and verified.** The 16:9 runs 2:16.3 and the Short 0:46.2. Both passed `./art final`
(GATE T, then the final frame check). Delivery files are normalized to −14.2 / −14.1 LUFS.

## What it is
Markets seem to switch between calm and stormy stretches. A two-state hidden Markov model (numpy only:
forward–backward plus Baum–Welch) is fitted to a **synthetic market** whose hidden regimes are known,
so we can check what it recovers, how late it notices a switch, and where it fails. The regime-switching
idea goes back to Hamilton (1989); the paper could not be read from the build machine (⚠️ FACTCHECK.md).

## Key numbers (code/results.json; synthetic returns, two 2,520-day series)
| | True | Learned (Baum–Welch, 143 iterations) |
|---|---|---|
| Calm: typical daily move (σ) | 0.80% | 0.81% |
| Stormy: typical daily move (σ) | 1.60% | 1.56% |
| A storm lasts another day | 96% | 95% |
| Stormy drift per day | −0.10% | −0.20% (the miss) |

On the held-out series (602 stormy days, 27 storms): days labelled right **89% in real time**, 94% with
hindsight, 76% for "always calm". Real-time delay into a storm: **median 2 days**, worst 11 (21 storms
caught). Limitation: **5 of the 8 storms of 5 days or less were never flagged in real time.**
Sensitivity (FACTCHECK.md): with stormy days only 1.5× as volatile, the median delay rises to 6 days.
The code was run twice with identical output (`code/determinism.txt`).

## Human and AI work
- **What was set by people:** the topic, paper anchor and backfill label came with the build request
  for this backfill; Boopesh approved the `am_onyx` voice himself in chat on 7 Dec 2026 (recorded in
  `beat_sheet.json → metadata.approvals.voice` by the coordinator, not by Claude).
- **AI tools and what they generated:** Claude Code wrote the simulation, the beat-sheet generator, both
  scene files and this paperwork, and ran every gate; Kokoro `am_onyx` generated the narration;
  Remotion rendered the Claude-composer bookends.
- **Unverified or failed:** Hamilton (1989) not read (⚠️); the narration was not re-listened to by a
  person in this build; the stormy-volatility setting was chosen after one run (FACTCHECK.md, Honest notes).

## Watch and review
| File | Link | Duration | SHA-256 |
|---|---|---|---|
| 16:9 master `landscape/spotting-a-market-regime-master.mp4` (+ `.verified.json`) | not uploaded (the delivery file is on Drive) | 136.33 s | `fad3cd0247b08191067e90c1e325ce917da5541d94c60be11682e50cceed7d3b` |
| 16:9 delivery `landscape/SpottingAMarketRegime_BoopeshM.mp4` (−14.2 LUFS, TP −0.9) | [Google Drive](https://drive.google.com/drive/folders/1mKIvPvL4xBsKymINx9llMyn3K7wppFUd?usp=drive_link) | 136.40 s | `57efd322a08e9a4c8d2d1b65596a2724f01be2419f156fbb6f4faad90a5f2b9a` |
| 9:16 master `vertical/spotting-a-market-regime-short-master.mp4` (+ `.verified.json`) | not uploaded (the delivery file is on Drive) | 46.21 s | `7ebad00e4190bd827218abfda1a536096e28e602fdce4b9360cfc01482a03cdb` |
| 9:16 delivery `vertical/SpottingAMarketRegime_BoopeshM.mp4` (−14.1 LUFS, TP −0.9) | [Google Drive](https://drive.google.com/drive/folders/1mKIvPvL4xBsKymINx9llMyn3K7wppFUd?usp=drive_link) | 46.30 s | `4dbe5ad9b10ecff07589dfdd9bbe5a058765b6d9a40e91bca3bd39fb155fa54e` |

The files live in `/home/user/weekly-submission/`. Delivery files carry the master's video stream unchanged
(stream copy) and a two-pass `loudnorm` audio track (I −14, TP −1, LRA 11, linear requested), AAC 320k, faststart.

## How to rebuild
```bash
export PATH=/opt/brut/bin:$PATH
python3 code/regime_hmm.py              # ~1 s; writes code/results.json + code/run.log
python3 code/make_formula.py; python3 make_sheet.py
# metadata.approvals.voice holds Boopesh's approval of am_onyx (make_sheet.py preserves it, never writes it)
cd /home/user/nikbearbrown/brutalist.art
python3 runtime/scripts/generate_audio_kokoro.py <reel>; python3 <reel>/make_sheet.py   # durations -> props
python3 runtime/scripts/remotion_scenes.py <reel> --only B00   # then B10, B80 (Short: B00)
./art run <reel>; python3 runtime/scripts/type_check.py <reel>
./art final <reel> --height 2160 --out /home/user/weekly-submission/landscape
```
The same steps apply to `<reel>/short` (with `--height 3840`, output to `vertical/`).

Files: `beat_sheet.json`, `scenes.py`, `make_sheet.py`, `code/`, `assets/`, `short/`, FACTCHECK.md,
SHOTLIST.md, PROMPTS.md, PROOF.md, FRICTIONAL.md, BUILD-LOG.md, description.txt.
