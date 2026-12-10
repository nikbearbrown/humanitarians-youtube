# QC-VERIFY — agentic-pipeline-week-5

`./art post` is not present in this toolkit, so this file stands in for `staged.json`.
**Not uploaded. Not staged.** Verified 2026-10-26.

## Master

- File: `agentic-pipeline-week-5.mp4` (this folder; copied from `brutalist.art-main1/brutalist.art-main/renders/`)
- sha256: `2f8baafd9bcb17cc07f52cdea64164deb2b42b73d04729adf268e149697e63bd` (the copy, the source and `renders/…verified.json` all match)
- Duration: 175.75 s (2:56) · 9.5 MB
- Video: H.264, **3840x2160**, 24 fps · Audio: AAC 48 kHz (Kokoro `am_onyx`, per-beat timeline)

## staged.json-equivalent fields

| Field | Value | Basis |
|---|---|---|
| `resolution` | `"3840x2160"` | ffprobe on the master |
| `all_beats_4k` | `true` | ffprobe: all 9 `media/*.mp4` beat renders are 3840x2160 |
| `markers_clean` | `true` | Frames from the master at t=5 s, 128 s, 170 s viewed: no beat labels or timecodes |
| `gate_t` | `"n/a"` | No `TYPECHECK.md`; reel has no Manim/math beats. `./art final` did not block |
| `gate_v` | `"pass"` | `./art final` Gate V passed on the first attempt (exit 0) |
| `status` | `"rendered — not staged, not uploaded"` | |

## Checks

1. **Outro is `@HumanitariansAI`** — seen on the master frame at t=170 s. BOUT uses
   `HaiTitleOutro` instead of the sheet's `ClaudeTitleOutro` (which hardcodes `@NikBearBrown`).
   Requested by the author. The non-blocking `SKIN LINT: ... OUTRO LAW wants ClaudeTitleOutro`
   is expected (`OUTRO-LOCK.md` §Scope covers claude-liam-* slugs only).
2. **55% fill pre-check before the draft** (author's instruction). Clean frames at 40% and 80%
   of each beat were checked: only BVDT failed (`underfill` 45%). Its `artifactLines` were
   rewritten as fuller sentences with the same claims and re-rendered. Result: all 9 beats
   0 BLOCKER / 0 MAJOR. `./art final` was not rejected.
3. **B00 reworded at the author's request**: "saw five events" → "would count five events"
   (hypothetical; the repo data has no duplicates). The `command` and `output[1]` props were
   changed to match, B00 audio was regenerated (19.86 s) and the beat was re-rendered and re-checked.
4. Beat sheet stayed valid UTF-8 throughout (all toolkit steps run with `PYTHONUTF8=1`).
5. Draft Gate V: 18 `edge-bleed` BLOCKERs, all from the draft's own burned-in markers. None on
   clean frames, and none in the final.
6. Non-blocking warning: `remotion carries 9/9 beats (100%)`. Same as weeks 1–4.

## Open author items (from FACTCHECK.md)

- B03's "'raised 2B' and 'closes 2 billion round'" example was never run through the dedup.
  It holds as an illustration, not a measured result.
- `run_pipeline.py` starts from the already-deduped file. The stages are chained by files rather
  than one orchestrated run ("runs end to end" in the narration is slight shorthand).
