# FACTCHECK — PCA for Spectra in One Picture

Reel: `pca-spectra` · 9 beats · 114.5 s · narrator Liam (in for Kumar Karthik)

## Sources
1. **Jolliffe, I. T. & Cadima, J. (2016).** Principal component analysis: a review and recent developments. *Phil. Trans. R. Soc. A* 374, 20150202. https://pmc.ncbi.nlm.nih.gov/articles/PMC4792409 (definitions: PCs as successive orthogonal directions of maximum variance; scores; loadings; variance explained; sensitivity to centring and scaling).
2. **Companion reel:** `baseline-correction` (STEM series 2 of 6), for why baseline offsets need removing before analysis.

## Claim-by-claim

| Beat | Claim | Status | Basis |
|---|---|---|---|
| B00 | A Raman spectrum is hundreds of numbers, one intensity per wavenumber | ✓ | Definition of a sampled spectrum. |
| B00 | Papers often summarise a dataset as a single PCA scatter (score) plot | ✓ (general) | Common practice in chemometrics; no specific paper is named. |
| B01 | PCA finds directions of greatest variance, not chemistry per se | ✓ | Jolliffe & Cadima 2016: PCs maximise variance subject to orthogonality; nothing in the method refers to labels or meaning. |
| B02 | Each spectrum is a point; with 200 wavenumbers, a point in 200 dimensions | ✓ | Definition. On screen, 2 of the 200 coordinates are plotted (real intensities at ν₁ and ν₂). |
| B03 | PC1 = direction of widest spread; PC2 = next widest, orthogonal | ✓ | Jolliffe & Cadima 2016. Arrows drawn from a genuine 2-D PCA on (ν₁, ν₂): PC1 94.8%. |
| B03 | Rotating onto the PC axes gives a score plot | ✓ | Scores = centred data projected onto the PC directions. The animation is a literal rotation. |
| B03 | Full 200-wavenumber PCA: PC1 carries about 85% of variance | ✓ shown by computation | numpy SVD on the synthetic dataset: PC1 85.5%, PC2 6.8%. Narration says "about eighty-five percent… here", tied to this dataset. |
| B04 | The loading is the PC direction drawn as a spectrum; large \|loading\| bands drive the split | ✓ | Jolliffe & Cadima 2016 (loadings = coefficients of the PC). Computed loading: +0.27 at ν₁ (stronger in group A), −0.26 at ν₂ (stronger in group B), matching how the data were built. |
| B05 | A per-sample baseline offset larger than the chemical difference takes PC1 | ✓ shown by computation | Uniform 0–1.0 offsets added: PC1 93.5% (group means on PC1 ±0.1 vs spread ~3–4, so they overlap); groups separate on PC2 (5.7%). |
| B05 | Removing the baseline restores the split on PC1 | ✓ shown by computation | Linear baseline fitted to the first and last 15 points of each spectrum and subtracted: PC1 84.9%, group means ±0.89 with SD ≤0.10. |
| B05/B06 | PCA ranks variation by size, not meaning; preprocess first | ✓ | Direct consequence of the variance-maximising definition; Jolliffe & Cadima 2016 discuss the dependence of PCA on preprocessing (centring/scaling). |
| B06 | PCA is unsupervised: it never sees group labels | ✓ | Definition: computed from the data matrix only. In scenes.py the labels are used only to colour the dots. |

## Visual honesty
- All data are **synthetic**: 2 groups × 20 spectra, 200 points, seed 7. Group A has a stronger band at ν₁, group B at ν₂; intensity scaling ±8% and noise SD 0.02. Labelled "synthetic spectra" on screen.
- Every arrow, score, loading and percentage is computed by numpy SVD in `scenes.py`; nothing is hand-placed. Score plots use equal aspect, so distances aren't distorted.
- No real samples, instruments or published datasets are shown.

## Not claimed
- No claim that PC1 is never the chemistry. Narration says "Sometimes that's the chemistry. Sometimes it isn't."
- The 85% figure applies only to this synthetic dataset.
