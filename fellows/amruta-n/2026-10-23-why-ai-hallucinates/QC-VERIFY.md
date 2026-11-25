# QC-VERIFY — why-ai-hallucinates

`./art post` is not present in this toolkit, so this file stands in for `staged.json`.
**Not uploaded. Not staged.** Verified 2026-11-03.

## Master

- File: `why-ai-hallucinates.mp4` (this folder; copied from `brutalist.art-main1/brutalist.art-main/renders/`)
- sha256: `c6abc77d29349691da5bad587e9e34dcf1097d5067b753989ea7bf85c51b3aa8` (the copy, the source and `renders/…verified.json` all match)
- Duration: 140.08 s (2:20) · 7.4 MB
- Video: H.264, **3840x2160**, 24 fps · Audio: AAC 48 kHz (Kokoro `am_onyx`, per-beat timeline, $0.00)

## staged.json-equivalent fields

| Field | Value | Basis |
|---|---|---|
| `resolution` | `"3840x2160"` | ffprobe on the master |
| `all_beats_4k` | `true` | ffprobe: all 8 `media/*.mp4` beat renders are 3840x2160 |
| `markers_clean` | `true` | Frames from the master at t=3 s, 70 s, 110 s, 136 s viewed: no beat labels or timecodes |
| `gate_t` | `"n/a"` | No `TYPECHECK.md`; reel has no Manim/math beats. `./art final` did not block |
| `gate_v` | `"pass"` | `./art final` passed on the first attempt (exit 0) |
| `status` | `"rendered — not staged, not uploaded"` | |

## Checks

1. **Outro is `@HumanitariansAI`**: seen on the master frame at t=136 s. BOUT uses
   `HaiTitleOutro` instead of the sheet's `ClaudeTitleOutro` (which hardcodes `@NikBearBrown`).
   Requested by the author. The non-blocking `SKIN LINT: ... OUTRO LAW wants ClaudeTitleOutro`
   is expected.
2. **55% fill pre-check before the draft** (author's instruction). Pre-fixed up front: BVDT
   `artifactLines` lengthened to full sentences, and three B03 comment lines made real pseudo-code
   (contrast). Same claims; narration unchanged. Clean frames at 40% and 80% of each beat:
   all 8 beats 0 BLOCKER / 0 MAJOR on the first render. `./art final` was not rejected.
3. Beat sheet stayed valid UTF-8 throughout (all toolkit steps run with `PYTHONUTF8=1`).
4. Draft Gate V: 16 `edge-bleed` BLOCKERs, all from the draft's own burned-in markers. None on
   clean frames, and none in the final.
5. Non-blocking warning: `remotion carries 8/8 beats (100%)`. Same as sibling STEM reels.

## Open author items

- CHECKS-REPORT.md: teaching-arc items FALSIFIABILITY ✗ and NO-SOURCE-NO-VERDICT ✗. Shown to the
  author at the draft stop; author approved the final as-is (2026-11-03).
- FACTCHECK.md rows 4 and 6: "trained to sound right, not to be right" and "no idea it's wrong /
  no internal alarm" hold as simplifications (post-training partly rewards correctness; models carry
  some probe-able uncertainty signal that isn't used by default).
