# PROMPTS — week-2026-11-02

This file records the prompts that appear in the reel and how AI was used to make it.

## On-screen prompts

| Beat | Where | Prompt text | Purpose |
|------|-------|-------------|---------|
| B00 | Composer, typed | `/review what changed in section 5.2 this week?` | Frames the reel's founding question |
| B00 | Composer output | 1. Averaging window: reasoning added · 2. Ensembles: evidence, with a limit · 3. Anomaly detection: gap confirmed | Outline answer |
| B06 | Composer, typed | `/check do my models fail independently?` | Follow-up the viewer can apply to their own system |

These are displayed text; no model output is shown as if it were a live response. The B00 output lines are an author-approved outline, not generated at render time.

## Generation prompts (how the reel was made)

- **Beat sheet and Manim scenes.** Written with Claude from the author's original and revised §5.2 and change log, under the brutalist.art beat-sheet rules. The beat structure was approved by the author before files were written.
- **Fact-check.** Claims checked against Xi et al. (2025) and Russo et al. (2020); two framings were softened with the author's approval.
- **Narration audio.** Kokoro TTS, voice `am_liam`. No voice cloning.
- **Images.** None generated. All visuals are code-rendered.

## Suggested viewer prompt (B06, full form)

> I run several models on the same SERS monitoring data. Here are their predictions on a held-out period. Tell me how often they make the same mistakes, whether combining them would actually reduce error, and which pair fails most independently.
