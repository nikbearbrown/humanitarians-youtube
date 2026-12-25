# Dropout, Training With Missing Pieces

- **Status:** final — delivered (4K master, gates passed)
- **Series:** STEM AI explainer series · ai-explainer format
- **Channel:** @NikBearBrown (claude-liam) · **Voice:** Kokoro `am_onyx` (Liam, in for Bear) · **Greeting:** "Hello, Liam"
- **Long:** 3840×2160 · 3:24 · 11 beats — `claude-liam-dropout.mp4`
- **Last updated:** 2026-12-06

## Subject

Why switching off random neurons during training helps a network generalize. A 10,401-weight network fitted to 20 noisy points scores a training error of 0.0063 and a test error of 0.58. Trained with dropout at ½, its training error rises to 0.012 and its test error falls to 0.083. Across ten datasets the median test error fell from 0.106 to 0.069, and dropout won on 7 of 10. The film shows the masks, the 1/(1 − p) bookkeeping, the full network standing in for the average of its thinned networks, and where dropout stops helping (p = 0.9 underfits).

## Notes

- Built in the ai-explainer format: cold open in the Claude composer, hesitant-writer summary, six Manim scenes, verdict recap, Your Turn, title outro.
- Every on-screen number comes from `demo/dropout_demo.py` (NumPy, a hand-written two-layer network with Adam, about 2 minutes). Results are medians over 10 datasets; the illustrated dataset (seed 0) was fixed before any result was seen.
- The first training configuration stopped too early and showed no benefit; it is disclosed in `BUILD-LOG.md` and `FACTCHECK.md` #10, and the film says plainly that dropout lost on 3 of 10 datasets.
- A demo error was caught in preview and fixed before render: thinned networks now use one mask shared across all inputs. This changed one spoken number (0.036 → 0.033); that beat was re-recorded.
