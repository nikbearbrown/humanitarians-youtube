# Cross-Entropy Loss, How a Model Gets Graded

- **Status:** final — delivered (4K master, gates passed)
- **Series:** STEM AI explainer series · ai-explainer format
- **Channel:** @NikBearBrown (claude-liam) · **Voice:** Kokoro `am_onyx` (Liam, in for Bear) · **Greeting:** "Hello, Liam"
- **Long:** 3840×2160 · 3:14 · 11 beats — `claude-liam-cross-entropy.mp4`
- **Last updated:** 2026-12-06

## Subject

What number a model actually shrinks when it trains. Cross-entropy reads only the probability the model gave the right answer and charges minus its log: 0.105 for a confident right answer (p = 0.9), 1.099 for guessing among three, 4.605 for a confident wrong one (p = 0.01), about 44 times more. The film shows why the log beats squared error (a confidently wrong model gets a slope of 0.99 instead of 0.039), runs a real training run that starts at exactly ln 3, and shows how one flipped label can carry 18% of the whole loss.

## Notes

- Built in the ai-explainer format: cold open in the Claude composer, hesitant-writer summary, six Manim scenes, verdict recap, Your Turn, title outro.
- Every on-screen number comes from `demo/ce_demo.py` (NumPy, seed 7, under 2 s). `make_sheet.py` asserts every spoken figure against `demo/evidence.json`.
- A font regression was found and fixed on this build: Windows had stopped listing the per-user EB Garamond and PT Mono, so Manim and Remotion fell back to other fonts. See `BUILD-LOG.md`.
- The verdict lines were lengthened after the first 4K run to pass the canvas-fill check, and that beat was re-recorded.
