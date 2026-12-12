# FACTCHECK — Cross-Entropy Loss, How a Model Gets Graded

Verdicts: ✓ verified · minor (true with a qualifier) · CORRECTED (was wrong in draft, fixed) · WRONG.
"Executed" means the number was produced by `demo/ce_demo.py`; the run is in `demo/RUN-LOG.txt`.
Script hash: sha256 `186e2d8e…01ab`. Evidence hash: `92dfd16c…` (two consecutive runs byte-identical).
All logs are natural logs (nats).

| # | Beat | Claim | Verdict | Source / check | Fix |
|---|---|---|---|---|---|
| 1 | B01, BVDT | Training shrinks a loss that scores the probability on the right answer, not a count of right and wrong | ✓ | Cross-entropy / negative log-likelihood is the standard training loss for classifiers and language models (Goodfellow, Bengio & Courville, *Deep Learning* §5.5, §6.2.1.1). Accuracy is not differentiable, so it is not what gradient descent lowers. | — |
| 2 | B02 | With a one-hot target, cross-entropy depends only on the probability given to the right answer; how the wrong answers split is ignored | ✓ | −Σₖ yₖ ln pₖ = −ln p_correct when y is one-hot. | — |
| 3 | B02 | Example split: mat 0.7, sofa 0.2, moon 0.1 | ✓ (illustrative) | Chosen numbers for a teaching example, not output from a real language model. The narration says "the model … spreads its belief", which describes the example, not a measured model. | — |
| 4 | B03 | L = −ln p; certainty on the truth costs 0; the cost has no upper limit as p → 0 | ✓ | −ln 1 = 0; −ln p → ∞ as p → 0⁺. | — |
| 5 | B03 | −ln 0.7 = 0.357 | ✓ executed | 0.3567 | — |
| 6 | B04 | p = 0.9 → 0.105; p = 1/3 → 1.099; p = 0.01 → 4.605 | ✓ executed | 0.1054 / 1.0986 / 4.6052 | — |
| 7 | B04 | The confident-wrong loss is "about forty-four times" the confident-right one | ✓ executed | 4.6052 / 0.1054 = 43.71 | — |
| 8 | B05 | Squared error summed over the three probabilities "can never go above two" | ✓ | Σₖ (pₖ − yₖ)² ≤ (1 − p_c)² + Σ_{k≠c} pₖ² ≤ 1 + 1 = 2. The on-screen curve splits the leftover probability evenly over the two wrong words, so it peaks at 1.5. | — |
| 9 | B05 | For p = (0.01, 0.98, 0.01) with the right word first, cross-entropy's slope on the right word's score (logit) is 0.99 in size; squared error's is 0.039 | ✓ executed | ∂CE/∂z = p − y → −0.99. ∂Σ(p−y)²/∂z = Jᵀ·2(p − y) with J the softmax Jacobian → −0.0388. Both checked against finite differences to 1e-6. | — |
| 10 | B05 | "more than twenty-five times smaller" | CORRECTED | Draft said "about twenty-five times". The executed ratio is 25.5, so the narration says "more than twenty-five times" and the chip shows × 25.5. | Narration and chip changed before audio |
| 11 | B05 | Squared error learns slowly exactly when a softmax/sigmoid output is confidently wrong | ✓ | The saturation argument: Goodfellow et al. §6.2.2.2–6.2.2.3; Nielsen, *Neural Networks and Deep Learning*, ch. 3 ("the learning slowdown"). | — |
| 12 | B06 | 150 points, 3 classes; a model that starts knowing nothing scores exactly ln 3 = 1.099 | ✓ executed | Weights start at zero, so every prediction is (1/3, 1/3, 1/3) and the loss is ln 3. The demo asserts |loss₀ − ln 3| < 1e-12. | — |
| 13 | B06 | "Gradient descent lowers it every step" | ✓ executed | The demo asserts the full-batch loss never rises over the 300 steps (lr 0.5). | — |
| 14 | B06 | By step 24 accuracy settles near 85% | ✓ executed | Final accuracy 0.853. From step 24 on, accuracy stays within one point (1/150) of that value. | — |
| 15 | B06 | The loss keeps falling after that: 0.37 → 0.34 | ✓ executed | 0.3742 at step 24, 0.3384 at step 300 | — |
| 16 | B07 | The surest point, relabelled to its least likely class, gets probability about 1 in 76,000 | ✓ executed | p = 1.309 × 10⁻⁵ → 1/p = 76,389. | CORRECTED in draft from "seventy-seven thousand" (a rounding slip caught by the make_sheet assert) |
| 17 | B07 | That point's loss is 11.2, "as much as a hundred and eighty typical points", 18% of the total | ✓ executed | 11.244; median per-point loss 0.0621 → 181 typical points; 18.1% of the total after the flip | — |
| 18 | BVDT | "A model that knows nothing scores the log of the number of choices" | ✓ | Uniform prediction over K choices gives −ln(1/K) = ln K. For K = 3, ln 3 (B06). | — |
| 19 | BHTF | Rubric: the step-0 loss is ln 3 ≈ 1.1 | minor | True when the weights start at zero (or produce uniform predictions). Random small initial weights give a value near 1.1 but not exactly ln 3. The rubric says "about one point one", and the narration tells the viewer to ask Claude why if it isn't. | — |

| 20 | BVDT | "…and it has no upper limit"; "…so clean labels matter" (verdict lines lengthened after the first 4K run) | ✓ | −ln p → ∞ as p → 0 (#4). "Clean labels matter" is the practical reading of B07's executed result (#17): one flipped label carried 18% of the loss. | Lines lengthened to fix a GATE V fill failure; BVDT re-recorded |

**De-dating:** no model names, version numbers or dates appear in the narration.
