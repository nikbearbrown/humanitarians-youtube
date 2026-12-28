# Does Ensembling Help a Small 3D CNN for Glaucoma Detection from OCT? A Pre-Specified, Patient-Grouped Evaluation

December 20, 2026

**Sakshi K.** ([@SakshiKodre](https://github.com/SakshiKodre)) — Northeastern University, Boston, MA, USA

## Abstract

Ensembling a deep model with simpler models improved glaucoma detection from optic-nerve-head OCT volumes only when the search covered all candidate members together; a narrower search could not show a gain. We used a public set of 1,110 Cirrus OCT volumes (847 glaucoma, 263 healthy) with patient-level 5-fold cross-validation. Candidate members were a small 3D CNN (about 0.22 million parameters), logistic regression on hand-crafted intensity features, a brightness-only baseline, and a random forest, gradient-boosted trees and a linear model on 546 features. Ensembles were judged with a pre-specified protocol: AUC as the deciding measure, a minimum worthwhile gain of 0.01 set before training, a recipe locked on development folds, and one scoring of an untouched holdout with a patient-grouped bootstrap. Blending the CNN with logistic regression on one holdout gave +0.013 AUC (95% interval −0.016 to +0.045; not shown). Searching all six members on a fresh holdout fold selected an equal-weight average of the CNN and logistic regression: AUC 0.937 vs 0.906 for the best single member (+0.031, 95% interval +0.004 to +0.062), clearing the pre-set bar. A zero-shot 7B vision-language model scored AUC 0.43. The CNN ranks eyes well but is poorly calibrated across folds, so a cutoff chosen on development folds did not transfer.

## 1. Introduction

Glaucoma damages the optic nerve and is a leading cause of irreversible blindness. Optical coherence tomography (OCT) images the optic nerve head in 3D, and Maetschke et al. showed that a 3D convolutional neural network (CNN) can classify raw, unsegmented OCT volumes, reaching a test AUC of 0.94 against 0.89 for the best feature-based method \[1\].

Ensembles, which combine the predictions of several models, are a common way to add a few points of accuracy. With roughly a thousand scans, however, a small gain is easy to see and hard to prove: scans from the same patient are correlated, holdout sets are small, and repeated looks at the same test data inflate apparent improvements.

We asked whether ensembling helps a small 3D CNN on this task, under an evaluation protocol fixed before any result was seen. Our contributions are:

1. A patient-grouped, pre-specified evaluation of ensembles built from a 3D CNN, logistic regression and four feature-based models, using an open ensemble-evaluation tool \[3\].
2. Evidence that the conclusion depends on the breadth of the search: a two-member blend was not shown to help, while a six-member search selected a CNN + logistic regression average that cleared a pre-set bar on a fresh holdout fold.
3. A failure analysis of the CNN’s scores: good ranking (AUC about 0.91) but scores that differ in scale between cross-validation folds, so that a cutoff chosen on development folds did not transfer.
4. A zero-shot baseline showing that a general vision-language model does not solve the task without training.

## 2. Data

We used the public OCT dataset of Maetschke et al. \[1, 2\]: 1,110 optic-nerve-head volumes from a Zeiss Cirrus SD-OCT, 847 from eyes with primary open-angle glaucoma and 263 from healthy eyes. Scans with signal strength below 7 had been removed by the dataset authors. Each volume was used at 128 × 64 × 64 voxels.

**Splits.** Scans were assigned to five folds at the patient level, so both eyes and repeat visits of one patient never appear on both sides of a split. All models share these folds, which makes their out-of-fold predictions directly comparable.

**Hand-crafted features.** For the feature-based models, each volume was reduced to 546 numbers: a 16 × 16 pooled en-face mean projection (256), a 32-bin axial depth profile (32), a 16 × 16 pooled central B-scan (256), and the global mean and standard deviation of intensity (2). These features need no layer segmentation.

## 3. Methods

**3D CNN.** We followed the architecture of \[1\]: five 3D convolutional layers with 32 filters each (kernels 7-5-3-3-3, stride 2 then 1), batch normalization, ReLU, global average pooling and one output, about 0.22 million parameters. Training used NAdam (learning rate 1e-4) for up to 30 epochs, with early stopping (patience 8) on the AUC of a validation split of about one ninth of the training patients, taken only from the training folds. Raw intensities were used; a per-volume normalized variant served only as a brightness-shortcut check on fold 0 and was not used for model selection.

**Feature-based members.** Logistic regression on the hand-crafted features had its regularization strength tuned by inner cross-validation within the training folds. A brightness-only logistic regression served as a weak baseline. In Experiment C, a random forest, gradient-boosted trees and a linear model were also built on the 546 features, as suggested by the ensemble tool.

**Zero-shot baseline.** Qwen2.5-VL 7B \[4\] was shown two 2D images derived from each volume and asked for a glaucoma likelihood, without any training on this data.

**Ensemble evaluation protocol.** We used an open ensemble-evaluation tool \[3\]. Before training we fixed AUC as the deciding measure and 0.01 as the smallest gain worth an extra model. Members were compared on out-of-fold predictions; a recipe (best single member, plain average, pruned average, learned weights or greedy selection) was chosen and locked on development folds only. The locked recipe was then scored once on a holdout fold against the best single member, with a 95% interval from 2,000 paired bootstrap draws that resample whole patients. Verdicts follow fixed rules: KEEP if the gain is at least the minimum and the interval lies above zero; TOO SMALL if positive but below the minimum; NOT SHOWN otherwise.

| Experiment | Members | Holdout |
| --- | --- | --- |
| A | 3D CNN, logistic regression, brightness | Fold 4: 224 scans, 125 patients |
| B | Linear, boosted trees, random forest (tool’s own split) | 218 scans, 125 patients |
| C | All six members on the CNN’s folds | Fold 3: 220 scans, 125 patients |

**Threshold check.** To test whether CNN scores support a fixed cutoff, we chose in advance the highest cutoff that caught at least 95% of glaucoma scans in folds 0–3 out-of-fold scores, applied it once to fold 4, and counted misses and false alarms.

## 4. Results

### 4.1 Single models

The 3D CNN separated glaucoma from healthy eyes well across all 1,110 scans, while the zero-shot vision-language model called nearly every eye glaucoma (Table 1). Accuracy alone hides this, because always predicting glaucoma already scores 76.3%.

**Table 1.** Five-fold, patient-level results on all 1,110 scans (cutoff 0.5).

| Model | AUC | Accuracy | Sensitivity | Specificity |
| --- | --- | --- | --- | --- |
| 3D CNN (\~0.22M parameters) | 0.906 | 78.6% | 81% (682/847) | 73% (191/263) |
| Qwen2.5-VL 7B, zero-shot | 0.430 | 75.9% | 99% (839/847) | 1% (3/263) |
| Always “glaucoma” | 0.500 | 76.3% | 100% | 0% |

### 4.2 Ensembles

The two narrower experiments did not show a gain; the six-member search did (Table 2).

**Table 2.** Holdout results of the locked recipe against the best single member (AUC is the deciding measure; accuracy at cutoff 0.5 is for reference).

| Exp. | Single member | Ensemble | AUC single → ensemble | Gain (95% interval) | Accuracy single → ensemble | Verdict |
| --- | --- | --- | --- | --- | --- | --- |
| A | 3D CNN | Greedy blend of CNN and logistic regression (about 2:1) | 0.907 → 0.920 | +0.013 (−0.016, +0.045) | 81.2% → 88.8% | NOT SHOWN |
| B | Random forest | Equal average of linear, boosted trees, forest | 0.891 → 0.880 | −0.012 (−0.040, +0.015) | 82.6% → 83.9% | NOT SHOWN |
| C | Logistic regression | Equal average of CNN and logistic regression | 0.906 → 0.937 | +0.031 (+0.004, +0.062) | 82.7% → 85.0% | KEEP |

In Experiment C, the tool pruned the brightness and linear members (each lowered the six-member average) and the forest and boosted trees (each added less than 0.01). The pruned average beat the best single member in all four development folds (mean gain +0.024), and the holdout gain (+0.031) agreed. On the fold 3 holdout (169 glaucoma, 51 healthy), both systems missed 29 glaucoma scans at a 0.5 cutoff, while false alarms fell from 9 to 4 of 51.

Out-of-fold, logistic regression had the highest pooled AUC (0.879), but the CNN had the highest mean per-fold AUC (0.905 vs 0.881). The tool therefore used logistic regression as the comparator. The CNN alone reached AUC 0.911 on fold 3 during training, but that comparison was not part of the pre-specified test.

### 4.3 Calibration and the threshold check

The CNN’s scores are compressed and differ in scale between folds. On fold 4 they ranged only from 0.432 to 0.860; scans scored near 0.56 were glaucoma in 3 of 20 cases, and those near 0.82 in 22 of 22 (expected calibration error 0.18). The cutoff chosen on folds 0–3 to catch 95% of glaucoma was 0.297, below every fold 4 score, so all 224 holdout scans were called glaucoma: 0 of 175 misses and 49 of 49 false alarms. Averaging in Experiment C improved ranking but worsened calibration (error 0.13 → 0.21); the feature-based models of Experiment B were better calibrated (0.05–0.08).

## 5. Discussion and limitations

The CNN and logistic regression complement each other: one learns from the full volume, the other from coarse intensity summaries, and their error correlation (0.77) was lower than the CNN’s with the tree-based members (0.84–0.91). A wider search found this pairing on a fresh holdout fold, while the narrower Experiment A could not establish the gain on 125 patients. Its interval suggests that about five times as many patients would give even odds of showing a gain of that size, and about eleven times an 80% chance.

The large accuracy gains in Table 2 mostly reflect where scores fall relative to 0.5, not better ranking. Because the CNN’s scores are compressed and fold-dependent, 0.5 is not a meaningful operating point, and a cutoff learned on some folds’ models does not carry over to another fold’s model.

The results have five limitations:

1. **Comparator.** The KEEP verdict compares the ensemble with logistic regression, the best single member on pooled out-of-fold AUC. It does not formally establish a gain over the CNN alone, which ranked best per fold.
2. **Leakage into blend weights.** Development-fold predictions of the CNN and logistic regression came from models whose training data included the later holdout fold. Their holdout predictions are clean, and the Experiment C recipe is an unweighted average, so the effect should be small but favours the ensemble.
3. **Holdout reuse.** Fold 4 was used twice (Experiment A and the threshold check). Fold 3 had not been scored as a holdout, but it was part of the development data in Experiment A, and the choice to widen the search followed earlier results.
4. **Sample size and setting.** Each holdout has about 125 patients from one dataset and one scanner, so the intervals are wide and external validity is untested.
5. **Calibration.** Neither the CNN nor the ensemble produces probabilities that can be read literally, and averaging made calibration worse.

## 6. Conclusion

Under a pre-specified, patient-grouped protocol, an equal-weight average of a small 3D CNN and logistic regression on hand-crafted features detected glaucoma better than the best single member (AUC 0.937 vs 0.906), but only once all candidate members were searched together. The same pairing was not shown to help in a narrower experiment, which underlines how much a small holdout limits what can be claimed. Next, we will calibrate each fold’s scores on its own validation split before choosing any cutoff, report misses and false alarms at a cutoff set from a target miss rate, compare the ensemble formally with the CNN alone, and confirm the result on patients not used in any experiment here.

## References

1. S. Maetschke, B. Antony, H. Ishikawa, G. Wollstein, J. S. Schuman, R. Garnavi. [A feature agnostic approach for glaucoma detection in OCT volumes](https://pmc.ncbi.nlm.nih.gov/articles/PMC6602191). *PLOS ONE* 14(7): e0219126, 2019. doi:10.1371/journal.pone.0219126.
2. S. Maetschke et al. OCT volumes for glaucoma detection (dataset). Zenodo, 2018. [doi:10.5281/zenodo.1481223](https://doi.org/10.5281/zenodo.1481223).
3. N. B. Brown. [ensemble: evidence-based ensembles of predictive models](https://github.com/nikbearbrown/ensemble) (software). GitHub, 2026.
4. S. Bai et al. [Qwen2.5-VL Technical Report](https://arxiv.org/abs/2502.13923). arXiv:2502.13923, 2025.
