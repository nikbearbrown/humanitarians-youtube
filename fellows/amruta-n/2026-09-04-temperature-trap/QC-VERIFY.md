# QC-VERIFY — temperature-trap

**This is NOT a `staged.json`.** No staging machinery exists in this repo
(`./art post`, `youtube/TOPOST/` and the `staged.json` writer live in the private
`brutalist.yt` sibling — see `docs/PUBLISHING.md`). `./art` has no `post`
subcommand, there is no `youtube/` directory, and `TOPOST` / `staged.json` appear
in this toolkit only as prose in `RENDER-4K-AND-UPLOAD.md`, `RENDER-TARGETS.md`
and `docs/PUBLISHING.md` — never as code. The values below are direct
measurements taken by Claude with ffprobe and the toolkit's own Gate V, recorded
here because the real QC record could not be produced. A publisher must NOT treat
this file as the handoff contract.

Verified: 2026-09-18 · master md5 `3c028751f1fa46a326df78e744d9ae9b`
· sha256 `aaf0df8ec93c148958a97d2396e82d9d4f8fceab44919eb91bb042e05a837840`

| staged.json field | Measured value | How |
|---|---|---|
| `resolution` | **3840x2160** | ffprobe on the master |
| `all_beats_4k` | **true** | all 16 beat files (8 `media/` + 8 `clips/`) probed = 3840x2160; 0 exceptions |
| `markers_clean` | **true** | Gate V 0 BLOCKER / 0 MAJOR on the master, plus full-res corner crops at t=9s / 60s / 120s: timecode band (top-right) and beat-label band (bottom-left) empty in all six. The same crops against the slate show `00:00:09.000` and `B00 REMOTION VIDEO 0.0s +17.1s`, confirming the crop coordinates do catch markers when present |
| `gate_t` | **n/a — gate absent** | `TYPECHECK.md` appears only in SKILL.md prose; not wired into `run.sh` or `compile.py`. Never ran, so cannot be "pass" |
| `status` | **rendered, NOT staged** | no staging path exists here |

## Master

- Path: `<toolkit>/renders/temperature-trap.mp4`
- Copy: `<this folder>/temperature-trap.mp4` (md5 identical, verified after copy)
- 128.25s (2:08) · h264 · yuv420p · 24fps · 6,862,640 bytes
- Audio: AAC stereo 48kHz · per-beat timeline, source audio preserved
- 8/8 beats filled, 0 slates, all REMOTION
- `renders/temperature-trap.verified.json` records `status: ready` plus input
  sha256s for all 8 `media/` beats and all 8 `mp3/` narration files

## Notes on this build

1. **GATE F blocked the first `./art run`.** This reel had no paperwork set.
   `FACTCHECK.md`, `SHOTLIST.md` and `PROMPTS.md` were written this session to
   satisfy it honestly. No bypass was used; there is no `ART_FACTS` escape hatch
   on the final path anyway (`compile.py:458` calls `require_paperwork()`
   unconditionally).
2. **No content change was needed.** B03 is a `ClaudeCodeBeat` whose `code` prop
   is 12/12 comment lines — the same shape that produced a blocking
   `low-contrast` MAJOR on `bias-in-the-data`. It was predicted to fail here too.
   **That prediction was wrong.** Running `final_frame_check.py` directly against
   marker-free B03 frames returned 0 BLOCKER / 0 MAJOR before the final was
   attempted, and the master confirmed it. The gate measures aggregate
   ink/background luminance across the frame, not the ratio of comment lines;
   this beat's denser text plus the dark `sparkLine` ("Confidence, erased.")
   clear the 0.30 threshold that `bias-in-the-data` sat exactly on. **Comment
   ratio alone does not predict this gate — measure it.**
3. **A draft's `MAJOR=0` is not evidence of anything.** Gate V keeps only the
   worst defect per frame, so the review cut's `edge-bleed` BLOCKERs mask any
   MAJOR underneath. Low-contrast can only be judged on marker-free frames or on
   the clean master.
4. **Gate V on the draft reported 16/16 `edge-bleed` BLOCKERs** — all one
   signature, the review cut's own burned-in corner markers. The clean master
   returns 0/0.
5. **`./art final` logs `drawtext: yes` on the master anyway.** Markers were
   verified by cropping the corners at full resolution, not by trusting that line.
6. **`./art final` was run with `PYTHONUTF8=1`**, required on this Windows machine
   because `require_paperwork()` in `runtime/scripts/build_safety.py:213` reads
   `FACTCHECK.md` without an explicit encoding and cp1252 cannot decode the ⚠️
   glyph the format prescribes.
7. **Motion histogram advisory** (non-blocking): `remotion` carries 8/8 beats
   (100%), over the ~40% single-language cap in `MOTION.md`.

## Open items for the author

8. **`FACTCHECK.md` is pending sign-off.** 19 rows: 13 ✅ / 1 ⚠️ / 5 📝. The
   mechanism (rows 8–12) is correct in every particular, including `logit / T`
   before softmax and the `~` that elides the normaliser.
9. **Row 14 is the one that matters, and it is against the reel's thesis.**
   "Temperature buys diversity by spending accuracy" is stated as a flat law, but
   [Renze & Guven, EMNLP Findings 2024](https://aclanthology.org/2024.findings-emnlp.432/)
   tested 0.0→1.6 and concluded changes from **0.0 to 1.0 have no statistically
   significant impact** on problem-solving performance, across multiple LLMs,
   prompting techniques and problem domains. The trade is real above ~1.0 and for
   open-ended prose, but BHTF tells the viewer to compare low/medium/high — and in
   the 0–1 range the published answer is "no significant difference." Scoping the
   claim ("past about 1.0, and for open-ended prose") fixes it without weakening
   the teach. **Shipped unchanged.**
10. **BVDT's "no setting gives you surprise without risk"** is true of temperature
    specifically; top-k and nucleus sampling exist to partly decouple diversity
    from tail risk. Out of scope for 2:08, but "no setting" is narrower than it
    sounds.
11. **"For facts, keep it low"** is safer as "low, not zero" — temperature 0 has
    its own degeneration/repetition failure mode, which B03's own annotation
    already concedes ([Holtzman et al., 2019](https://arxiv.org/pdf/1904.09751)).
12. **`metadata.date` is 2026-09-11**, 8 days ahead of the 2026-09-03 build stamp.
    Both now in the past; the series should pick one convention.
13. **Sibling reels** `embeddings-lie` and `rag-silent-failure` still have no
    paperwork set and will block on GATE F next time they are run.
14. **Not uploaded.** Nothing was sent anywhere.
