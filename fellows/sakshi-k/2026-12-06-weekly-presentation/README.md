# Weekly update: Nov 30 – Dec 6, 2026

**Project:** DEVELOPMENT AI AGENTS FOR 
OPTHALMOLOGY DIAGNOSTICS
**Project manager:** Prof Sri
**Fellow:** Sakshi K. · GitHub: https://github.com/SakshiKodre

**Slides presented this week:** [slides.html](slides.html)

---

## Summary

This week I ran Prof. Bear's `ensemble` tool on my glaucoma OCT project and reviewed the verdict with Prof. Sridhar and Prof. Bear.

### 1. Ran the `ensemble` tool on the glaucoma data
Task: glaucoma vs. healthy from one 3D OCT scan (1,110 scans), split by patient. Metric: AUC. `min_gain = 0.01`, set before training.

| Project | What it compared | Verdict |
|---|---|---|
| `tabular` | The tool's own models (linear, boosted trees, random forest) on 546 hand-crafted features | **NOT SHOWN.** The random forest alone is best |
| `cnn_vs_lr` | My 3D CNN vs. a blend with logistic regression (and a brightness baseline) | **NOT SHOWN.** The CNN alone is best |

Results on the `cnn_vs_lr` holdout (fold 4: 224 scans from 125 patients):

| Model | Accuracy at 0.5 | AUC |
|---|---|---|
| Do-nothing (always "glaucoma") | 78.1% (175/224) | 0.500 |
| 3D CNN alone | 81.3% (182/224) | 0.907 |
| Blend (~⅔ CNN + ⅓ logistic regression) | 88.8% (199/224) | 0.920 |

- The tool dropped the brightness baseline, which made the blend worse.
- The AUC gain was +0.013 (+0.012 in development). The 95% interval from a patient-level bootstrap ran from −0.016 to +0.045. Because it includes zero, the verdict is NOT SHOWN.
- Calibration: the blend's scores never go below 0.3 or above 0.9, yet the 0.8–0.9 bin was 60 of 60 glaucoma and the 0.3–0.4 bin was 0 of 12. The scores sort well but are too timid, so 0.5 isn't a meaningful cutoff for them. The `tabular` models are much better calibrated (ECE 0.05 vs. 0.18).
- Caveat: the fold 0–3 predictions came from models whose training data included fold 4, so the blend's weights are slightly tainted. This leans in the ensemble's favour, and it still wasn't shown to help, so the conclusion stands. The holdout has already been opened, so I won't refit and rerun the verdict to remove it.

What the two records say together: in `cnn_vs_lr` the ensemble gained 0.013 on the holdout. In `tabular` it gained 0.015 in development but lost 0.012 on the holdout. Both intervals are about ±0.03 wide. With about 125 patients, an AUC difference of 0.01 is below what this data can resolve: showing a gain that size would need about 5× as many patients for even odds, and about 11× for an 80% chance.

For reference, my 5-fold results across all 1,110 scans (from earlier work):

| Model | Accuracy | Glaucoma caught | Healthy correct | AUC |
|---|---|---|---|---|
| 3D CNN (~0.22M params) | 78.6% | 81% | 73% | 0.906 |
| Qwen2.5-VL 7B, zero-shot | 75.9% | 99% | 1% | 0.430 |

### 2. Reviewed the verdict with Prof. Sridhar and Prof. Bear
- We asked why the tool says NOT SHOWN when the blend scores higher. Prof. Bear explained that the tool judges sorting (AUC), not accuracy at 0.5. On sorting, the two models are close (0.907 vs. 0.920). The large accuracy jump comes mostly from where the 0.5 line falls on underconfident scores.
- The CNN sorts well but draws its line in the wrong place: 81.3% accuracy against a do-nothing floor of 78.1%.
- I answered his follow-up questions (which run the numbers came from, and 125 patients in the holdout), disclosed the fold leakage, and shared the data and both `RECORD.md` files so he can rerun the tool.
- Prof. Bear updated the tool so its report explains the verdict in plain words: the do-nothing reference, misses and false alarms, what the interval means, and what NOT SHOWN does and doesn't mean.

## Links
- Ensemble tool: https://github.com/nikbearbrown/ensemble
- Data and results: shared with Prof. Bear on Explorer (link sent by email)
