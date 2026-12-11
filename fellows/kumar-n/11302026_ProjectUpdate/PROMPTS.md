# PROMPTS — week-2026-11-30

This file records the prompts that appear in the reel and how AI was used to make it.

## On-screen prompts

| Beat | Where | Prompt text | Purpose |
|------|-------|-------------|---------|
| B00 | Composer, typed | `/review what happened this week?` | Frames the reel's founding question |
| B00 | Composer output | 1. Detailed feedback on the draft · 2. A fork: review or systematic audit · 3. Waiting on the meeting to decide | Outline answer |
| B06 | Composer, typed | `/check what does my paper add that existing reviews don't?` | Follow-up the viewer can apply to their own paper |

These are displayed text; no model output is shown as if it were a live response. The B00 output lines are an author-approved outline, not generated at render time.

## Generation prompts (how the reel was made)

- **Beat sheet and Manim scenes.** Written with Claude from the advisor's written feedback and the author's account of the week, under the brutalist.art beat-sheet rules. The beat structure was approved by the author, who asked that journal names and specific critiques be kept general.
- **Narration audio.** Kokoro TTS, voice `am_liam`. No voice cloning.
- **Images.** None generated. All visuals are code-rendered.

## Suggested viewer prompt (B06, full form)

> Here is my paper's abstract and the five most similar papers I know of. In one sentence, what does my paper add that none of them does? If the honest answer is thin, suggest one analysis that would make it substantial.
