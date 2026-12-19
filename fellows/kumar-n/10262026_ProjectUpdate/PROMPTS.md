# PROMPTS — week-2026-10-26

This file records the prompts that appear in the reel and how AI was used to make it.

## On-screen prompts

| Beat | Where | Prompt text | Purpose |
|------|-------|-------------|---------|
| B00 | Composer, typed | `/review what changed in section 5.1 this week?` | Frames the reel's founding question |
| B00 | Composer output | 1. Temporal models: the missing why · 2. Drift: now measured, for days · 3. Edge computing: now demonstrated | Outline answer |
| B06 | Composer, typed | `/check how long has my sensor been validated for?` | Follow-up the viewer can apply to their own system |

These are displayed text; no model output is shown as if it were a live response. The B00 output lines are an author-approved outline, not generated at render time.

## Generation prompts (how the reel was made)

- **Beat sheet and Manim scenes.** Written with Claude from the author's original and revised §5 / §5.1 and change log, under the brutalist.art beat-sheet rules. The beat structure was approved by the author before files were written.
- **Fact-check.** Claims checked against the full text of Xi, Nicolas & Wei (2025); one correction (lab vs field drift) was approved by the author.
- **Narration audio.** Kokoro TTS, voice `am_liam`. No voice cloning.
- **Images.** None generated. All visuals are code-rendered.

## Suggested viewer prompt (B06, full form)

> Here's how my SERS sensor was validated: test durations, whether each was in the lab or the field, and what drift I measured. Tell me which deployment timescale my evidence actually covers, and the smallest next test that would extend it toward multi-week operation.
