# PROMPTS — week-2026-11-09

This file records the prompts that appear in the reel and how AI was used to make it.

## On-screen prompts

| Beat | Where | Prompt text | Purpose |
|------|-------|-------------|---------|
| B00 | Composer, typed | `/review what changed in section 5.3 this week?` | Frames the reel's founding question |
| B00 | Composer output | 1. One item added to 'supported' · 2. Two gaps qualified, not removed · 3. Bottom line: the gap has moved | Outline answer |
| B05 | Composer, typed | `/check which list does my system belong on?` | Follow-up the viewer can apply to their own system |

These are displayed text; no model output is shown as if it were a live response. The B00 output lines are an author-approved outline, not generated at render time.

## Generation prompts (how the reel was made)

- **Beat sheet and Manim scenes.** Written with Claude from the author's original and revised §5.3 and change log, under the brutalist.art beat-sheet rules. The beat structure was approved by the author before files were written.
- **Fact-check.** Claims checked against Xi et al. (2025); the lab-vs-field labeling and the river-not-wastewater note were approved by the author.
- **Narration audio.** Kokoro TTS, voice `am_liam`. No voice cloning.
- **Images.** None generated. All visuals are code-rendered.

## Suggested viewer prompt (B05, full form)

> Here's what my SERS monitoring system has demonstrated: where it was tested, for how long, with which sensors, and on what kind of water. Tell me which capabilities are supported by that evidence and which are still research directions, using the two-list framing from §5.3.
