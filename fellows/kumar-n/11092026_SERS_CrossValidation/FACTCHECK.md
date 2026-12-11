# FACTCHECK — Cross-Validation Done Right

Reel: `cross-validation` · 8 beats · 91.2 s · narrator Liam (in for Kumar Karthik)

## Sources
1. **Guo, S., Bocklitz, T., Neugebauer, U. & Popp, J. (2017).** Common mistakes in cross-validating classification models. *Analytical Methods* 9, 4410–4417. DOI 10.1039/C7AY01363A. https://pubs.rsc.org/en/Content/ArticleLanding/2017/AY/C7AY01363A (Raman spectra with replicates: data "should be split at the highest hierarchical level"; internal CV accuracy can differ from external test accuracy when the split is wrong).
2. **Varma, S. & Simon, R. (2006).** Bias in error estimation when using cross-validation for model selection. *BMC Bioinformatics* 7, 91. DOI 10.1186/1471-2105-7-91. https://pmc.ncbi.nlm.nih.gov/articles/PMC1397873 (on null data with true error 50%, the CV error of the tuned classifier averaged 37.8% (shrunken centroids) and 41.7% (SVM); nested CV gave 54.2%, close to the truth).

## Claim-by-claim

| Beat | Claim | Status | Basis |
|---|---|---|---|
| B00 | "Scores 98% in cross-validation… falls apart on new samples" | Scenario | Hypothetical viewer situation, not a reported result. "Usually it isn't the model; it's the split" is framed as a common cause (Guo et al. 2017). |
| B01 | With replicates, random folds inflate scores | ✓ | Guo et al. 2017; demonstrated in B03. |
| B02 | Random k-fold shuffles individual spectra, so a sample usually lands on both sides | ✓ shown by computation | One example random 5-fold split of 12 × 5 spectra (seed 3): 9 of 12 samples have spectra in both the test fold and training. |
| B02 | Grouped CV keeps every spectrum of a sample in one fold | ✓ | Definition (group k-fold); Guo et al. 2017 "highest hierarchical level". |
| B03 | Random folds: nearest match is its own replicate → 100%; grouped → about 70% | ✓ shown by computation | 1-nearest-neighbour, mean over 30 synthetic datasets (12 samples × 5 replicates, sample-specific band fingerprints SD 0.3, class band 0.5, noise 0.03): random 5-fold **100.0%**, grouped 6-fold **70.9%**. |
| B03 | "That's what new samples will actually see" | ✓ (qualified) | Grouped CV estimates performance on unseen samples from the same population. It isn't a guarantee for different instruments or conditions. |
| B04 | Keeping the best of 20 settings' CV scores is biased upward | ✓ | Varma & Simon 2006. |
| B04 | Groups don't differ at all, yet best-of-20 reports about 70% | ✓ shown by computation | 30 synthetic datasets with class amplitude 0. Settings = 20 random 8-wavenumber feature sets, nearest-centroid classifier, same grouped folds: best-of-20 mean **70.4%**. Same direction as Varma & Simon's null results. |
| B04 | Nested CV gives about 50%, "the truth" | ✓ shown by computation | Outer grouped 6-fold, inner grouped 5-fold selection on training samples only: mean **50.7%**. True accuracy is 50% by construction (no class difference). |
| B05 | Split by sample, patient or batch; tune inside; report the split | ✓ (recommendation) | Guo et al. 2017; Varma & Simon 2006. |

## Visual honesty
- All data are **synthetic** and labelled "synthetic datasets" on screen; percentages are means of 30 repeats, also stated on screen.
- Every classifier, fold assignment and accuracy is computed in plain numpy inside `scenes.py`. No numbers are hand-entered.
- The B02 grid is one illustrative split. Its leak count (9/12) is from that split alone and isn't presented as an average.

## Not claimed
- No claim that grouped CV always drops accuracy by a fixed amount. The size of the gap depends on how strong the sample-to-sample differences are.
