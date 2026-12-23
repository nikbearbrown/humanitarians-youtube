# QC-VERIFY — cold-start

Stands in for staged.json (RENDER-4K-AND-UPLOAD.md). **Not uploaded.**

```
resolution:    3840x2160
all_beats_4k:  true
status:        ready
gate_t:        PASS
gate_v:        PASS (master: 16 frames, BLOCKER 0, MAJOR 0)
uploaded:      no
```

## Master

| field | value |
|---|---|
| file | `cold-start.mp4` (this folder; copy of `renders/cold-start.mp4`) |
| sha256 | `bac0dc24d276d76278620cae1f313abfead7de0bed4458caf6de54653f976159` (copy matches) |
| duration | 126.38 s |
| video | h264, 3840x2160, 24 fps |
| audio | aac, Kokoro am_onyx per-beat timeline |
| size | 7262837 bytes |
| verified | `renders/cold-start.verified.json` (status: ready, 2026-12-20T19:55:30Z) |

## Per-beat resolution

| beat | pattern | resolution | duration |
|---|---|---|---|
| B00 | ClaudeComposerAsk | 3840x2160 | 16.80 s |
| B01 | ClaudeComposerAsk | 3840x2160 | 17.83 s |
| B02 | ClaudeComposerAsk | 3840x2160 | 18.57 s |
| B03 | ClaudeCodeBeat | 3840x2160 | 21.63 s |
| B04 | ClaudeComposerAsk | 3840x2160 | 17.00 s |
| BVDT | ClaudeVerdictArtifact (textScale 1.3) | 3840x2160 | 15.93 s |
| BHTF | ClaudeComposerAsk | 3840x2160 | 14.40 s |
| BOUT | HaiTitleOutro (@HumanitariansAI) | 3840x2160 | 4.23 s |

## Fill pre-check (≥55% of safe area, before `./art final`)

24 frames (15 / 50 / 85% of each beat) checked with `final_frame_check.py --fill-min 0.55`: BLOCKER 0, MAJOR 0.

## Changes from the supplied sheet

- B03: comment-only description → real executed Python (`evidence/cold_start.py`, output in `evidence/cold_start.out.txt`), largeText.
- BVDT: artifactLines lengthened to full sentences (same claims) for 4K fill.
- B00 output[3]: "The system finally had history to learn from" → "The system finally had your history" (Gate T §8.9).
- BOUT: ClaudeTitleOutro → HaiTitleOutro.

## Open warnings

- SKIN LINT: BOUT uses HaiTitleOutro rather than ClaudeTitleOutro (OUTRO LAW). This is the intended author override.
- Draft cut Gate V showed 16 edge-bleed BLOCKERs from burned-in beat markers only; clean master is 0/0.
- Sheet-level deviations shared with sibling STEM reels (see CHECKS-REPORT.md).
