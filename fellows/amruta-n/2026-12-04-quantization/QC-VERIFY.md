# QC-VERIFY — quantization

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
| file | `quantization.mp4` (this folder; copy of `renders/quantization.mp4`) |
| sha256 | `c272b463c51103bdd33d3fdeb7b39e1550261251101d09d6a161eeb7fd65334b` (copy matches) |
| duration | 129.08 s |
| video | h264, 3840x2160, 24 fps |
| audio | aac, Kokoro am_onyx per-beat timeline |
| size | 6.87 MB |
| verified | `renders/quantization.verified.json` (status: ready, 2026-12-20T19:16:41Z) |

## Per-beat resolution

| beat | pattern | resolution | duration |
|---|---|---|---|
| B00 | ClaudeComposerAsk | 3840x2160 | 18.30 s |
| B01 | ClaudeComposerAsk | 3840x2160 | 18.27 s |
| B02 | ClaudeComposerAsk | 3840x2160 | 19.10 s |
| B03 | ClaudeCodeBeat | 3840x2160 | 19.17 s |
| B04 | ClaudeComposerAsk | 3840x2160 | 18.10 s |
| BVDT | ClaudeVerdictArtifact (textScale 1.3) | 3840x2160 | 15.67 s |
| BHTF | ClaudeComposerAsk | 3840x2160 | 15.13 s |
| BOUT | HaiTitleOutro (@HumanitariansAI) | 3840x2160 | 5.23 s |

## Fill pre-check (≥55% of safe area, before `./art final`)

24 frames (15 / 50 / 85% of each beat) checked with `final_frame_check.py --fill-min 0.55`: BLOCKER 0, MAJOR 0.

## Changes from the supplied sheet

- B03: comment-only memory math → real executed Python (`evidence/quantize.py`, output in `evidence/quantize.out.txt`), largeText.
- BVDT: artifactLines lengthened to full sentences (same claims) for 4K fill.
- B02: runningText "until you zoom in" → "until you look closely" (Gate T §8.9).
- BOUT: ClaudeTitleOutro → HaiTitleOutro.

## Open warnings

- SKIN LINT: BOUT uses HaiTitleOutro rather than ClaudeTitleOutro (OUTRO LAW). This is the intended author override.
- Draft cut Gate V showed 16 edge-bleed BLOCKERs from burned-in beat markers only; clean master is 0/0.
- Sheet-level deviations shared with sibling STEM reels (see CHECKS-REPORT.md).
