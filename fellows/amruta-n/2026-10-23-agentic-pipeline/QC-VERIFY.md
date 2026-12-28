# QC-VERIFY — agentic-pipeline-week-6

`./art post` is not present in this toolkit, so this file stands in for `staged.json`.
**Not uploaded. Not staged.** Verified 2026-11-03.

## Master

- File: `agentic-pipeline-week-6.mp4` (this folder; copied from `brutalist.art-main1/brutalist.art-main/renders/`)
- sha256: `b73e33bd6011744602920c6ef55598f3a36c21dc5aca24e03f0239e50c93ea4b` (the copy, the source and `renders/…verified.json` all match)
- Duration: 189.21 s (3:09) · 9.9 MB
- Video: H.264, **3840x2160**, 24 fps · Audio: AAC 48 kHz (Kokoro, per-beat timeline)

## staged.json-equivalent fields

| Field | Value | Basis |
|---|---|---|
| `resolution` | `"3840x2160"` | ffprobe on the master |
| `all_beats_4k` | `true` | ffprobe: all 9 `media/*.mp4` beat renders are 3840x2160 |
| `markers_clean` | `true` | Frames from the master at t=3 s, 150 s, 183 s viewed: no beat labels or timecodes |
| `gate_t` | `"n/a"` | No `TYPECHECK.md`; reel has no Manim/math beats. `./art final` did not block |
| `gate_v` | `"pass"` | `./art final` passed on the first attempt (exit 0) |
| `status` | `"rendered — not staged, not uploaded"` | |

## Checks

1. **Outro is `@HumanitariansAI`**: seen on the master frame at t=183 s. BOUT uses
   `HaiTitleOutro` instead of the sheet's `ClaudeTitleOutro` (which hardcodes `@NikBearBrown`).
   Requested by the author. The non-blocking `SKIN LINT: ... OUTRO LAW wants ClaudeTitleOutro`
   is expected.
2. **55% fill pre-check before the draft** (author's instruction). Clean frames at 40% and 80%
   of each beat were checked. BVDT underfilled (45%, then 53%). Its `artifactLines` were lengthened
   with the same claims. B05 failed `low-contrast` (0.30) because every line was a grey comment;
   three lines were made real code with the same facts. Both were re-rendered. Result: all 9 beats
   0 BLOCKER / 0 MAJOR. `./art final` was not rejected.
3. Beat sheet stayed valid UTF-8 throughout (all toolkit steps run with `PYTHONUTF8=1`).
4. Draft Gate V: 18 `edge-bleed` BLOCKERs, all from the draft's own burned-in markers. None on
   clean frames, and none in the final.
5. Non-blocking warning: `remotion carries 9/9 beats (100%)`. Same as weeks 1–5.

## Open author items (from FACTCHECK.md)

- Row 11: narration/B04 say "almost none / almost nothing validated"; the actual count is zero of 3.
- Row 14: the outro promises "next week: hardening", but the Sprint 6 docstring names Sprint 7 as
  the dashboard, and week 5's outro already promised hardening.
- Row 10: run id `20261030-012829` is author-attested (`runs.duckdb` not opened).
