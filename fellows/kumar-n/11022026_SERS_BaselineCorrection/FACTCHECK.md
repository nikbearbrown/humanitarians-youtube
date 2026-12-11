# FACTCHECK — How Baseline Correction Finds the Background

Reel: `baseline-correction` · 8 beats · 86.4 s · narrator Liam (in for Kumar Karthik)

## Sources
1. **Eilers, P. H. C. & Boelens, H. F. M. (2005).** *Baseline Correction with Asymmetric Least Squares Smoothing.* Leiden University Medical Centre report. The original ALS method: a Whittaker smoother (second-difference penalty, weight λ) refitted with asymmetric weights, p for points above the fit and 1−p for points below.
2. **Baek, S.-J., Park, A., Ahn, Y.-J. & Choo, J. (2015).** Baseline correction using asymmetrically reweighted penalized least squares smoothing. *Analyst* 140, 250–257. DOI 10.1039/C4AN01061B. https://pubs.rsc.org/en/content/articlehtml/2015/an/c4an01061b
3. **Sheehy, G. et al. (2023).** Open-sourced Raman spectroscopy data processing package implementing a baseline removal algorithm validated from multiple datasets acquired in human tissue and biofluids. *J. Biomed. Opt.* 28(2), 025002. https://pmc.ncbi.nlm.nih.gov/articles/PMC9941747

## Claim-by-claim

| Beat | Claim | Status | Basis |
|---|---|---|---|
| B00 | Raman spectra commonly sit on a sloping background | ✓ | Fluorescence and substrate backgrounds are the standard reason baseline correction exists (Baek 2015 intro; Sheehy 2023). Narration says "most", not "all". |
| B01 | Baseline correction is not automatic; parameters decide the result | ✓ | ALS has two user-set parameters (λ, p) (Eilers & Boelens). Sheehy 2023 notes "no standards defining which methods should be used for pre-processing steps". |
| B02 | An ordinary (symmetric) smooth fit is pulled up into the peaks | ✓ shown by computation | On-screen curve is a real penalized least-squares fit with equal weights (λ=1e5, p=0.5, one pass) on the synthetic spectrum. It rises about 0.26 units above the true background under the peaks. |
| B03 | ALS gives points above the fit a small weight and points below a large weight, refits, and repeats | ✓ | Eilers & Boelens: w = p if y > z, else 1−p. On screen p = 0.01, so 0.01 vs 0.99 ("tiny" vs "full" is a fair plain-language rounding). |
| B03 | Converges in a few rounds | ✓ shown by computation | Rounds 1, 2, 3 and 5 drawn from the actual iterations (λ=1e3, p=0.01). Weights stop changing after about 2 iterations on this spectrum. |
| B03 | λ = stiffness, p = asymmetry | ✓ | Eilers & Boelens; Baek 2015. |
| B04 | λ too small eats peaks; λ too large misses background curvature; the right value is in between and data-dependent | ✓ shown by computation | Real ALS at p=0.01: λ=1e1 rises about 0.31 into the peaks; λ=1e8 max error about 0.49; λ=1e3 max error about 0.04. Sheehy 2023 tunes each algorithm per dataset, which supports "depends on your data". |
| B04 | A paper should report the method and its settings | ✓ (recommendation) | Stated as good practice, not as a quoted rule. Supported by Sheehy 2023's call for standardized processing. |
| B05 | arPLS sets the weights from the noise, with less tuning | ✓ | Baek 2015: arPLS weights come from a logistic function of residual statistics (the noise level estimated from points below the fit), fixing ALS's identical weights across the pure-baseline region. |
| B05 | p typically 0.001–0.1 | ✓ | Baek 2015: "The asymmetry parameter p is recommended to set between 0.001 and 0.1" (citing Eilers & Boelens). |

## Visual honesty
- The spectrum is **synthetic**: a linear slope plus a broad Gaussian background plus five Gaussian peaks, 200 points. It is labelled "synthetic spectrum" on screen in every Manim beat.
- Every baseline curve is computed in `scenes.py` with a genuine ALS implementation (sparse-free dense solve, second-difference penalty). No curve is hand-drawn.
- No real instrument data, no named samples, no invented statistics.

## Not claimed
- No claim that ALS is the best method, or that any λ value is universally correct.
- No numerical claims about real-world accuracy.
