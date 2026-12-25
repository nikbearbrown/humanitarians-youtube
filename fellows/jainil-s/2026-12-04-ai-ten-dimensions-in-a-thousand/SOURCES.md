# SOURCES — Ten Dimensions In A Thousand

Week ending 2026-12-04 · `ai-` track.

## Primary evidence — generated here

| File | What it establishes |
|---|---|
| `dimension_evidence.py` | The whole argument: distance concentration against column count, the same measurement against *intrinsic* dimension at fixed storage, and an estimator that recovers the intrinsic dimension from the vectors alone |
| `dimension_results.json` | Machine-readable output; the beat sheet is populated **from this file**, never retyped |

**Seed `20261204`**, `numpy.random.default_rng`, no wall clock. No sklearn,
no torch, no downloads — distances, the random-subspace embedding and the
two-NN estimator are about forty lines between them.

### Reproduce

```bash
python dimension_evidence.py
```

Seconds to run.

## Method, stated plainly

- **Metric.** `nearest / farthest`, averaged over queries. Bounded 0–1, so it
  charts; the literature's `(farthest−nearest)/nearest` is the same
  measurement on an unbounded scale.
- **Worst case.** Uniform points in the unit cube, column count swept 2 → 1000.
- **Intrinsic sweep.** Points drawn in `k` dimensions and embedded in 512
  columns through a random orthonormal basis, with a small isotropic noise
  floor (0.001) so the subspace is not exactly degenerate — which is also what
  real data looks like. Only `k` varies; storage, index and query procedure
  are identical on every row.
- **Estimator.** Two-NN: for each point take the distances to its first and
  second nearest neighbours; their ratio is Pareto-distributed with exponent
  equal to the intrinsic dimension, so a line through the origin of
  `−log(1−F)` against `log(μ)` has that dimension as its slope.

## Prior work this re-derives

The reel measures rather than cites; no figure is taken from any of these.

- **Beyer, Goldstein, Ramakrishnan & Shaft (1999)**, *When Is "Nearest
  Neighbor" Meaningful?*, ICDT — the concentration result, and the original
  statement that it depends on the data's effective dimension rather than its
  representation.
- **Facco, d'Errico, Rodriguez & Laio (2017)**, *Estimating the intrinsic
  dimension of datasets by a minimal neighborhood information*, Scientific
  Reports — the two-NN estimator implemented here.

## Not used

No screenshots, no lifted figures, no real encoder, no benchmark numbers, no
claim about any named embedding model, and no recommended threshold — see
`FACTCHECK.md`, "Claims considered and cut".
