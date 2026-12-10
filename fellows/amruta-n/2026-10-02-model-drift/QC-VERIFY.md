# QC-VERIFY — model-drift

**This is NOT a `staged.json`.** No staging machinery exists in this repo
(`./art post`, `youtube/TOPOST/` and the `staged.json` writer live in the private
`brutalist.yt` sibling — see `docs/PUBLISHING.md`). `./art` has no `post`
subcommand. The values below are direct measurements taken by Claude with
ffprobe and the toolkit's own Gate V, recorded here because the real QC record
could not be produced. A publisher must NOT treat this file as the handoff
contract.

Verified: 2026-10-08 · master md5 `e18f5e3ee09a2163f8586126d4d17662`
· sha256 `30032e861dfe26319a9de75761fe8801edb8d70359add80b8fdc711eccbb9838`

| staged.json field | Measured value | How |
|---|---|---|
| `resolution` | **3840x2160** | ffprobe on the master |
| `all_beats_4k` | **true** | all 16 beat files (8 `media/` + 8 `clips/`) probed = 3840x2160; 0 exceptions |
| `markers_clean` | **true** | Gate V 0 BLOCKER / 0 MAJOR on the master, plus full-res corner crops at t=9s / 60s / 120s: timecode band (top-right) and beat-label band (bottom-left) empty in all six. The same crops against the slate show `00:00:09.000` and `B00 REMOTION VIDEO 0.0s +16.3s`, confirming the crop coordinates catch markers when present |
| `gate_t` | **n/a — gate absent** | `TYPECHECK.md` appears only in SKILL.md prose; not wired into `run.sh` or `compile.py` |
| `status` | **rendered, NOT staged** | no staging path exists here |

## Master

- Path: `<toolkit>/renders/model-drift.mp4`
- Copy: `<this folder>/model-drift.mp4` (md5 identical, verified after copy)
- 135.79s (2:16) · h264 · yuv420p · 24fps · 7,322,910 bytes
- Audio: AAC stereo 48kHz · per-beat timeline, source audio preserved
- 8/8 beats filled, 0 slates, all REMOTION
- `renders/model-drift.verified.json` records `status: ready` plus input sha256s

## Notes on this build

1. **Outro handle is @HumanitariansAI** — checked by eye on the master at t=132s.
   The authored sheet (`Downloads/stem_beat_sheet_model-drift.json`) names
   `ClaudeTitleOutro`, which hardcodes `@NikBearBrown`; the reel's sheet already
   uses `HaiTitleOutro` (same swap as agentic-pipeline weeks 2–3). The SKIN LINT
   line "OUTRO LAW wants ClaudeTitleOutro" is the expected consequence, non-blocking.
2. **The first `./art final` was refused by Gate V on 3 MAJORs** (0 BLOCKER):
   B03 `low-contrast` (0.30 vs 0.30 threshold; code prop was 11/11 `#` comment
   lines, all rendered grey) and BVDT `underfill` ×2 (45% vs 55% min). There is
   no MAJOR bypass on the final path, so the beat props were fixed:
   - **B03 `code`:** the same text, with the leading `# ` removed from every line
     except "the model answers confidently; the answers drift." — 1 comment, rest ink.
   - **BVDT `artifactLines`:** 4 → 6 lines. Added "Drift is silent — no crash, no
     error, no code change." and "Shipping is the start of a model's life, not the
     end." (both restate the narration/heading; no new claims).
   Narration and audio unchanged. Both beats re-rendered via `remotion_scenes.py
   --only`, checked on marker-free frames (0/0 each), then the master returned 0/0.
   Pre-edit sheet backed up in the session scratchpad.
3. **Draft Gate V reported 16/16 `edge-bleed` BLOCKERs** — the review cut's own
   burned-in markers. The clean master returns 0/0.
4. **`./art final` logs `drawtext: yes` on the master anyway.** Markers were
   verified by corner crops, not by trusting that line.
5. **Run with `PYTHONUTF8=1`** (cp1252 cannot read FACTCHECK.md's ⚠️ glyph).
6. **Motion histogram advisory** (non-blocking): `remotion` carries 8/8 beats.

## Open items for the author

7. **`FACTCHECK.md` is pending sign-off** — 12 ✅ / 4 ⚠️ / 6 📝 markers.
8. **`metadata.date` is 2026-10-09**, one day after this build.
9. **Not uploaded.** Nothing was sent anywhere.
