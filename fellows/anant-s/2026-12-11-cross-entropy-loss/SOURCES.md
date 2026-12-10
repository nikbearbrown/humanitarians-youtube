# SOURCES — Cross-Entropy Loss, How a Model Gets Graded

There is no single source article. This is a concept film written from standard references, and every number shown is executed locally.

## References
- I. Goodfellow, Y. Bengio, A. Courville, *Deep Learning* (MIT Press, 2016):
  - §5.5, maximum likelihood and cross-entropy
  - §6.2.1.1, learning conditional distributions with maximum likelihood
  - §6.2.2.2–6.2.2.3, sigmoid and softmax output units, and why squared error saturates
- M. Nielsen, *Neural Networks and Deep Learning* (Determination Press, 2015), ch. 3, "the cross-entropy cost function" and the learning slowdown of the quadratic cost.
- C. M. Bishop, *Pattern Recognition and Machine Learning* (Springer, 2006), §4.3.4, multiclass logistic regression and its cross-entropy error.
- C. E. Shannon (1948), "A Mathematical Theory of Communication", *Bell System Technical Journal* 27: the origin of entropy as a measure of uncertainty (background only; not quoted on screen).

## Executable evidence
- `demo/ce_demo.py` (Python + NumPy) writes `demo/evidence.json` and `demo/RUN-LOG.txt`.
- Run environment: Python 3.12.13, NumPy 2.5.5, Windows 11.
- Runtime is under 2 s. Two consecutive runs are byte-identical (evidence sha256 `92dfd16c…`).
- `make_sheet.py` reads every on-screen number from `evidence.json` and asserts that every spoken figure still matches it.

## Corrections applied (DOUBLE-CHECK LAW)
- **B05:** "about twenty-five times" became "more than twenty-five times" (executed ratio 25.5). FACTCHECK #10.
- **B07:** "one in seventy-seven thousand" became "one in seventy-six thousand" (1/p = 76,389). FACTCHECK #16.
- **De-dating:** no model names, parameter counts or dates in the narration.

## Seeds
| What | Seed |
|---|---|
| The 150-point, 3-cluster dataset (B06, B07) | NumPy `default_rng(7)` |
| B02–B05 values | none (closed-form) |
