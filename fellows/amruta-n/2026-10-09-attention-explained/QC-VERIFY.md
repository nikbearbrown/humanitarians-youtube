# QC-VERIFY — attention-explained

`./art post` is not present in this toolkit, so this file stands in for `staged.json`.
**Not uploaded. Not staged.** Verified 2026-11-03.

## Master

- File: `attention-explained.mp4` (this folder; copied from `brutalist.art-main1/brutalist.art-main/renders/`)
- sha256: `7b14b91a8b38e2e7dce6af235b8353bb4da4e739cc87f0715764ce71be98605e` (the copy, the source and `renders/…verified.json` all match)
- Duration: 131.67 s (2:12) · 7.4 MB
- Video: H.264, **3840x2160**, 24 fps · Audio: AAC 48 kHz (Kokoro `am_onyx`, per-beat timeline, $0.00)

## staged.json-equivalent fields

| Field | Value | Basis |
|---|---|---|
| `resolution` | `"3840x2160"` | ffprobe on the master |
| `all_beats_4k` | `true` | ffprobe: all 8 `media/*.mp4` beat renders are 3840x2160 |
| `markers_clean` | `true` | Frames from the master at t=3 s, 60 s, 110 s, 128 s viewed: no beat labels or timecodes |
| `gate_t` | `"n/a"` | No `TYPECHECK.md`; reel has no Manim/math beats. `./art final` did not block |
| `gate_v` | `"pass"` | `./art final` passed on the first attempt (exit 0) |
| `status` | `"rendered — not staged, not uploaded"` | |

## Checks

1. **Outro is `@HumanitariansAI`**: seen on the master frame at t=128 s, subline in full. BOUT uses
   `HaiTitleOutro` instead of the sheet's `ClaudeTitleOutro` (which hardcodes `@NikBearBrown`).
   Requested by the author. The non-blocking `SKIN LINT: ... OUTRO LAW wants ClaudeTitleOutro`
   is expected.
2. **55% fill pre-check before the draft** (author's instruction). Pre-fixed up front: BVDT
   `artifactLines` lengthened to full sentences, and B03's match/blend comment lines made
   pseudo-code (contrast). Same claims; narration unchanged. Clean frames at 40% and 80% of each
   beat: all 8 beats 0 BLOCKER / 0 MAJOR on the first render. `./art final` was not rejected.
3. Beat sheet stayed valid UTF-8 throughout (all toolkit steps run with `PYTHONUTF8=1`).
4. Draft Gate V: 16 `edge-bleed` BLOCKERs, all from the draft's own burned-in markers. None on
   clean frames, and none in the final.
5. The first `./art run` was stopped by Claude Code for low system memory (1.1 GB free); it was
   re-run in the foreground on the author's "resume". No beat was re-rendered.
6. Non-blocking warning: `remotion carries 8/8 beats (100%)`. Same as sibling STEM reels.

## Open author items

- CHECKS-REPORT.md: teaching-arc items FALSIFIABILITY ✗ and NO-SOURCE-NO-VERDICT ✗. Shown to the
  author at the draft stop; author approved the final as-is (2026-11-03).
- FACTCHECK.md rows 6, 8, 10, 11: simplifications (value vectors omitted; attention predates the
  transformer; "all you need" is rhetorical; BVDT's "every other word" vs causal "earlier words").
