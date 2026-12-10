# QC-VERIFY — agentic-pipeline-week-2

**This is NOT a `staged.json`.** No staging machinery exists in this repo:
`./art` has no `post` subcommand (re-checked 2026-09-25, 0 matches in `art`), and
`youtube/TOPOST/` + `staged.json` live in the private `brutalist.yt` sibling
(see `docs/PUBLISHING.md`). The values below are direct measurements taken by
Claude with ffprobe, PIL and the toolkit's own Gate V. **A publisher must NOT
treat this file as the handoff contract.**

Verified: 2026-09-25 · master md5 `0846b5b1be6bd3eae61e515cbb893007`
· sha256 `c4438b3d8723a9dedd66dd11c1fa4a52ef5ecf17ed5313f4703dff2dca72c0a2`

| staged.json field | Measured value | How |
|---|---|---|
| `resolution` | **3840x2160** | ffprobe on the master: h264, yuv420p, 24/1 fps |
| `all_beats_4k` | **true** | all 18 beat files (9 `media/` + 9 `clips/`) probed individually = `3840,2160`; **0 exceptions** |
| `markers_clean` | **true** | Gate V on the master: **0 BLOCKER / 0 MAJOR** (18 frames). Plus full-res corner crops at t=10/75/158s: top-right timecode region (1100×280 at x=2740) and bottom-left label region (1100×280 at y=1880). Master reads 0.00–0.90% dark in every crop except t=158 top-right (10.91%). All non-zero readings were inspected visually and are **reel content**: BOUT's title "to Stop.", the code pane's `PYTHON` tab, B04's `sparkLine` "The code speaks." The same crops on the slate read 8.9–20.9% dark and visibly contain the timecode (`00:02:38.000` at t=158), which proves the crop coordinates do catch markers |
| `gate_t` | **n/a — gate absent** | `TYPECHECK.md` is SKILL.md prose only; not wired into `run.sh` or `compile.py` |
| `status` | **rendered, NOT staged** | no staging path exists here |

## Master

- Path: `<toolkit>/renders/agentic-pipeline-week-2.mp4`
- Copy: `<this folder>/agentic-pipeline-week-2.mp4` (md5 identical, verified after copy)
- 163.58s (2:44) · h264 · yuv420p · 24fps · AAC stereo 48kHz · 8,695,930 bytes
- 9/9 beats filled, 0 slates, all REMOTION
- `renders/agentic-pipeline-week-2.verified.json`: `status: ready`, sha256 matches
  the hash above, `input_sha256` for all 18 inputs

## Caveats

1. **Outro is `@HumanitariansAI`.** BOUT uses `HaiTitleOutro` rather than
   the sheet's original `ClaudeTitleOutro` (which hardcodes `@NikBearBrown`). Author
   approved. `./art final` logs a non-blocking `SKIN LINT: palette=claude but the
   outro is 'HaiTitleOutro' — OUTRO LAW wants ClaudeTitleOutro`. That lint predates
   `HaiTitleOutro` and conflicts with `OUTRO-LOCK.md` §Scope, which bars non-claude-liam
   channels from `ClaudeTitleOutro`. Expected; not a defect.
2. **Draft Gate V: 18/18 `edge-bleed` BLOCKERs.** False positive (the review
   cut's burned-in markers). They masked **4 real MAJORs** (B05 low-contrast,
   BVDT underfill), found by testing marker-free frames from `media/`, then fixed
   with author approval. See `FACTCHECK.md` §Copy changes. Sequence: 4 → 2 → 0.
3. **`./art final` logs `drawtext: yes`** on the master anyway; markers were
   verified by cropping (see `markers_clean`), not by trusting that line.
4. **Windows `charmap` bug:** `./art final` run with `PYTHONUTF8=1` (unpatched
   `read_text()` in `build_safety.py`). Toolkit not modified.
5. **Kokoro model** read from `Downloads/brutalist.art-main/brutalist.art-main/runtime/models/kokoro/`
   via `KOKORO_MODEL`/`KOKORO_VOICES`; this toolkit copy has none.
6. **Motion histogram advisory** (non-blocking): remotion 9/9 beats (100%),
   over MOTION.md's ~40% cap. Same profile as week 1 and the predecessor series.
7. **FACTCHECK.md pending author sign-off.** Decision logic verified by executing
   `research_agent_v2.py`'s real node functions (langgraph/feedparser stubbed,
   fixture feeds, no network). B04's live-run counts are author-attested.
8. **Not uploaded.** Nothing was sent anywhere.
