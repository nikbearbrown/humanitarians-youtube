# FACTCHECK — Your Model Can't Beat Your Labels

Every claim that reaches the screen or the narration, with its verdict and
its source. A claim that cannot be sourced is cut, not softened.

Primary source for all figures: `label_noise_evidence.py`, seed `20261218`,
numpy only. The MLP's forward and backward passes are written by hand; there
is no sklearn, no torch, and nothing downloaded. Re-running it reproduces
`label_noise_results.json`.

---

## The ceiling

| Claim | Verdict | Source |
|---|---|---|
| 2% wrong test labels caps a perfect model at 98% | **Measured and closed form** | `ceiling[0.02]` — closed form 98.00%, measured 98.06% |
| 5% caps it at 95% | **Measured and closed form** | `ceiling[0.05]` — 95.00% / 95.06% |
| 10% caps it at 90% | **Measured and closed form** | `ceiling[0.10]` — 90.00% / 89.86% |
| 20% caps it at 80% | **Measured and closed form** | `ceiling[0.20]` — 80.00% / 80.01% |
| 30% caps it at 70% | **Measured and closed form** | `ceiling[0.30]` — 70.00% / 70.06% |
| Measured and closed form agree to 0.0014 | **Measured** | `ceiling_max_abs_error` |

**How the ceiling is measured rather than assumed.** The "perfect model" is
not a model. It is the generating rule itself, scored against the corrupted
test labels. That is the strongest available form of the claim: the thing
that is right by construction still loses exactly the share of labels that
were flipped.

**On screen B02 shows the closed form**, not the measured value, because
`98.0 / 95.0 / 90.0 / 80.0 / 70.0` is the quantity being argued about and the
measurement exists to confirm it. The caption states the agreement.

## What the trained model actually knows

Trained on corrupted labels, scored against **clean** ones.

| Noise | Ceiling | Clean-label accuracy | Source |
|---|---|---|---|
| 2% | 98.0% | **97.58%** | `sweep[1]` |
| 5% | 95.0% | **94.42%** | `sweep[2]` |
| 10% | 90.0% | **88.61%** | `sweep[3]` |
| 20% | 80.0% | **76.28%** | `sweep[4]` |
| 30% | 70.0% | **64.48%** | `sweep[5]` |

| Claim | Verdict | Note |
|---|---|---|
| Trained to convergence, the model lands at or just under its label quality | **Measured** | True at every rate here, and the gap widens as noise climbs — the narration says "and further under as the noise climbs" rather than implying a constant |
| This is not a law of nature | **Measured — see below** | B04 shows the same model above the ceiling earlier in training |

**A rounding caught before recording.** An earlier draft of B03 said the
model "lands at roughly the quality of its labels". At 30% noise the gap is
5.5 points, which "roughly at" does not describe. The narration now says "at,
or just under, the quality of its labels — and further under as the noise
climbs."

## Memorisation

At 20% label noise, **815** of 4,000 training labels flipped (`n_flipped`).

| Claim | Verdict | Source |
|---|---|---|
| By step 100 the model reaches 93.84% on clean labels | **Measured** | `memorisation.best_clean_test` |
| At that point it has fitted only 7.61% of the wrong labels | **Measured** | same record |
| 93.84% is above the 80% its own test set could report | **Measured** | compare to `ceiling[0.20]` |
| By step 4,000 it has fitted 98.40% of the wrong labels | **Measured** | `curve[4000]` |
| Clean accuracy has fallen to 76.28% by then | **Measured** | `curve[4000]` |
| 17.7 points of real accuracy given up | **Measured** | `clean_test_given_up` = 0.17705 |
| It stays there out to 30,000 steps | **Measured** | `curve[30000]` = 76.13% |

**B04 truncates the x-axis at 4,000 steps**, and the caption says so. The
curve is flat from 4,000 to 30,000 (76.28% → 76.13%). Drawing the full range
on a linear axis would compress the entire argument into the first 13% of the
plot. This is a legibility choice, disclosed; the omitted range contains no
behaviour the reel does not describe.

## What was deliberately cut

- **Any claim that a noisy validation set can or cannot detect the peak.**
  It was not measured. The reel's prescription is "stop when your held-out
  score stops improving" and it does not say what happens if that held-out
  set is itself corrupted. That is a real and interesting question and it is
  not answered here.
- **Any recommended maximum label-error rate.** No measured basis for one.
- **Any named dataset, labelling vendor, or benchmark.** Nothing here is
  about a real corpus.
- **Any claim about early stopping in general.** Grokking and delayed
  generalisation were covered 2026-10-23 and this reel does not re-argue them.
- **Any regularisation remedy.** Weight decay, label smoothing and
  loss-correction methods all exist and none were measured, so none are
  recommended.

## Assumptions stated rather than hidden

- **Label errors here are independent and uniform.** Real label noise is
  correlated with difficulty: the examples people get wrong are the hard
  ones, and they cluster. That makes the ceiling argument *stronger* (the
  errors sit where the decision boundary is) and the memorisation argument
  harder to predict. This construction does not model it, and the reel does
  not claim to.
- **The task is linearly separable with a margin**, so "the truth" is
  unambiguous and a clean test set exists to score against. Real problems
  rarely offer that.
- **One architecture, one learning rate, one seed.** The shape of the curve
  is a general phenomenon; these exact numbers are this construction's.

## Scope

Synthetic throughout. 20 features, 4,000 training rows, 20,000 clean test
rows, a 64-unit tanh MLP trained by full-batch gradient descent. The
mechanism generalises; the percentages do not.
