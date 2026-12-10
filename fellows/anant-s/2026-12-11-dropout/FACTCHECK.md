# FACTCHECK — Dropout, Training With Missing Pieces

Verdicts: ✓ verified · minor (true with a qualifier) · CORRECTED (was wrong in draft, fixed) · WRONG.
"Executed" means the number was produced by `demo/dropout_demo.py`; the run is in `demo/RUN-LOG.txt`.
Script hash: sha256 `e1dd6d7b…0b4b`. Evidence hash: `e946b282…`.
Setup: 20 training / 1,000 test points from y = sin(πx) + N(0, 0.2²) on [−1, 1]; network 1 → 100 → 100 → 1, ReLU,
10,401 weights; Adam, learning rate 0.003, 10,000 full-batch steps; inverted dropout on both hidden layers;
10 datasets (seeds 0–9). Seed 0 is the illustrated example and was fixed before any result was seen.

| # | Beat | Claim | Verdict | Source / check | Fix |
|---|---|---|---|---|---|
| 1 | B01, BVDT | Switching off random neurons during training helps a network generalize, usually | ✓ | Srivastava et al. 2014 (JMLR 15) report lower test error across vision, speech and text benchmarks. The demo agrees on 7 of 10 datasets, so the verdict says "usually". | — |
| 2 | B01, B03 | No neuron can count on a particular partner, so features become sturdier | ✓ (mechanism as stated by the authors) | Hinton et al. 2012 (arXiv:1207.0580), "preventing co-adaptation of feature detectors"; Srivastava et al. 2014 §1. This is the authors' explanation, not something the demo measures. | — |
| 3 | B02 | Two hidden layers of 100 neurons, "over ten thousand weights" | ✓ executed | 1·100 + 100 + 100·100 + 100 + 100·1 + 1 = 10,401 | — |
| 4 | B02 | Without dropout (seed 0): training error 0.006, test error 0.58 | ✓ executed | 0.0063 / 0.5772 | — |
| 5 | B03 | Each hidden neuron is switched off with probability ½ at every step, with fresh draws each step | ✓ executed | `forward()` draws a new Bernoulli mask per step for each hidden unit. p = 0.5 is the rate Srivastava et al. recommend for hidden units. | — |
| 6 | B04 | out = m·h / (1 − p): kept outputs are divided by 1 − p so the average stays the same; at test time no mask and no division | ✓ | "Inverted dropout", the form used by common frameworks (PyTorch `nn.Dropout` scales by 1/(1 − p) during training and is the identity in eval mode). The 2014 paper instead scales the weights by the keep probability at test time; the two are equivalent in expectation. | — |
| 7 | B04 | h = 0.8, p = ½ → 1.6 or 0; the mean over 200,000 draws is 0.8 | ✓ executed | 0.80022; 50.01% kept | — |
| 8 | B05 | With dropout (seed 0): training error rises to 0.012, test error falls to 0.083 | ✓ executed | 0.0118 / 0.0832 | — |
| 9 | B05 | Across 10 datasets the median test error fell from 0.106 to 0.069, and dropout won on 7 of 10 | ✓ executed | Medians 0.1058 → 0.0692. No dropout won on seeds 1, 4 and 6, by small margins (0.064 vs 0.071, 0.067 vs 0.069, 0.055 vs 0.058). | — |
| 10 | B05 | First configuration (3,000 steps, lr 0.01) | disclosed | That run stopped before the unregularized network had memorized its points (median training error 0.010): dropout at ½ tied (0.0718 vs 0.0720) and won 5 of 10. The film uses the converged run (10,000 steps), and the change is logged in BUILD-LOG. The finding that dropout matters more when the network overfits more is consistent with Srivastava et al. 2014 §7. | — |
| 11 | B06 | Two hundred hidden neurons give 2²⁰⁰ possible thinned networks, sharing one set of weights | ✓ | Srivastava et al. 2014 §1: a network with n units gives 2ⁿ thinned networks with shared weights. 2²⁰⁰ ≈ 10⁶⁰. | — |
| 12 | B06 | At test time the full network stands in for the average of the thinned networks | ✓ (approximation) | The weight-scaling inference rule (Srivastava et al. 2014 §4; Goodfellow et al., *Deep Learning* §7.12). It is exact only for linear networks. | — |
| 13 | B06 | The full network lands within 0.033 of the average of 1,000 thinned networks, about a quarter of one thinned network's spread (0.14) | CORRECTED, ✓ executed | The first demo drew a fresh mask for every input point, so its "thinned networks" were not single networks (their curves were jagged) and gave 0.036. Fixed before render: one mask per hidden layer per thinned network, shared across all inputs. Now mean absolute gap 0.0333 vs spread 0.1413 → ratio 0.24. The averaged predictor scored better on test than the full network (0.065 vs 0.083 for seed 0): the shortcut is an approximation. Not claimed in the narration. | Narration "zero point zero three six … a quarter" → "zero point zero three three … about a quarter"; B06 audio re-recorded (the only narration change after approval) |
| 14 | B07 | Training error goes up with dropout, by design | ✓ executed | Median training error rises at every rate tested: 0.0066, 0.0085, 0.012, 0.017, 0.027, 0.135 | CORRECTED: the draft said "always goes up"; "always" was cut because the demo tests one task |
| 15 | B07 | From p = 0.1 to 0.7, median test error stayed around 0.07 | ✓ executed | 0.0701 / 0.0712 / 0.0692 / 0.0685 | — |
| 16 | B07 | At p = 0.9 the network underfits: test error 0.147, worse than no dropout (0.106) | ✓ executed | Median training error 0.135 at p = 0.9, far above the 0.04 noise floor, so the network can no longer fit even the training points | — |
| 17 | BHTF | Rubric: test error lower "on most seeds, but maybe not all" | ✓ | Matches the demo (7/10). The viewer's run uses five seeds, so any count from 0 to 5 is possible. | — |

**De-dating:** no model names, version numbers or dates appear in the narration.
