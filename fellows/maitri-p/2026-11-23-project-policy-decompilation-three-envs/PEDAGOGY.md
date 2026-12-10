# PEDAGOGY — policy-decompilation-three-envs

**Audience:** PM, fellows and early-career engineers.

**Goal:** the viewer leaves knowing that exactness held in three environments, why "planted rules" are the stronger test, and what evidence is still missing.

**Order and why:**
1. **Ask (B00):** last week's limit (one environment, one agent) sets this week's question.
2. **Training (B01):** reproducibility first, because the rest only counts if agents can be rebuilt. The bit-identical retrain is the proof.
3. **Planted (B02):** the strongest idea of the week, a test where the answer is known. It is placed before the results so the viewer trusts them.
4. **MountainCar (B03):** the struggle and the fix (scaling folded back into the weights). It shows that the exactness claim survives a practical training trick.
5. **Results (B04):** one chart of perfect games out of 100, tree vs certified in each environment. The contrast is visible at a glance.
6. **Limits (B05):** program size and missing evidence (intervals, held-out test, baselines), stated plainly.
7. **Next (B06), Your turn (B07):** next week's evidence plan; the viewer thinks through the known-answer test.

**Left out on purpose:**
- The piecewise planted rule's partial recovery.
- Rounding results.
- Closed-loop scores, which are in the work report or the repo.
