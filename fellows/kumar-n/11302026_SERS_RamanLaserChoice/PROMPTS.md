# PROMPTS — raman-laser-choice

This file records the prompts that appear in the reel and how AI was used to make it.

## On-screen prompts

| Beat | Where | Prompt text | Purpose |
|------|-------|-------------|---------|
| B00 | Composer, typed | `/explain why does my Raman spectrum have a giant hump?` | Frames the reel's founding question |
| B00 | Composer output | 1. The hump is fluorescence · 2. A redder laser reduces it · 3. But Raman weakens as 1/λ⁴ | Outline answer |
| B06 | Composer, typed | `/suggest which laser fits my sample?` | Follow-up the viewer can apply to their own sample |

These are displayed text; no model output is shown as if it were a live response. The B00 output lines are an author-approved outline, not generated at render time.

## Generation prompts (how the reel was made)

- **Topic selection.** Chosen with Claude as video 1 of a six-part "from spectrum to trustworthy model" STEM series.
- **Beat sheet and Manim scenes.** Written with Claude under the brutalist.art beat-sheet rules; structure and sources approved by the author before files were written.
- **Fact-check.** Claims checked against the sources in FACTCHECK.md before building.
- **Narration audio.** Kokoro TTS, voice `am_liam`. No voice cloning.
- **Images.** None generated. All visuals are code-rendered.

## Suggested viewer prompt (B06, full form)

> My sample is [material, colour, known fluorescence?], and I have access to [list of laser wavelengths and detectors]. Which excitation wavelength should I try first, what background should I expect at each, and what quick test would tell me whether a redder laser is worth the lost signal?
