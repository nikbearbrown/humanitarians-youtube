# QC-VERIFY — runway-risk-scorer-week-5

**This is NOT a `staged.json`.** No staging machinery exists in this repo
(`./art post`, `youtube/TOPOST/` and the `staged.json` writer live in the private
`brutalist.yt` sibling — see `docs/PUBLISHING.md`). Re-confirmed this session:
`./art` has no `post` subcommand, there is no `youtube/` directory, and
`TOPOST` / `staged.json` appear in this toolkit only as prose in
`RENDER-4K-AND-UPLOAD.md`, `RENDER-TARGETS.md` and `docs/PUBLISHING.md` — never as
code. The values below are direct measurements taken by Claude with ffprobe and
the toolkit's own Gate V, recorded here because the real QC record could not be
produced. A publisher must NOT treat this file as the handoff contract.

Verified: 2026-09-17 · master md5 `3e602fc447bec25ce82bb983f81a924f`
· sha256 `525ab3faf62523f77522ca43d997dd5ec270627b7c8d86787e91a9d010ae55f4`

| staged.json field | Measured value | How |
|---|---|---|
| `resolution` | **3840x2160** | ffprobe on the master |
| `all_beats_4k` | **true** | all 18 beat files (9 `media/` + 9 `clips/`) probed = 3840x2160; 0 exceptions |
| `markers_clean` | **true** | Gate V 0 BLOCKER / 0 MAJOR on the master, plus full-res corner crops at t=8.9s / 80s / 140s: timecode band (top-right) and beat-label band (bottom-left) empty in all six. The same crops against the slate show `00:00:08.917` and `B00 REMOTION VIDEO 0.0s +17.4s`, which confirms the crop coordinates actually catch markers when present |
| `gate_t` | **n/a — gate absent** | `TYPECHECK.md` appears only in SKILL.md prose; not wired into `run.sh` or `compile.py`. Never ran, so cannot be "pass" |
| `status` | **rendered, NOT staged** | no staging path exists here |

## Master

- Path: `<toolkit>/renders/runway-risk-scorer-week-5.mp4`
- Copy: `<this folder>/runway-risk-scorer-week-5.mp4` (md5 identical, verified after copy)
- 146.50s (2:26) · h264 · yuv420p · 24fps · 7,604,161 bytes
- Audio: AAC stereo 48kHz · per-beat timeline, source audio preserved
- 9/9 beats filled, 0 slates, all REMOTION
- `renders/runway-risk-scorer-week-5.verified.json` records `status: ready` plus
  input sha256s for all 9 `media/` beats and all 9 `mp3/` narration files

## Caveats carried into this build

1. **Gate V on the draft reported 18/18 `edge-bleed` BLOCKERs** — all one
   signature. False positive: it was measuring the review cut's own burned-in
   corner markers. The clean master returns **0 BLOCKER / 0 MAJOR**. Same
   behaviour as weeks 2–4.
2. **`./art final` logs `drawtext: yes` on the master anyway.** Markers were
   verified by cropping the corners at full resolution, not by trusting that
   line. See the `markers_clean` row.
3. **Toolkit bug, same as weeks 3 and 4.** `./art final` dies with
   `'charmap' codec can't decode byte 0x8f` because `require_paperwork()` in
   `runtime/scripts/build_safety.py:213` calls `p.read_text()` with no
   `encoding=`, so a cp1252 locale cannot read a `FACTCHECK.md` containing the
   ⚠️ glyph its own format prescribes. Run with `PYTHONUTF8=1`; the toolkit was
   not modified, because this repo is the public shippable one.
4. **Motion histogram advisory** (non-blocking): `remotion` carries 9/9 beats
   (100%), over the ~40% single-language cap in `MOTION.md`. Weeks 2–4 shipped
   the same profile.
5. **FACTCHECK.md is pending author sign-off.** It carries rows marked
   ⚠️ AUTHOR-ATTESTED that only the author can confirm; Claude did not verify
   them against the underlying repository.
6. **Not uploaded.** Nothing was sent anywhere.
