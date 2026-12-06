# FACTCHECK — confidence-scores-accuracy

Status: **GATE F — PASS.** This reel makes a real, substantive claim
about how model confidence scores relate (and fail to relate) to actual
correctness — this gets a genuine accuracy pass, not just a "no real
product named" check.

| # | Beat | Claim (as spoken) | Verdict | Source / derivation | Fix if needed |
|---|---|---|---|---|---|
| 1 | B01 | "Some AI systems output a number alongside their answer — a confidence score, claiming how sure the model is. But that number comes from the model's own internal signal, not an external check against the actual truth." | ✓ PASS — accurate, standard ML concept | Accurate: confidence or probability scores surfaced by AI systems are typically derived from the model's own internal computation (e.g., output probabilities, token likelihoods, or a separately trained scoring head) — they are self-reported signals, not the result of an independent verification process checking the answer against ground truth. This is a standard, well-documented property discussed in machine-learning literature under "model calibration" | — |
| 2 | B02 | "A model can be 95% confident and wrong, or 60% confident and right. Confidence measures how certain the pattern-matching felt in the moment — not whether it actually landed on the correct answer." | ✓ PASS — accurate, well-documented phenomenon | Accurate: models are often "miscalibrated," meaning stated confidence does not reliably track actual accuracy — high-confidence errors and lower-confidence correct answers are both well-documented, commonly discussed failure modes in AI evaluation literature. The specific percentages (95%, 60%) are used illustratively to demonstrate decoupling, not as a claim about any real system's measured calibration curve | — |
| 3 | B03 | "A high confidence score is a hint, not a guarantee. Treat it as one signal worth weighing, not as proof on its own." | ✓ PASS — the reel's thesis, directly supported by rows 1-2 | A fair, accurate design recommendation — correctly frames confidence as informative-but-insufficient evidence, rather than claiming confidence scores are useless or that they should be ignored entirely | — |
| 4 | B04 | "Why Confidence Scores Aren't the Same as Being Right." | N/A — title restate | No new factual content | — |

## Open items blocking Gate F sign-off

None. The core claim (self-reported confidence scores are not the same
as an external correctness check, and models can be miscalibrated in
either direction) is standard, well-established machine-learning
knowledge, not an obscure or speculative claim. No specific product,
vendor, or real measured accuracy/confidence statistic is cited anywhere
in the script or visuals — the "95%" and "60%" figures are generic,
illustrative percentages used to demonstrate decoupling, never a real
system's actual calibration data.

## Scope note (not a correction, for reference)

This reel is explicitly scoped as distinct from `high-stakes-ai-rules`,
which covers a general principle about error stakes varying by domain
(medical, legal, etc.). This reel is narrower and mechanism-focused: it
explains specifically why a confidence NUMBER itself is not a reliable
proxy for correctness, regardless of domain or stakes.
