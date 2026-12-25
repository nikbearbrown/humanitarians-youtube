# PROMPTS — week-2026-11-16

This file records the prompts that appear in the reel and how AI was used to make it.

## On-screen prompts

| Beat | Where | Prompt text | Purpose |
|------|-------|-------------|---------|
| B00 | Composer, typed | `/review what changed in the conclusion this week?` | Frames the reel's founding question |
| B00 | Composer output | 1. A sharper question: algorithm or evidence? · 2. Two gaps → six concrete practices · 3. Who is placed to close the gap | Outline answer |
| B06 | Composer, typed | `/check which validation tier is my result?` | Follow-up the viewer can apply to their own results |

These are displayed text; no model output is shown as if it were a live response. The B00 output lines are an author-approved outline, not generated at render time.

## Generation prompts (how the reel was made)

- **Beat sheet and Manim scenes.** Written with Claude from the author's original and revised §6, under the brutalist.art beat-sheet rules. No change log was supplied; Claude inferred the changes and the author approved them and the beat structure before files were written.
- **Fact-check.** Claims checked for consistency with the revised §2–§5; three paper fixes noted in FACTCHECK.md.
- **Narration audio.** Kokoro TTS, voice `am_liam`. No voice cloning.
- **Images.** None generated. All visuals are code-rendered.

## Suggested viewer prompt (B06, full form)

> Here's how I validated my SERS-ML result: how data were split, which substrate batches, instruments, sites and time periods were in training and testing, and the sample size per class. Using the three-tier framework (Tier 1 multi-site prospective, Tier 2 temporal or independent-batch, Tier 3 simple cross-validation), tell me which tier my result reaches and the smallest change that would move it up one tier.
