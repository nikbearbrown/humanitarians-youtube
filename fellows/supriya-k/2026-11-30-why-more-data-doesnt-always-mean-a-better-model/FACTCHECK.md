# Sources & Fact-Check — why-more-data-doesnt-always-mean-a-better-model

**Checked:** 2026-12-05. Every number and mechanism claim traces either to a primary source below (the dataset's
own description, an open textbook read in its official PDF, or the documentation of the tool used) or to the saved
output of a script in `py/` that was actually run. Nothing is approximated.

## Sources

| # | Source | Read via | Used for |
|---|---|---|---|
| S1 | scikit-learn 1.6.0 `load_diabetes` (bundled data and its description); Efron, Hastie, Johnstone, Tibshirani, "Least Angle Regression", *Annals of Statistics* 32(2), 407–499, 2004 | `d.DESCR`, printed locally | B01: the data |
| S2 | James, Witten, Hastie, Tibshirani, *An Introduction to Statistical Learning*, 2nd ed. (corrected June 2023), official free PDF (hastie.su.domains → Google Drive) | the PDF, pp. 22 and 32 | B05, B12: the mechanism |
| S3 | scikit-learn 1.6 User Guide §3.1, "Cross-validation: evaluating estimator performance" | the page | B06: the honest test; definition |
| S4 | scikit-learn 1.6 User Guide §1.10, "Decision Trees" | the page | B03, B11: what an unlimited tree does; the fix |
| S5 | scikit-learn 1.6 User Guide §3.5, "Validation curves: plotting scores to evaluate models" (learning curves) | the page | B11, B12: when more data helps, and when it won't |

### What the sources say (verbatim)

- **S1.** "Ten baseline variables, age, sex, body mass index, average blood pressure, and six blood serum measurements
  were obtained for each of n = 442 diabetes patients, as well as the response of interest, a quantitative measure of
  disease progression one year after baseline."
- **S2, p. 22.** "These more complex models can lead to a phenomenon known as overfitting the data, which essentially
  means they follow the errors, or noise, too closely."
- **S2, p. 32.** "As model flexibility increases, the training MSE will decrease, but the test MSE may not. When a
  given method yields a small training MSE but a large test MSE, we are said to be overfitting the data. This happens
  because our statistical learning procedure is working too hard to find patterns in the training data, and may be
  picking up some patterns that are just caused by random chance rather than by true properties of the unknown function
  f. When we overfit the training data, the test MSE will be very large because the supposed patterns that the method
  found in the training data simply don't exist in the test data." · "This is a fundamental property of statistical
  learning that holds regardless of the particular data set at hand and regardless of the statistical method being
  used."
- **S3.** "Learning the parameters of a prediction function and testing it on the same data is a methodological
  mistake: a model that would just repeat the labels of the samples that it has just seen would have a perfect score
  but would fail to predict anything useful on yet-unseen data. This situation is called overfitting. To avoid it, it
  is common practice … to hold out part of the available data as a test set".
- **S4.** "Decision-tree learners can create over-complex trees that do not generalize the data well. This is called
  overfitting. Mechanisms such as pruning, setting the minimum number of samples required at a leaf node or setting the
  maximum depth of the tree are necessary to avoid this problem."
- **S5.** "For the naive Bayes, both the validation score and the training score converge to a value that is quite low
  with increasing size of the training set. Thus, we will probably not benefit much from more training data. In
  contrast, for small amounts of data, the training score of the SVM is much greater than the validation score. Adding
  more training samples will most likely increase generalization."

## Run provenance

| | |
|---|---|
| Software | Python 3.13.1; scikit-learn 1.6.0, numpy 2.3.5 (free, already installed). The data ships with scikit-learn; no download |
| Models | `LinearRegression()`; `DecisionTreeRegressor(max_depth=3, random_state=0)`; `DecisionTreeRegressor(random_state=0)` (no limit). Score = mean absolute error ("average miss") |
| The picture (`fit_bmi.py`) | BMI only (column 2), `train_test_split(train_size=30, random_state=6)`: 30 to learn from, 412 held back. Curves = each model's predictions on 200 BMI values from 18 to 42.2, saved in `fit_bmi.out` with every training and held-back point |
| More data (`more_data.py`) | All ten measurements; 30, 100, 300 patients to learn from; seed 6 single split, then the median over seeds 0–49 (`medians()`) |
| Repeatability | All three scripts run twice on 2026-12-05; outputs byte-identical (`_sanity/run2/`). On-screen code was reflowed to ≤ 35 characters per line before rendering; outputs re-run unchanged |
| Code on screen | `models.py` lines 14–30 (`models()`, `score()`); `more_data.py` lines 11–24 (`medians()`) |

## Claims

| # | Beat | Claim (spoken or on screen) | Evidence | Status |
|---|---|---|---|---|
| 1 | B01 | 442 real patients, each with a progression score a year later (25–346) | S1; `data.out` | ✓ |
| 2 | B01 | One model learned from 30 and predicts their scores perfectly; misses new patients by 71 points | `more_data.out` (30 patients, seed 6, tree no limit: train 0.0, new 71.4) | ✓, Flag C (decision 3) |
| 3 | B03 | A tree sorts patients with yes-or-no questions; with no limit it keeps going until each patient has their own answer | S4; `models.py`; train miss 0.0 with all ten measurements (`more_data.out`) | ✓, Flag G |
| 4 | B04 | The real fits: the line follows the trend; the unlimited tree is a staircase through the dots | `fit_bmi.out` (curves) | ✓ |
| 5 | B04 | Own 30 patients: tree misses by 11 (10.7), line by 53 (53.0); 412 new: line 52 (52.1), tree about 70 (70.5) | `fit_bmi.out` | ✓ |
| 6 | B05 | Three patients with the same BMI: 277, 67, 109 | `fit_bmi.out` training points at BMI 27.0 | ✓ |
| 7 | B05 | BMI can't explain that; it's noise; a flexible model learns noise as a rule; new patients don't follow it; that's overfitting | S2 pp. 22, 32 | ✓ |
| 8 | B06 | The honest test is patients the model never saw; training score measures memory | S3 | ✓ |
| 9 | B07–B08 | 30 → 100 → 300 patients, all ten measurements, 50 random splits, the middle value kept | `more_data.py` | ✓ |
| 10 | B09 | Unlimited tree: 0.0 on its own patients every time; new 66, 64, 63 (65.8, 63.6, 63.4) | `more_data.out` medians | ✓ |
| 11 | B09 | Line: new 55, 46, 45 (55.1, 46.3, 44.6) | `more_data.out` medians | ✓ |
| 12 | B10 | Ten times the data, only about two points better (65.8 → 63.4) | `more_data.out` | ✓ |
| 13 | B10 | Still worse than the line trained on 30 (63.4 vs 55.1) | `more_data.out` | ✓ |
| 14 | B11 | The line can't memorise; more patients pull it toward the trend (gap 34.8/55.1 → 42.9/44.6) | `more_data.out`; S5 | ✓ |
| 15 | B11 | The unlimited tree memorises the new patients too (0.0 at every size) | `more_data.out` | ✓ |
| 16 | B11 | The fix: limit it; stopped at three questions, it misses by fifty (50.2 at 300) | `more_data.out`; S4 | ✓ |
| 17 | B12 | Judge a model on data it hasn't seen | S2, S3 | ✓ |
| 18 | B12 | More data helps a model that has to find the pattern; one that can memorise everything mostly memorises more | `more_data.out`; S5 (both halves), Flag H | ✓ |

## Flags (approved by Supriya 2026-12-05, as suggested in PLAN.md)

- **A, the score's units.** S1 says "a quantitative measure of disease progression", with no units. The video says
  "points" on a 25–346 scale.
- **B, BMI-only training miss isn't 0** (10.7): patients share BMI values with different scores. Shown as the noise
  example (B05).
- **C, the line overfits a little at 30 with ten measurements** (34.8 vs 55.1). The video says more data closed that
  gap (B11).
- **D, the 3-level tree also loses to the line in the BMI picture** (58.9 vs 52.1). Shown as is.
- **E, one dataset, simple models.** The general claims rest on S2–S5.
- **F, 9 of 412 held-back patients fall outside the training BMI range** (18.0–36.6). No special handling.

New, from writing the script (for your review in PEDAGOGY.md):

- **Flag G: "until each patient has their own answer" (B03).** True with all ten measurements (training miss 0.0).
  With BMI alone, patients who share a BMI end up in the same group, which is exactly the B05 example. **Suggest** no
  change.
- **Flag H: our result vs the general rule (B12).** S5 says more data usually helps a model with a big train/test gap.
  Here it helped the memorising tree, but only by about 2 points out of 66, while it helped the line by about 10. The
  narration says "mostly memorizes more", not "just", so it doesn't contradict S5. **Suggest** no change.
