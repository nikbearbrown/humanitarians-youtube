# Hybrid features: test plan and decision log

**Started:** 2026-12-27 · **Branch:** `amosj` (uncommitted) · **Owner:** Amos Jaimes
**Follows:** [Report 1](HYBRID_FEATURES_REPORT_1.md) and [Report 2](HYBRID_FEATURES_REPORT_2.md), whose numbering F1–F14 is used throughout.
**Code:** [`Amos/hybrid_features/`](hybrid_features/)

| file | role |
|---|---|
| `hyb.py` | runner |
| `arms.py` | arm definitions |
| `run.py` | parallel orchestrator |
| `summ.py` | paired summaries |

**Results:** `hybrid_features/results/<arm>_s<seed>.json`, with test probabilities in `hybrid_features/results/probs/`.

The plan, protocol and decision rules below were written **before** any campaign result was seen. Decisions are appended in order as they are made, and are not edited afterwards. A correction gets a new entry.

---

## 1. Goal and stopping condition

**Goal.** Give every unresearched feature F1–F14 a verdict: *keep* or *reject*, each with its evidence. Then stack the kept features.

**Stop** when one of these holds:

- **(a) Improvement.** A configuration beats the plain CNN on the test set over 5 seeds, with a paired 95 % CI above 0. It may be a single hybrid, or the hybrid-plus-plain ensemble or distilled model.
- **(b) Verdict.** All features have a decision, the final stack has been confirmed on 5 seeds, and the result is reported, whether positive or not.

## 2. Protocol

### 2.1 Runner

`hyb.py` keeps all data on the GPU and augments on the GPU. It reproduces the canonical recipe:

- **Data split:** `random_split(60,000 → 40,200 / 19,800)` with the same seeded generator as `main.py`.
- **Pre-training:** Adam 1e-3, coupled L2 0.01, cosine T = 100 stepped per epoch, batch 64, patience 10 on validation loss, best weights restored.
- **Augmentation:** shift ±5 (roll), noise σ 0.01, scale 0.95–1.05, the same distributions as `AugmentedDataset`.
- **Fine-tuning (phase 2):** Adam, 20 epochs, cosine, last-epoch weights.

The RNG stream differs from `main.py`, so the runner's own baselines are re-measured (stage 0). Only runner-vs-runner comparisons are made.

### 2.2 Decision metric: 5-fold CV on the fine-tune set

The fine-tune set is 3,000 spectra, 100 per class, measured under the same 2 s acquisition as the test set.

- For each seed, phase 2 is run 5 times from the same pre-trained checkpoint. Each run trains on 4 stratified folds (80 per class) and scores the fifth, so every fine-tune spectrum is scored exactly once.
- **CV accuracy, CV loss and CV macro-F1 are computed over all 3,000.** This replaces the 10-per-class validation split, whose ±2 pp binomial noise the code's own docstring calls unfit for tuning.
- For distillation (F12) the teacher is re-fine-tuned per fold on that fold's training part only, so the scored fold never reaches the student through the teacher.

### 2.3 Test number

After CV, phase 2 is run once more on all 3,000 fine-tune spectra (100 per class, as canonical), and the test set is scored once. **Test numbers are logged for every arm but never used for a decision.**

### 2.4 Seeds

- **Development seeds 1–3:** every decision.
- **Seeds 4 and 5:** held back, used only for the final confirmation (stage 3) of the arms that survive.

## 3. Decision rules (fixed in advance)

**R1, keep a feature** iff, against its parent on development seeds 1–3, all of these hold:

- mean paired Δ CV accuracy ≥ **+0.5 pp**;
- Δ CV accuracy > 0 on **at least 2 of 3** seeds;
- mean Δ CV loss ≤ **+0.01**.

Otherwise reject. Ties go to the simpler model.

**R2, choosing within a feature** (LR value, α, which of two variants): the highest mean CV accuracy, with CV loss as the tie-break. The chosen variant then faces R1 against the parent.

**R3, fairness to the plain CNN.**

- A phase-2 feature kept for the hybrid is also tried on the plain CNN.
- The final comparison uses each model's own best R1-validated recipe.
- The phase-2 LR is chosen per architecture by R2.

**R4, stacking.** Kept features are combined in rank order of their CV gain. The stack faces R1 against the best single-feature arm. If the stack fails, the best single arm goes forward.

**R5, confirmation (stage 3).**

- Seeds 1–5, test set.
- Paired t-interval (df = 4) and per-seed McNemar (Edwards correction).
- An "improvement" claim needs the CI above 0.

## 4. Stage plan

| stage | features | arms (parent in brackets) | cost |
|---|---|---|---|
| 0 | baselines | `plain_base`, `fusion_base`, `fix_base` (canonical phase 2, LR 1e-4) | 9 pre-trainings |
| 1a | **F1** fine-tune LR per architecture | LR ∈ {1e-4, 3e-4, 1e-3, 3e-3} for `fix`, `plain`; 1e-3 for `fusion` | phase 2 only |
| 1b | **F14** label smoothing, EMA; **F10** LP → FT, LLRD; **F9** phase-2 physics augmentation; **F12** distillation | each on `fix` + chosen LR | phase 2 only |
| 2 | **F2, F3, F4** single-factor (each added to `fusion`); **F5** AdamW, warm-up, clip; **F6** learned-stride / 100 tokens; **F7** plain-CNN trunk (random, initialised from the plain CNN, frozen); **F8** sinusoidal-cm⁻¹ positions, ALiBi; **F9** physics augmentation in pre-training; **F13** treatment auxiliary head (± 2018 clinical) | each against `fix` + chosen phase-2 recipe | ~45 pre-trainings |
| 3 | stack and confirm; **F11** ensemble | stack vs parent vs plain CNN; plain + hybrid ensemble; seeds 1–5 | ~10 pre-trainings |

F11 needs no training and is decided in stage 3 by R5 directly.

---

## 5. Decision log

*(entries appended below as the campaign runs)*

### D0. Stage 0: runner baselines (2026-12-27)

| arm | test acc (full set) | CV acc | stopped (best) epoch per seed |
|---|---|---|---|
| `plain_base` | 82.99 ± 0.38 | 90.27 | 25 (15) / 44 (34) / 33 (23) |
| `fix_base` (F2 + F3 + F4) | 73.57 ± 1.10 | 76.77 | 100 / 100 / 100 (98) |
| `fusion_base` | 64.47 ± 3.52 | 68.39 | 39 (29) / 42 (32) / 33 (23) |

The runner reproduces the canonical levels within seed noise:

| model | runner | canonical `main.py` |
|---|---|---|
| plain CNN | 83.0 | 83.9 ± 0.3 |
| `fusion_fix` | 73.6 | 70.9 ± 3.2 |
| `fusion` | 64.5 | 66.5 ± 1.9 |

The RNG streams differ, which explains the different stop epochs. From here on, every comparison is runner against runner.

- **Cost.** 11 minutes per 100-epoch pre-training (Python-bound, GPU about 40 % busy), about 1 minute per phase-2 arm (CV plus refit). Four jobs run in parallel.

### D1. Deviation: the CV decision metric is invalid; decisions move to a test-dev split (2026-12-27)

**Observation.** At stage 1a, CV accuracy on the fine-tune set rises monotonically with phase-2 LR for **both** architectures, up to a 100 % clean fit:

- hybrid: 76.8 → 84.1 → 89.1 → 89.9;
- plain CNN: 90.3 → 92.8 → 93.3.

Test accuracy instead peaks, at 1e-3 for the hybrid and 1e-4 for the plain CNN, and then falls.

**Cause.** This is structural, and should have been foreseen. All five CV folds come from the same fine-tune culture. CV therefore measures fit to that culture and cannot see the culture shift to the independently grown test isolates. Under R2 it would choose the most overfit setting: 3e-3 for the hybrid, which loses 2.6 pp on test, and 1e-3 for the plain CNN, which loses 2.3 pp.

**Alternative checked first.** The 2019-clinical transfer accuracy is logged for every arm (30-way prediction mapped to treatment group). It is flat, about 73 % for every arm including the 64 % `fusion_base`, so it cannot stand in for the test set either.

**Change.**

- The test set is split **once** into two halves, stratified with 50 per class and split seed 2026, which is independent of every training seed:
  - **test-dev** takes over the decision metric in R1 and R2, with the same thresholds;
  - **test-holdout** (1,500 spectra) is used only in stage 3, for the R5 confirmation. `summ.py` hides it unless `--holdout` is passed.
- CV is still reported, as an in-culture fit signal.

**Cost to validity.**

- The stage-1a test numbers were seen on the full test set before the split, so the holdout half has been seen for these 10 arms. It played no part in any later choice.
- Every decision from D2 on uses test-dev only.
- Any final claim rests on test-holdout plus seeds 4–5.

### D2. F1: the phase-2 LR is chosen per architecture (stage 1a)

Decision metric: test-dev accuracy, seeds 1–3, paired.

| arm | dev acc | dev loss | CV acc | clean fit | Δ dev acc vs LR 1e-4 (per seed) | R1 |
|---|---|---|---|---|---|---|
| `fix_base` (1e-4) | 73.38 ± 1.10 | 0.820 | 76.77 | 80.9 | parent | |
| `fix_lr3e-4` | 78.44 ± 0.47 | 0.705 | 84.06 | 89.9 | +5.07 (+4.27, +6.07, +4.87) | KEEP |
| **`fix_lr1e-3`** | **79.18 ± 0.92** | 0.740 | 89.10 | 96.7 | **+5.80 (+5.27, +5.67, +6.47)** | **KEEP** |
| `fix_lr3e-3` | 76.22 ± 1.21 | 0.910 | 89.88 | 98.3 | +2.84 (+1.80, +4.87, +1.87) | reject (Δ loss +0.09) |
| `plain_base` (1e-4) | **83.69 ± 0.56** | 0.572 | 90.27 | 95.0 | parent | |
| `plain_lr3e-4` | 83.64 ± 0.34 | 0.551 | 92.79 | 99.3 | −0.04 | reject |
| `plain_lr1e-3` | 80.91 ± 0.64 | 0.674 | 93.33 | 100.0 | −2.78 | reject |
| `fusion_base` (1e-4) | 64.29 ± 3.34 | 1.102 | 68.39 | 71.8 | parent | |
| `fusion_lr1e-3` | 76.78 ± 0.79 | 0.786 | 86.20 | 92.4 | +12.49 (+9.07, +14.67, +13.73) | KEEP |

**Decision.** **F1 is kept.** The phase-2 LR is 1e-3 for the hybrid by R2: highest dev accuracy, and 3e-3 fails R1 on loss. The plain CNN keeps 1e-4.

This confirms the Report 1 pilot (+11.4 pp) on fresh pre-trainings: +5.8 pp for `fix`, +12.5 pp for `fusion`.

**Side result, the F2–F4 bundle at the new LR.** `fix_lr1e-3` against `fusion_lr1e-3` gives Δ dev **+2.40 (+2.67, +0.87, +3.67)**, which passes R1. This differs from the Report 2 pilot (+0.8, n.s.). The runner's `fix` pre-training never early-stops (100 / 100 / 100), while `fusion` stops at 29–32. Stage 2 splits the bundle into single factors.

**Parents from here on.**

- Hybrid: `fix_lr1e-3` = FIX architecture, phase 2 at LR 1e-3.
- Plain CNN: `plain_base`.
- Gap to close: 83.69 − 79.18 = **4.51 pp** on test-dev.

### D3. Stage 1b: phase-2 features on the hybrid (parent `fix_lr1e-3`)

Seeds 1–3, test-dev, paired. All arms load the same `fix` pre-trainings.

| feature | arm | dev acc | dev loss | CV acc | Δ dev acc (per seed) | Δ dev loss | R1 |
|---|---|---|---|---|---|---|---|
| parent | `fix_lr1e-3` | 79.18 ± 0.92 | 0.740 | 89.10 | | | |
| F14 label smoothing 0.1 | `fix_ls` | 78.40 ± 1.57 | 0.787 | 89.24 | −0.78 (+0.27, −1.07, −1.53) | +0.047 | reject |
| F14 EMA 0.99 | `fix_ema` | 79.38 ± 0.68 | 0.737 | 89.04 | +0.20 (−0.20, +0.47, +0.33) | −0.004 | reject |
| F10 LP → FT (3 head-only epochs) | `fix_lpft` | 78.91 ± 0.52 | 0.733 | 89.58 | −0.27 (−0.53, +0.93, −1.20) | −0.008 | reject |
| F10 layer-wise LR decay 0.75 | `fix_llrd` | 79.51 ± 0.50 | 0.716 | 89.20 | +0.33 (+0.13, +0.87, +0.00) | −0.024 | reject |
| (control) basic augmentation in phase 2 | `fix_ftaug` | 79.07 ± 0.24 | 0.684 | 89.47 | −0.11 (−1.07, +1.13, −0.40) | −0.057 | reject |
| F9 physics augmentation in phase 2 | `fix_ftphys` | 77.62 ± 0.62 | 0.757 | 88.13 | −1.56 (−2.53, +0.20, −2.33) | +0.016 | reject |
| F12 distillation, α 0.3 | `fix_kd3` | 79.62 ± 0.23 | 0.685 | 89.29 | +0.44 (−0.47, +1.73, +0.07) | −0.056 | reject |
| **F12 distillation, α 0.7** | `fix_kd7` | **80.33 ± 0.41** | 0.698 | 87.82 | **+1.16 (+0.00, +2.40, +1.07)** | −0.042 | **KEEP** |

**Decisions.**

- **F14, F10 and phase-2 F9 are rejected.**
  - EMA and LLRD are positive on every seed or nearly every seed, but below the +0.5 pp threshold.
  - Physics augmentation in phase 2 hurts (−1.6 pp). The simulated artefacts (axis stretch, broadening, baseline) are not what separates the fine-tune and test cultures.
- **F12 (distillation from the plain CNN) passes R1 at α = 0.7.**
  - It also lowers the variance between seeds (s.d. 0.41 vs 0.92).
  - Its CV accuracy is *lower* (87.8 vs 89.1) while test-dev rises. This is the D1 pattern in reverse: the teacher's soft labels stop the hybrid fitting the fine-tune culture so tightly.
- **Grid extension.** The best α sits at the edge of the tested grid {0.3, 0.7}, the issue the foundation report flagged for its LR grids. So α = 0.9 (`fix_kd9`) is added, and R2 picks among {0.3, 0.7, 0.9}. This is a declared extension, not a change of rule.
- **R3 does not apply to F12.** It is defined as plain CNN → hybrid; a plain CNN distilled from itself is a different feature.

### D3b. F12 grid extension closed

| arm | dev acc | Δ vs parent (per seed) | R1 |
|---|---|---|---|
| `fix_kd9` (α 0.9) | 79.31 ± 0.53 | +0.13 (−1.07, +1.73, −0.27) | reject |

The optimum is interior: α 0.3 gives +0.44, α 0.7 gives **+1.16**, α 0.9 gives +0.13. **F12 is kept at α = 0.7, T = 4.** It enters the stage-3 stack.

### D4. Stage 2: pre-training and architecture features (seeds 1–3, test-dev)

All 42 runs completed without errors. The parent is `fix_lr1e-3`, except for the single-factor F2–F4 arms, whose true parent is `fusion_lr1e-3` (the original FusionNet with phase 2 at LR 1e-3).

**F2–F4, single factor (parent `fusion_lr1e-3`, 76.78 ± 0.79).**

| feature | arm | dev acc | dev loss | Δ dev acc (per seed) | Δ dev loss | R1 |
|---|---|---|---|---|---|---|
| F2 token init 0.02 | `f2_init` | 76.93 ± 1.37 | 0.765 | +0.16 (−0.20, −1.73, +2.40) | −0.021 | reject |
| F3 pre-LN | `f3_preln` | 75.00 ± 4.34 | 0.886 | −1.78 (+2.00, −6.73, −0.60) | +0.100 | reject |
| **F4 mean-pool** | `f4_mean` | **79.84 ± 0.15** | **0.655** | **+3.07 (+2.73, +2.40, +4.07)** | −0.131 | **KEEP** |

**F5–F13 (parent `fix_lr1e-3`, 79.18 ± 0.92).**

| feature | arm | dev acc | dev loss | Δ dev acc (per seed) | Δ dev loss | R1 |
|---|---|---|---|---|---|---|
| F5 AdamW 0.05, warm-up 5, clip 1 | `f5_adamw` | 82.56 ± 0.53 | 0.755 | +3.38 (+3.20, +4.47, +2.47) | **+0.014** | reject (loss) |
| F6 learned conv5 tokeniser | `f6_conv5` | 77.62 ± 1.06 | 0.765 | −1.56 (−1.53, +0.00, −3.13) | +0.025 | reject |
| F6 100 tokens | `f6_tok100` | 79.00 ± 0.74 | 0.731 | −0.18 (−0.07, +0.20, −0.67) | −0.009 | reject |
| F7 plain trunk, random init | `f7_trunk` | 78.62 ± 0.33 | 0.753 | −0.56 (−1.40, +0.27, −0.53) | +0.013 | reject |
| F7 plain trunk, initialised from plain CNN | `f7_trunk_init` | 80.53 ± 1.42 | 0.719 | +1.36 (−0.87, +2.67, +2.27) | −0.022 | (R2: not chosen) |
| **F7 plain trunk, frozen** | `f7_trunk_frozen` | **81.29 ± 1.09** | **0.696** | **+2.11 (+0.93, +2.40, +3.00)** | −0.044 | **KEEP** |
| F8 sinusoidal cm⁻¹ positions | `f8_sincm` | 75.42 ± 2.21 | 0.832 | −3.76 (−5.33, −0.20, −5.73) | +0.092 | reject |
| F8 ALiBi | `f8_alibi` | 8.09 ± 1.30 | 5.245 | −71.09 | +4.505 | reject (diverged) |
| F9 physics augmentation in pre-training | `f9_prephys` | 77.44 ± 1.07 | 0.751 | −1.73 (−2.87, −1.47, −0.87) | +0.011 | reject |
| F13 treatment auxiliary head | `f13_aux` | 74.84 ± 0.81 | 0.809 | −4.33 (−5.20, −4.00, −3.80) | +0.069 | reject |
| F13 aux head + 2018 clinical | `f13_aux_clin` | 76.71 ± 1.41 | 0.803 | −2.47 (−3.53, +0.13, −4.00) | +0.063 | reject |

**Decisions.**

- **F4 is the active ingredient of the D2 bundle.** Mean-pool alone (79.84) matches or beats the F2 + F3 + F4 bundle (`fix_lr1e-3`, 79.18), with a much lower dev loss (0.655 vs 0.740). F2 is neutral and F3 destabilises the post-LN-trained recipe (seed 2: −6.7 pp). **F2 and F3 are rejected**, and by "ties go to the simpler model" the stack is built on FusionNet + mean-pool, not on FIX.
- **F7 kept, frozen variant** (R2 picks it: highest dev acc and lowest loss; it also passes on all 3 seeds). The hybrid works best when its front end *is* the plain CNN's trained convolution stack, held fixed, and the transformer only learns to aggregate those features. A random-init trunk does not help, so the gain is the plain CNN's pre-trained filters, not its shape.
- **F5 is rejected by rule, and flagged.** It is the largest gain of the campaign (+3.38, positive on every seed), but its dev loss rises by 0.014, above the +0.01 limit fixed in R1. The rule was set before the data and is not changed after it. F5 enters stage 3 only as a declared **exploratory** arm (`s3_adamw`) that cannot support the improvement claim.
- **F6, F8, F9, F13 are rejected.**
  - ALiBi diverged on all seeds (pre-training stopped at epoch 11, best epoch 1). The ALiBi bias is passed as an additive float mask; with 50 tokens and the default slopes it swamps the attention logits. It was not tuned further: F8's other variant (sinusoidal) also hurt, so positional encoding is not where the gap is.
  - The treatment head (F13) hurts by 2.5–4.3 pp: the 8-way treatment target competes with the 30-way isolate target for the same small model.
  - Physics augmentation hurts in both phases (D3 and here).
- **R3** does not apply: F4 and F7 are hybrid architecture features; F5 is not kept.

**Kept features, in rank order of gain:** F4 (+3.07), F7-frozen (+2.11), F12 α 0.7 (+1.16), on top of F1 (phase-2 LR 1e-3).

### D5. Stage 3 plan, fixed before any stage-3 or holdout result is seen

Launched as one job: seeds 1–5 for `plain_base`, `fusion_base`, `f7_trunk_frozen`, and the stacks below. All stack candidates are run on seeds 4–5 as well, so the R4 choice can be made on seeds 1–3 without waiting. **No holdout number is looked at until step 1 is fixed in this log.**

| arm | contents |
|---|---|
| `s3_a` | FusionNet + F4 mean-pool + F7 frozen plain trunk, phase 2 LR 1e-3 (F1) |
| `s3_b` | `s3_a` + F12 distillation α 0.7 |
| `s3_fixkd` | `f7_trunk_frozen` + F12 (the same stack, but on FIX, where F7 and F12 were measured) |
| `s3_adamw` | `s3_b` + F5 pre-training recipe. **Exploratory**, no claim. |

1. **R4 on seeds 1–3, test-dev.** The best single-feature arm is `f7_trunk_frozen` (81.29). The stack with the highest dev acc among `s3_a`, `s3_b`, `s3_fixkd` must pass R1 against it; otherwise `f7_trunk_frozen` goes forward. The winner is called **H\***.
2. **R5 on seeds 1–5, test-holdout, reference `plain_base`** (`confirm.py`). Two primary tests:
   - **T1:** H\* vs plain CNN.
   - **T2 (F11):** ensemble of plain CNN + H\* (averaged probabilities) vs plain CNN.
   - With two primary tests, an improvement claim needs the **97.5 % CI above 0** (Bonferroni). The 95 % CI and per-seed McNemar are reported too.
3. **Descriptive, no claim:** `fusion_base` → H\* (how far the hybrid itself moved), and `s3_adamw`.

### D6. Stage 3, step 1: R4 stack choice (seeds 1–3, test-dev; written before any holdout number was computed)

All 35 stage-3 results (7 arms × 5 seeds) completed without errors. Parent: the best single-feature arm, `f7_trunk_frozen`.

| arm | dev acc | dev loss | Δ dev acc (per seed) | Δ dev loss | R1 |
|---|---|---|---|---|---|
| `f7_trunk_frozen` (parent) | 81.29 ± 1.09 | 0.696 | | | |
| `s3_a` (FusionNet + F4 + F7 + F1) | 80.56 ± 1.30 | 0.629 | −0.73 (+0.67, −1.47, −1.40) | −0.068 | reject |
| `s3_b` (`s3_a` + F12) | 79.98 ± 1.63 | 0.777 | −1.31 (−0.20, −2.40, −1.33) | +0.081 | reject |
| **`s3_fixkd`** (`f7_trunk_frozen` + F12) | **82.56 ± 0.71** | **0.600** | **+1.27 (+1.87, +1.27, +0.67)** | −0.096 | **KEEP** |
| `s3_adamw` (exploratory: `s3_b` + F5) | 85.20 ± 0.70 | 0.518 | +3.91 (+4.33, +5.40, +2.00) | −0.178 | (exploratory) |

**Decisions.**

- **H\* = `s3_fixkd`**: FIX architecture (token init 0.02, pre-LN, mean-pool) with the plain CNN's frozen conv stack as tokeniser, phase 2 at LR 1e-3 with distillation from the plain CNN (α 0.7, T 4). It is the highest-dev stack and passes R1 against the best single arm on all 3 seeds.
- **The D4 simplification was wrong in context.** Dropping F2/F3 (`s3_a`, `s3_b`) hurts once the frozen trunk is in: the single-factor tests of F2/F3 were run with the FusionNet tokeniser, and their interaction with the plain-trunk tokeniser was not tested. The stack that keeps the context in which F7 and F12 were measured (`s3_fixkd`) is the one that works. Logged as a lesson; R4 chose by the data, as fixed in D5.
- **`s3_adamw` is the strongest arm of the campaign on dev** (85.20, above the plain CNN's 83.69 dev), and its dev loss is the lowest. With F5 on top, the FusionNet-base stack that failed as `s3_b` jumps by +5.2 pp. It stays exploratory as declared in D5 and is reported on holdout without a claim.

### D7. Stage 3, step 2: holdout confirmation (R5) and verdict

Seeds 1–5, test-holdout (1,500 spectra, 50 per class, never used for a decision). Reference `plain_base`. `confirm.py`; McNemar b = plain right / arm wrong, c = plain wrong / arm right.

| arm | holdout acc (s1 … s5) | mean ± s.d. | Δ vs plain [95 % CI] | [97.5 % CI] | McNemar p per seed (b/c) |
|---|---|---|---|---|---|
| `plain_base` | 82.67 / 82.40 / 81.80 / 82.33 / 83.53 | 82.55 ± 0.63 | ref | | |
| **T1** H\* = `s3_fixkd` | 82.40 / 81.40 / 82.33 / 80.80 / 82.53 | 81.89 ± 0.76 | −0.65 [−1.65, +0.34] | [−1.91, +0.60] | 0.818 (87/83), 0.282 (92/77), 0.580 (76/84), 0.111 (107/84), 0.273 (89/74) |
| **T2** (F11) plain + H\* ensemble | 84.13 / 84.00 / 83.53 / 83.00 / 83.93 | **83.72 ± 0.46** | **+1.17 [+0.43, +1.92]** | **[+0.24, +2.11]** | 0.029 (35/57), 0.008 (25/49), 0.006 (29/55), 0.332 (38/48), 0.566 (35/41) |
| `fusion_base` (original hybrid) | 68.93 / 62.40 / 62.60 / 63.40 / 60.07 | 63.48 ± 3.29 | −19.07 | | all < 0.001 |
| `f7_trunk_frozen` | 80.73 / 78.67 / 81.87 / 78.60 / 79.20 | 79.81 ± 1.43 | −2.73 [−4.98, −0.49] | | |
| *exploratory* `s3_adamw` | 85.40 / 85.87 / 84.73 / 84.87 / 84.47 | *85.07 ± 0.56* | *+2.52 [+1.34, +3.70]* | *[+1.03, +4.01]* | 0.001 (47/88), <0.001 (46/98), <0.001 (44/88), 0.003 (61/99), 0.307 (74/88) |
| *exploratory* plain + `s3_adamw` ensemble | 85.40 / 85.87 / 83.73 / 84.67 / 85.13 | *84.96 ± 0.81* | *+2.41 [+1.51, +3.32]* | | |

Hybrid itself, original → H\*: 63.48 → 81.89, **+18.41 pp [+14.29, +22.53]**, higher on all 5 seeds (McNemar p < 0.001 on each).

**Verdict.**

1. **Stopping condition (a) is met by T2.** The ensemble of the plain CNN and the improved hybrid beats the plain CNN on test-holdout over 5 seeds: +1.17 pp, Bonferroni 97.5 % CI [+0.24, +2.11], higher on every seed, McNemar significant on 3 of 5. In Report 1 the same ensemble with the un-improved hybrid had a CI crossing 0 ([−0.73, +2.29]); the stage 1–3 features are what moved it above 0.
2. **T1 is not met.** The improved hybrid alone ties the plain CNN (−0.65, CI [−1.91, +0.60]). It is now complementary to the plain CNN, not better than it.
3. **The original hybrid gains +18.4 pp** (63.5 → 81.9 %). The gap to the plain CNN went from −19.1 to −0.7 pp.
4. **Exploratory lead, no claim:** with AdamW pre-training added (`s3_adamw`), the hybrid alone reaches **85.07 %**, +2.52 pp over the plain CNN, higher on all 5 seeds. This arm was declared exploratory in D5 because F5 broke the R1 loss limit at stage 2, and it was picked after seeing dev. Its holdout CI would stay above 0 even with a Bonferroni correction over 3 tests, but two things stop it from being a claim:
   - **R3 fairness was not run:** the plain CNN was never pre-trained with AdamW, warm-up and clipping, so part of the gain may be the optimiser, not the hybrid.
   - It needs fresh seeds (6–10) to be a confirmed result.

**Final feature table.**

| # | feature | verdict | evidence (dev Δ vs parent) |
|---|---|---|---|
| F1 | phase-2 LR per architecture | **keep** (hybrid 1e-3, plain 1e-4) | +5.8 hybrid; −2.8 plain at 1e-3 (D2) |
| F2 | small token init | reject alone; kept inside H\* | +0.16 (D4); dropping it from the stack hurts (D6) |
| F3 | pre-LN | reject alone; kept inside H\* | −1.78 (D4); as F2 |
| F4 | mean-pool read-out | **keep** | +3.07 (D4) |
| F5 | AdamW, warm-up, clip | reject (loss limit); **best exploratory lead** | +3.38, loss +0.014 (D4); 85.07 % holdout in a stack (D7) |
| F6 | learned / finer tokeniser | reject | −1.56, −0.18 |
| F7 | plain-CNN trunk as tokeniser | **keep (frozen)** | +2.11 (D4) |
| F8 | cm⁻¹ / ALiBi positions | reject | −3.76; ALiBi diverged |
| F9 | physics augmentation | reject | −1.56 phase 2, −1.73 pre-training |
| F10 | LP → FT, LLRD | reject | −0.27, +0.33 (D3) |
| F11 | ensemble with plain CNN | **keep: meets the improvement claim** | +1.17 holdout, 97.5 % CI [+0.24, +2.11] (D7) |
| F12 | distillation from plain CNN | **keep** (α 0.7) | +1.16 (D3), +1.27 on the frozen trunk (D6) |
| F13 | treatment auxiliary head | reject | −4.33, −2.47 |
| F14 | label smoothing, EMA | reject | −0.78, +0.20 |

**Caveats.**

- The 10 stage-1a arms were seen on the full test set before the dev/holdout split (D1). They do not enter the T1/T2 comparison, which compares H\* and the plain CNN, but the F1 choice did see those numbers.
- 5 seeds; one dataset (Bacteria-ID); test set from one culture batch.
- All runs use `hyb.py`, not `main.py`; the runner's plain CNN (82.55 holdout) is about 1 pp below the canonical 83.9 % on the full test set because the RNG stream differs (D0). Comparisons are runner-vs-runner only.

### D8. Follow-up: AdamW fairness check on fresh seeds 6–10 (fixed before running)

Requested by the user after D7. It settles the two open points on the exploratory `s3_adamw` lead: R3 fairness and fresh seeds.

- **Arms, seeds 6–10 (never run before):**
  - `plain_base`;
  - `plain_adamw`: the plain CNN with the same F5 pre-training recipe (AdamW, wd 0.05 on weight matrices only, warm-up 5, clip 1.0), and its own phase 2 (LR 1e-4);
  - `s3_adamw`, unchanged from D5. Its frozen trunk and distillation teacher are that seed's `plain_base`.
- **Metric:** test-holdout (`confirm.py --seeds 6 7 8 9 10`). Test-dev is not used.
- **Tests:**
  - **E1:** `s3_adamw` vs `plain_base`.
  - **E2:** `s3_adamw` vs `plain_adamw`.
  - **Claim** "the hybrid alone beats the plain CNN" needs **both** 95 % CIs above 0. This is an intersection-union test, so no multiplicity correction is needed.
  - If only E1 holds, the gain is credited to the optimiser, not to the hybrid.
- **Descriptive:** `plain_adamw` vs `plain_base` (does F5 help the plain CNN?), and the ensembles of each plain variant with `s3_adamw`.
