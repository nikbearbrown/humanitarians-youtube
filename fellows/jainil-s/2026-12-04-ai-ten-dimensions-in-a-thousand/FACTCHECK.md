# FACTCHECK — Ten Dimensions In A Thousand

Week ending 2026-12-04 · `ai-` track.

Every figure comes from `dimension_evidence.py`, shipped here. Seed
`20261204`, **numpy only** — the distance computation, the subspace
embedding and the two-NN estimator are all written out in the script.

**The headline metric is `nearest / farthest`** — how close a query's nearest
neighbour is to being its farthest. It is bounded by 0 and 1, which is why it
can be charted; the raw contrast ratio `(farthest−nearest)/nearest` used in
the literature spans 136 down to 0.13 across the same sweep and cannot be
drawn on one linear axis. Both are the same measurement.

---

## Verified — on screen or spoken

| # | Claim | Verdict | Source |
|---|---|---|---|
| 1 | 2,000 points, 200 queries, 512 columns for the intrinsic sweep | ✅ | `n_points`, `n_queries`, `ambient` |
| 2 | Uniform random: 2 cols → **1.1%**, 10 → 24.2%, 50 → **57.6%**, 100 → 68.2%, 500 → 84.3%, 1000 → **88.7%** | ✅ | `uniform` |
| 3 | Spoken as "one percent", "fifty-eight percent", "eighty-nine" | ✅ | 1.1 / 57.6 / 88.7, rounded in speech with the exact figures on screen |
| 4 | At 512 columns, intrinsic 2 → 31.7%, 5 → 39.1%, **10 → 45.3%**, 25 → 60.8%, 50 → 69.3%, 200 → 80.0%, **512 → 83.2%** | ✅ | `intrinsic` |
| 5 | Spoken "forty-five" and "eighty-three" | ✅ | 45.3 and 83.2 |
| 6 | Two-NN estimator: true 10 → **9.8**, true 25 → **21.3** | ✅ | `estimator` |
| 7 | The estimator "drifts low as the true dimension climbs" | ✅ | 5→5.1, 10→9.8, 25→21.3, 50→31.8, 200→72.1. Monotonically worsening underestimate |
| 8 | Column count and index are identical across every row of the intrinsic sweep | ✅ | By construction — `on_subspace` always returns 512 columns |

## Claims considered and cut

**Two candidate "so what does it cost you" measurements were run and
abandoned, because neither showed an effect worth reporting.**

- **Query-perturbation stability.** Nudge the query by 10% of a typical
  nearest-neighbour distance and measure how much of the top-10 survives.
  Result: 92.4% at intrinsic 2, 96.6% at 10, 94.1% at 50, 89.5% at 200, 86.2%
  at 512. **Non-monotonic and weak.** No beat.
- **int8 quantisation recall.** Quantise the stored vectors and measure
  recall@10 against exact search. Result: 99.1% at intrinsic 2 down to 98.3%
  at 512. **Essentially no effect** — int8 is far too precise to break this.
  No beat.

Both were tried because the reel wants a practical consequence and I expected
one to be there. Neither is, at these settings, so the reel does not claim
one. The consequence it does state is the one that is measured: at 83% the
ranking has little left to say, and at 45% it has plenty.

- **A recommended intrinsic-dimension threshold.** There is no measured basis
  here for "below X you are fine", so none is given.
- **Any claim about specific embedding models.** The experiment uses
  synthetic subspaces, not a real encoder, and the reel says so.
- **Approximate-nearest-neighbour index behaviour.** Out of scope; would need
  its own evidence.

## The estimator's limits, stated on screen

The reel says the estimator "drifts low as the true dimension climbs" and
calls it an order of magnitude rather than a constant. It also underperforms
at the very bottom: with a true dimension of 2 it returns **3.4**, because the
isotropic noise floor in the data is itself dimensions and at very low
intrinsic dimension that floor is most of what remains. That figure is in the
script's output and in `dimension_results.json` as
`estimator_low_k_caveat`; it is not spoken, because the reel's argument is
about distinguishing ten from five hundred, where the estimator is reliable.

## Scope

Synthetic data from a stated generative process: uniform points for the
worst case, and random linear subspaces with a small isotropic noise floor
for the intrinsic sweep. Real embeddings lie on curved manifolds rather than
linear subspaces, which the reel does not model. The mechanism — that
concentration follows intrinsic rather than ambient dimension — is general;
the specific percentages are this construction's.
