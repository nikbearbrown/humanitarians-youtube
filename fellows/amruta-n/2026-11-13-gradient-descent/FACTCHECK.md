# FACTCHECK — gradient-descent

| # | Claim (beat) | Verdict | Note |
|---|---|---|---|
| 1 | Almost every modern AI model is trained with gradient descent (B00) | OK | Gradient-based optimisation (SGD, Adam and variants) trains essentially all deep networks. |
| 2 | Loss measures how wrong predictions are; step against the gradient (B01, B03) | OK | Update rule w ← w − lr·∇L. |
| 3 | Foggy-hill analogy (B02) | OK | Standard illustration. |
| 4 | Learning rate too big overshoots/diverges, too small is slow (B03) | OK | Reproduced in `evidence/` (lr 0.15 → −257.21; lr 0.001 → 0.78 after 20 steps; lr 0.05 → 3.0). |
| 5 | "Most tuning time goes into the step size" (B03) | OK, soft | Learning rate is widely regarded as the most important hyperparameter; "most tuning time" is a generalisation. |
| 6 | Only the local slope: local minima, plateaus (B04) | OK | In high-dimensional nets, saddle points/plateaus matter more than poor local minima; narration's "dip"/"flat ground" covers both. |
| 7 | Low training loss ≠ good on new data (B04, BVDT) | OK | Overfitting / generalisation gap. |
| 8 | BHTF exercise: y = x², x0 = 10, slope 2x; lr 0.1 converges, lr 1.1 explodes | OK | x ← x(1 − 2·lr): factor 0.8 (→ 3.28 after 5 steps) vs −1.2 (→ −24.88, growing). Answers not shown on screen. |

## B03 evidence

`evidence/gradient_descent.py` (numpy; deterministic, no randomness; stdout in `evidence/gradient_descent.out.txt`):
one-weight model `pred = w·x` fitted to y = 3x (x = 1..4), mean-squared-error loss, 20 steps from w = 0.
Each step multiplies the error (w − 3) by (1 − 15·lr): lr 0.05 → 3.0; lr 0.001 → 0.78; lr 0.15 → −257.21.
Deliberately not y = x², which is the viewer's BHTF task.

## Copy changes from the supplied sheet

1. **BOUT**: `ClaudeTitleOutro` → `HaiTitleOutro` (props `title`, `slug`), to keep `@HumanitariansAI`.
2. **B03**: pseudocode (`model`, `error`, `slope_of` undefined) → real gradient descent executed with measured output
   (EXECUTABLE-EVIDENCE.md); `largeText: true` (GATE T §8.1). Narration unchanged.
3. **BHTF**: command `y = x^2` → `y = x²` (MATH-TYPESETTING.md: no caret powers in text cards).
4. **BVDT**: `artifactLines` lengthened to full sentences (same four claims, plus the BVDT narration's own
   "every setting at once" / "whether the valley was worth finding"). Narration unchanged.
