# SOURCES — Dropout, Training With Missing Pieces

There is no single source article. This is a concept film written from the original papers and standard references, and every number shown is executed locally.

## References
- N. Srivastava, G. Hinton, A. Krizhevsky, I. Sutskever, R. Salakhutdinov (2014), "Dropout: A Simple Way to Prevent Neural Networks from Overfitting", *JMLR* 15: 1929–1958. §1 (thinned networks, 2ⁿ sub-networks, co-adaptation), §4 (test-time weight scaling), §7 (effect of the dropout rate).
- G. Hinton, N. Srivastava, A. Krizhevsky, I. Sutskever, R. Salakhutdinov (2012), "Improving neural networks by preventing co-adaptation of feature detectors", arXiv:1207.0580.
- I. Goodfellow, Y. Bengio, A. Courville, *Deep Learning* (MIT Press, 2016), §7.12, dropout and the weight-scaling inference rule.
- PyTorch documentation, `torch.nn.Dropout`: outputs are scaled by 1/(1 − p) during training, and the module is the identity during evaluation (the "inverted dropout" form used in B04).
- Data-generating setup shared with the series' Overfitting film (y = sin(πx), noise sd 0.2).

## Executable evidence
- `demo/dropout_demo.py` (Python + NumPy, a hand-written two-layer network with Adam) writes `demo/evidence.json` and `demo/RUN-LOG.txt`.
- Run environment: Python 3.12.13, NumPy 2.5.5, Windows 11. Runtime about 2 minutes (60 training runs of 10,000 steps).
- Results are medians over 10 datasets (seeds 0–9). The illustrated dataset is seed 0, fixed in advance.
- `make_sheet.py` reads every on-screen number from `evidence.json` and asserts that every spoken figure still matches it.

## Corrections applied (DOUBLE-CHECK LAW)
- **B07:** "Training error always goes up" became "Training error goes up, by design". FACTCHECK #14.
- **Configuration:** the first run (3,000 steps) stopped before the network overfit, and dropout showed no benefit. The film uses the converged run and says plainly that dropout lost on 3 of 10 datasets. FACTCHECK #10.
- **De-dating:** no model names, parameter counts or dates in the narration.

## Seeds
| What | Seed |
|---|---|
| Datasets (train and test) | NumPy `default_rng(1000 + s)`, s = 0–9 |
| Weight init and dropout masks for dataset s | `default_rng(s)` |
| Scaling demo (200,000 draws) | `default_rng(42)` |
| Displayed masks (B03) | `default_rng(7)` |
| Thinned-network average (B06) | `default_rng(99)` |
