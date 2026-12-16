# PROMPTS — week-2026-11-23

This file records the prompts that appear in the reel and how AI was used to make it.

## On-screen prompts

| Beat | Where | Prompt text | Purpose |
|------|-------|-------------|---------|
| B00 | Composer, typed | `/review what changed in the full draft this week?` | Frames the reel's founding question |
| B00 | Composer output | 1. Every citation checked against its source · 2. Evidence tiers applied evenly · 3. Moved to Overleaf for submission | Outline answer |
| B07 | Composer, typed | `/check does each citation say what I say it says?` | Follow-up the viewer can apply to their own draft |

These are displayed text; no model output is shown as if it were a live response. The B00 output lines are an author-approved outline, not generated at render time.

## Generation prompts (how the reel was made)

- **Beat sheet and Manim scenes.** Written with Claude from the author's change log and the initial and final draft PDFs, under the brutalist.art beat-sheet rules. The beat structure, including the added Overleaf beat, was approved by the author before files were written.
- **Fact-check.** Claims spot-checked against the final draft PDF (reference count, tier thresholds, Huang/Dong treatment, abstract) and earlier verified sources.
- **Narration audio.** Kokoro TTS, voice `am_liam`. No voice cloning.
- **Images.** None generated. All visuals are code-rendered.

## Suggested viewer prompt (B07, full form)

> Here are three sentences from my draft, each with the paper it cites. For each one, tell me whether the cited paper actually supports the sentence as written — authors, method, data type, and the specific result — and suggest a corrected sentence where it doesn't.
