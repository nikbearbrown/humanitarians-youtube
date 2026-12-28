# QC-VERIFY — agentic-pipeline-week-4

`./art post` is not present in this toolkit, so this file stands in for `staged.json`.
**Not uploaded. Not staged.** Verified 2026-10-26.

## Master

- File: `agentic-pipeline-week-4.mp4` (this folder; copied from `brutalist.art-main1/brutalist.art-main/renders/`)
- sha256: `5d2edde56bb27b48abe4f374e8c85a65b3630ff841c574ed358108ca3aa2b1e5` (copy matches `renders/…verified.json`)
- Duration: 192.375 s (3:12) · 9.7 MB
- Video: H.264, **3840x2160**, 24 fps · Audio: AAC 48 kHz (Kokoro `am_onyx`, per-beat timeline)

## staged.json-equivalent fields

| Field | Value | Basis |
|---|---|---|
| `resolution` | `"3840x2160"` | ffprobe on the master |
| `all_beats_4k` | `true` | ffprobe: all 9 `media/*.mp4` beat renders are 3840x2160 |
| `markers_clean` | `true` | Frames from the master at t=5 s, 100 s, 186 s viewed: no beat labels or timecodes |
| `gate_t` | `"n/a"` | No `TYPECHECK.md`; reel has no Manim/math beats. `./art final` did not block |
| `gate_v` | `"pass"` | `./art final` Gate V on the candidate passed (exit 0) after the BVDT fix |
| `status` | `"rendered — not staged, not uploaded"` | |

## Checks

1. **Outro is `@HumanitariansAI`** — seen on the master frame at t=186 s. BOUT uses
   `HaiTitleOutro` instead of the sheet's original `ClaudeTitleOutro` (which hardcodes
   `@NikBearBrown` and ignores `handle`). Requested by the author. `./art final` logs a
   non-blocking `SKIN LINT: ... OUTRO LAW wants ClaudeTitleOutro`. That lint conflicts with
   `OUTRO-LOCK.md` §Scope (claude-liam-* slugs only). Expected; not a defect.
2. **BVDT underfill fixed.** The first `./art final` was refused: Gate V MAJOR `underfill` 45% < 55%.
   The four `artifactLines` were rewritten as fuller sentences with the same claims (author
   approved 2026-10-26). Only BVDT was re-rendered. Clean-frame Gate V: 0 BLOCKER / 0 MAJOR.
   Narration and audio are unchanged.
3. **Beat sheet encoding repaired.** A toolkit write during the draft saved `beat_sheet.json` in
   cp1252 with double-encoded `—`, `·`, `✓`, `✗`, so `./art final` refused to read it. It was
   repaired to UTF-8, and every beat's narration and props were verified identical to the
   source sheet. The final was run with `PYTHONUTF8=1`. The renders were unaffected
   (frames show correct glyphs). Pre-repair copy: `_qc/beat_sheet.pre-repair.bak`.
4. Non-blocking warning: `remotion carries 9/9 beats (100%)`, over the ~40% cap. Same as weeks 1–3.

## Open author items (from FACTCHECK.md)

- The narration calls the Sprint 3 cloud model "paid… costs money per call", but the Sprint 3
  docstring says Groq ran on its free tier.
- The local llama3.2 results (`funding_layoff` / conf 0, `news_mention` / conf 0) are
  author-attested. No `local_signals.json` was saved.
