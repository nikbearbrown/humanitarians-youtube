# QC-VERIFY — accuracy-paradox

**This is NOT a `staged.json`.** No staging machinery exists in this toolkit:
`./art` has no `post` subcommand (re-checked 2026-09-25, 0 matches in `art`), and
`youtube/TOPOST/` + `staged.json` live in the private `brutalist.yt` sibling
(see `docs/PUBLISHING.md`). The values below are direct measurements taken by
Claude with ffprobe, PIL and the toolkit's own Gate V. **A publisher must NOT
treat this file as the handoff contract.**

Verified: 2026-09-25 · master md5 `ff45a3420b53491b98fe32bc76323f0f`
· sha256 `cfa8e625988391a9edade19d4b43919fb8d6df6e9a2f1e63e1bc0acf1130bfd2`

| staged.json field | Measured value | How |
|---|---|---|
| `resolution` | **3840x2160** | ffprobe on the master: h264, yuv420p, 24/1 fps |
| `all_beats_4k` | **true** | all 16 beat files (8 `media/` + 8 `clips/`) probed individually = `3840,2160`; **0 exceptions** |
| `markers_clean` | **true** | Gate V on the master: **0 BLOCKER / 0 MAJOR** (16 frames). Plus full-res corner crops at t=9/60/128s: top-right timecode region (1100×280 at x=2740) and bottom-left label region (1100×280 at y=1880). Master reads 0.00% top-right at t=9/60 and 0.00% bottom-left at t=128. The remaining readings were inspected visually and are **reel content**: 0.40% bottom-left at t=9/60 is a thin terracotta rule in the `ClaudeComposerAsk` layout; 6.92% top-right at t=128 is BOUT's title ("…Be a"). The same crops on the slate read 8.9–20.4% dark, which proves the crop coordinates catch markers when present |
| `gate_t` | **n/a — gate absent** | `scripts/type_check.py` / `TYPECHECK.md` appear only in `skills/make/ai-explainer/SKILL.md:781` prose; not wired into `run.sh` or the `art final` pre-flight |
| `status` | **rendered, NOT staged** | no staging path exists here |

## Master

- Path: `<toolkit>/renders/accuracy-paradox.mp4`
- Copy: `<this folder>/accuracy-paradox.mp4` (md5 identical, verified after copy)
- 133.25s (2:13) · h264 · yuv420p · 24fps · AAC stereo 48kHz · 7,296,151 bytes
- 8/8 beats filled, 0 slates, all REMOTION
- `renders/accuracy-paradox.verified.json`: `status: ready`, sha256 matches the hash above

## Caveats

1. **Outro is `@HumanitariansAI`.** BOUT uses `HaiTitleOutro` rather than
   the sheet's `ClaudeTitleOutro` (which hardcodes `@NikBearBrown`), same as sibling
   `data-leakage`. `./art final` logs a non-blocking `SKIN LINT: … OUTRO LAW wants
   ClaudeTitleOutro`; that lint conflicts with `OUTRO-LOCK.md` §Scope. Expected.
2. **Draft Gate V: 16/16 `edge-bleed` BLOCKERs.** False positive (the review
   cut's burned-in markers). They masked **2 real MAJORs** (BVDT underfill 45–46%),
   found by testing marker-free frames from `media/`, then fixed with author
   approval. See `FACTCHECK.md` §Copy changes. Sequence: 2 → 0.
3. **`./art final` logs `drawtext: yes`** on the master anyway; markers were
   verified by cropping (see `markers_clean`), not by trusting that line.
4. **Windows `charmap` bug:** `./art final` run with `PYTHONUTF8=1`. Toolkit not modified.
5. **Kokoro model** read from `Downloads/brutalist.art-main/brutalist.art-main/runtime/models/kokoro/`
   via `KOKORO_MODEL`/`KOKORO_VOICES`; this toolkit copy has none.
6. **Motion histogram advisory** (non-blocking): remotion 8/8 (100%), over MOTION.md's
   ~40% cap. Same profile as every sibling STEM reel.
7. **Built to the series format, not the full ai-explainer doctrine.** The sheet
   follows the shipped STEM series shape (composer body beats, no
   `BrutalistHesitantWriter` Beat 2, no Liam in-for-Bear sign-off). It was rendered
   as authored; nothing was re-authored to the skill's layout.
8. **FACTCHECK.md pending author sign-off.** All numeric claims verified by a seeded
   simulation (N=100k, 1% prevalence).
9. **Not uploaded.** Nothing was sent anywhere.
