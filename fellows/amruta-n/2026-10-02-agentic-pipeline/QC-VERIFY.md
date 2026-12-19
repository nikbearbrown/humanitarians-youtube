# QC-VERIFY — agentic-pipeline-week-3

**This is NOT a `staged.json`.** No staging machinery exists in this repo:
`./art` has no `post` subcommand (re-checked 2026-10-05, 0 matches in `art`), and
`youtube/TOPOST/` + `staged.json` live in the private `brutalist.yt` sibling
(see `docs/PUBLISHING.md`). The values below are direct measurements taken by
Claude with ffprobe, PIL and the toolkit's own Gate V. **A publisher must NOT
treat this file as the handoff contract.**

Verified: 2026-10-05 · master md5 `a7748dc2ebe2cd6aa2679965a8654a3a`
· sha256 `9612982f35a32825770b390aaa728ada623fef45e5367b9d88c21eb12a24c5c2`

| staged.json field | Measured value | How |
|---|---|---|
| `resolution` | **3840x2160** | ffprobe on the master: h264, yuv420p, 24/1 fps |
| `all_beats_4k` | **true** | all 18 beat files (9 `media/` + 9 `clips/`) probed individually = `3840,2160`; **0 exceptions** |
| `markers_clean` | **true** | Gate V on the master (`final_frame_check.py <reel> --mp4 <master>`): **0 BLOCKER / 0 MAJOR** (18 frames). Plus full-res frames at t=90s and t=178s compared by eye against the slate at the same timestamps: the slate shows the timecode (`00:01:30.000`, `00:02:58.000`) top-right and the beat label (`B04 REMOTION VIDEO 85.5s +29.1s`, `BOUT REMOTION VIDEO 174.4s +10.8s`) bottom-left; the master shows neither. (A dark-pixel crop metric was tried first and is **not** used as evidence: the markers are mid-grey and fell above its threshold, so it read the slate as clean too) |
| `gate_t` | **n/a — gate absent** | `TYPECHECK.md` is SKILL.md prose only; not wired into `run.sh` or `compile.py` |
| `status` | **rendered, NOT staged** | no staging path exists here |

## Master

- Path: `<toolkit>/renders/agentic-pipeline-week-3.mp4`
- Copy: `<this folder>/agentic-pipeline-week-3.mp4` (md5 identical, verified after copy)
- 185.13s (3:05) · h264 · yuv420p · 24fps · AAC stereo 48kHz · 10,277,702 bytes
- 9/9 beats filled, 0 slates, all REMOTION
- `renders/agentic-pipeline-week-3.verified.json`: `status: ready`, sha256 matches
  the hash above, `input_sha256` for all 18 inputs

## Caveats

1. **Outro is `@HumanitariansAI`** (seen on the master frame at t=178s). BOUT uses
   `HaiTitleOutro` rather than the sheet's original `ClaudeTitleOutro` (which
   hardcodes `@NikBearBrown`). Author approved 2026-10-05. `./art final` logs a
   non-blocking `SKIN LINT: ... OUTRO LAW wants ClaudeTitleOutro` — that lint
   conflicts with `OUTRO-LOCK.md` §Scope. Expected; not a defect.
2. **Draft Gate V: 18/18 `edge-bleed` BLOCKERs.** False positive (the review cut's
   burned-in markers). They masked **4 real MAJORs** (B05 low-contrast, BVDT
   underfill), found on marker-free frames from `media/`, fixed with author
   approval. See `FACTCHECK.md` §Copy changes. Sequence: 4 → 0.
3. **`./art final` logs `drawtext: yes`** on the master anyway; markers were
   verified on frames (see `markers_clean`), not by trusting that line.
4. **Windows `charmap` bug:** `./art final` run with `PYTHONUTF8=1`. Toolkit not modified.
5. **Kokoro model** read from `Downloads/brutalist.art-main/brutalist.art-main/runtime/models/kokoro/`
   via `KOKORO_MODEL`/`KOKORO_VOICES`; this toolkit copy has none.
6. **Motion histogram advisory** (non-blocking): remotion 9/9 beats (100%), over
   MOTION.md's ~40% cap. Same profile as weeks 1–2.
7. **FACTCHECK.md pending author sign-off.** Claims checked against commit
   `fa32b3c` (`extract/extract_signals.py`); extractor not executed (needs Groq key
   + network). B04's 70 / 20 confidence figures are author-attested.
8. **Not uploaded.** Nothing was sent anywhere.
