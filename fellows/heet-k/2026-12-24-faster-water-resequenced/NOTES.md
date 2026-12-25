# Faster Water: new sequence test

**Source:** the channel upload `Does Faster Water Mean Higher Pressure_.mp4` (720×1280, 100.4 s; https://www.youtube.com/shorts/P5afwrxSxrQ). No original render exists, so this is a re-cut of that upload.
**Output:** `final/Does Faster Water Mean Higher Pressure (new sequence test).mp4`, 2160×3840, 30 fps, 111.1 s. A copy is in `ALL VIDEOS/`.

## Sequence

| Time | Beat | What's on screen | Audio |
|---|---|---|---|
| 0.0–2.3 | Logo | Medhavy Intro 1 9-16 bookend at normal speed | bookend VO |
| 2.3–3.6 | **Logo on screen, 1.3 s** | Full logo + wordmark. The intro's last 0.7 s (the shimmer) plays in smooth slow motion with a slow push-in, so nothing freezes. | bookend VO tail, then silence |
| 3.6–4.05 | Cross-fade | Logo dissolves into the learn card | — |
| 3.6–9.8 | **What you'll learn** | New card in the hook-card style (Noto Serif, vermilion underline) | NEW: "In this short, you'll learn what happens to water pressure when a pipe gets narrower, and why." |
| 9.8–31.9 | Lesson A | Original 3.75–25.80 s: hook question, level pipe, "Now narrow the middle of the pipe." | original |
| 31.9–41.9 | **Phenomenon first** | Original 50.3–60.3 s footage with the equation label hidden: gauges equal, then the middle gauge drops; speed arrows v₁ < v₂ | NEW: "Before any equations, just watch the gauges. In the narrow neck, the water speeds up, and the middle gauge reads lower. Now let's see why." |
| 41.9–98.0 | Lesson B | Original 26.15–82.32 s: continuity A₁v₁ = A₂v₂ (first equation now at ~45.5 s), the force argument, Bernoulli | original |
| 98.0–106.1 | **One-sentence recap** | Original "FASTER FLOW, LOWER PRESSURE" visual | NEW: "So, where a pipe narrows, the water speeds up and its pressure drops: faster flow means lower pressure, not higher." |
| 106.1–111.1 | Outro | Medhavy Outro 1 9-16 bookend | bookend VO |

## What changed from the upload

- **Logo:** the full wordmark used to be on screen for about 0.4 s. Now it stays 1.3 s before the cross-fade. A frozen hold looked deliberate, so the shimmer keeps moving in slow motion with a gentle push-in.
- **Phenomenon before equation:** `A₁v₁ = A₂v₂` used to appear at about 27.5 s, while the gauge drop only showed at about 52 s. Now viewers see the drop before any equation.
- **Recap:** the explainer's closing two sentences (82.3–94.6 s, "Faster flow means lower pressure, not higher. Speed and pressure are two parts of one conserved quantity…") were replaced by the single recap sentence. Their visual is kept.
- **Narration:** the new lines are Kokoro `am_michael` at speed 1.0, the channel's Shorts voice, loudness-matched to the original narration (−23.8 LUFS). The new beats have captions in the original style (Noto Sans, rounded box).

## Known limits

- The lesson footage is upscaled from the 720p upload. Only the bookends are native 4K.
- After the phenomenon beat, the gauges read equal again when lesson B starts. "Now let's see why." covers the rewind.

## Rebuild

`build/make_voice.py` makes the raw lines. `build/build.py <src.mp4> <bookend dir> <work dir> <out.mp4>` does the rest. The work dir must contain `fonts/` and the `vo_*_raw.wav` files. Run with the conda `ai` env, with `envs/ai/Library/bin` on PATH for ffmpeg.
