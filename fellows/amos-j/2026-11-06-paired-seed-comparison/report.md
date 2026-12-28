# Foundation model A: paired comparison of base vs small — different mistakes, same accuracy

**Branch:** `amosj` · **Base results commit:** `a85ba27`

This report looks at **how** two models were judged different or not: the paired, per-seed statistics behind the base (14.6M parameters) vs small (5.0M parameters) comparison of foundation model A. Only the model size differs between the two runs. The corpus, pretraining and adaptation settings, learning-rate grids, seeds and test sets are identical.

---

## 1. Summary

1. **The comparison is paired.** Both models were scored on the same test spectra (checked: the `y_test.npy` files are identical), so they can be compared spectrum by spectrum and seed by seed instead of average against average.
2. **Two tests answer two different questions.** McNemar asks, per seed, whether the two models' mistakes differ. The bootstrap asks whether one model gets more right across seeds and spectra.
3. **They can disagree, and both be right.** On T2 from scratch, one seed gives McNemar p = 1.2e-13, yet the 5-seed interval for the accuracy gap is [−3.25, +0.47] and crosses 0. The models get different spectra wrong, but the wins and losses roughly cancel. **Different is not the same as better.**
4. **The pattern repeats across the table**: small single-seed p-values beside intervals that cross 0.
5. **Seeds matter.** The one clear base win (T1, LoRA) comes mostly from two of five seeds. Resampling seeds as well as spectra is what keeps a lucky seed from looking like a real effect.

---

## 2. Method

- **Pairing:** seed *k* of base is paired with seed *k* of small, on the same test spectra. T1 has 3,000 test spectra (30 classes); T2 has 2,500 (the 2019 clinical set, 5 classes).
- **diff:** base − small accuracy, averaged over the 5 seeds.
- **Bootstrap CI:** a 95% interval that resamples seeds and test spectra together (`foundation.stats.bootstrap_diff`, 10,000 resamples). It asks: *does one model get more right, and would that gap survive a different run?*
- **McNemar:** an exact per-seed test on the spectra where the two models disagree (`foundation.stats.mcnemar`). It asks: *do their mistakes differ?*
- **Verdict:** a winner is called only when the bootstrap CI excludes 0.

Arms: S = from scratch (no pretraining), LP = linear probe, B1 = full fine-tune, B2 = LoRA.

---

## 3. Results

| task | arm | diff (points) | 95% CI | verdict | McNemar p per seed (1–5) |
|---|---|---|---|---|---|
| T1 | S | +0.36 | [−1.07, +1.85] | no clear difference | 0.385, 0.0326, 0.0516, 5.8e-05, 0.0721 |
| T1 | LP | −0.14 | [−1.35, +1.09] | no clear difference | 0.26, 1, 0.415, 0.879, 0.611 |
| T1 | B1 | −0.26 | [−1.59, +1.04] | no clear difference | 0.193, 0.437, 0.0035, 0.383, 0.0214 |
| T1 | **B2** | **+1.57** | **[+0.10, +3.14]** | **base better** | 3.0e-07, 0.899, 0.441, 0.462, 1.1e-10 |
| T2 | S | −1.35 | [−3.25, +0.47] | no clear difference | 0.0124, 1.2e-13, 9.4e-05, 0.452, 0.0598 |
| T2 | LP | +1.10 | [−0.20, +2.43] | no clear difference | 0.891, 0.00088, 0.104, 1.5e-05, 0.619 |
| T2 | B1 | −0.01 | [−1.03, +0.98] | no clear difference | 0.478, 0.935, 0.0654, 0.0424, 0.171 |
| T2 | **B2** | **−1.38** | **[−2.36, −0.30]** | **small better** | 4.5e-04, 0.014, 1.1e-06, 3.8e-04, 0.407 |

### 3.1 The puzzle: T2, from scratch

One seed gives a McNemar p-value of 1.2e-13, smaller than one in a trillion. Across all five seeds, though, the accuracy gap's 95% CI is [−3.25, +0.47]. It crosses 0, so there is no clear winner.

Both results hold at once. The two models get **different** spectra wrong, so McNemar sees a real difference in their mistakes. But neither makes **fewer** mistakes overall, so the bootstrap finds no accuracy gap.

### 3.2 Not a one-off

The same pattern — small single-seed p-values next to a 5-seed CI that crosses 0 — appears in:
- T1 S (p = 5.8e-05 on seed 4; CI [−1.07, +1.85]);
- T2 LP (p = 0.00088 and 1.5e-05; CI [−0.20, +2.43]);
- B1, the full fine-tune (T1: p = 0.0035 and 0.0214; T2: p = 0.0424; both CIs cross 0).

### 3.3 Seed detail

- **T1 B2, the one clear win for base**, comes mostly from two seeds: seed 1 (85.2 vs 82.0) and seed 5 (84.9 vs 81.3). On seeds 2–4 the two models are level.
- **T2 B2:** small is ahead on seeds 1–4, and base is ahead only on seed 5.

Resampling spectra from a single seed would make a lucky seed look like a real effect. Resampling seeds and spectra together asks the harder question: would this gap survive a different run?

---

## 4. Recipe for comparing two models

1. Score both models on the same test set, and check that it really is the same.
2. Pair them example by example (and seed by seed).
3. Use McNemar to see whether their mistakes differ.
4. Use a bootstrap over seeds and examples to see whether one is better.
5. Call a winner only when that interval excludes 0.

---

## 5. Caution

These paired base-vs-small statistics were computed afterwards. They use the same functions as the official results, but they were not among the pre-registered questions. Treat them as a careful second look, not a pre-registered test.

## Reproduce

The paired numbers come from `bootstrap_diff(base_correct, small_correct)` and `mcnemar` in `foundation/stats.py`. Both are computed on the per-seed predictions saved in `foundation/runs/{adapt,adapt_base}/final_test/<task>/<arm>_seed<k>.npy`.
