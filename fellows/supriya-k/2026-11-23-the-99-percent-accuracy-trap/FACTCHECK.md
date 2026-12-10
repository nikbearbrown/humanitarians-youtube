# Sources & Fact-Check — the-99-percent-accuracy-trap

**Checked:** 2026-12-05. Every number and mechanism claim traces either to a primary source below (the dataset's
own published description, the documentation of the tool used, an open textbook or a peer-reviewed paper read at
source) or to the saved output of a script in `py/` that was actually run. Nothing is approximated.

## Sources

| # | Source | Read via | Used for |
|---|---|---|---|
| S1 | Credit Card Fraud Detection dataset, Worldline and the Machine Learning Group of ULB. OpenML dataset 1597 ("creditcard", v1, licence "Public"), file MD5 `178bcf9bb1f31a3dfe12d0e577884add`. Citation requested by the publishers: Dal Pozzolo, Caelen, Johnson, Bontempi, "Calibrating Probability with Undersampling for Unbalanced Classification", CIDM, IEEE, 2015 | OpenML API (description + file), downloaded and checksummed | B01, B03: the data and its provenance |
| S2 | Google, Machine Learning Crash Course, "Classification: Accuracy, recall, precision, and related metrics" ([developers.google.com](https://developers.google.com/machine-learning/crash-course/classification/accuracy-precision-recall)), page last updated 2026-01-12 | the page | B05, B06, B11: definitions; the 99% example; the trade-off; undefined precision |
| S3 | Le Borgne, Siblini, Lebichot, Bontempi (ULB), *Reproducible Machine Learning for Credit Card Fraud Detection — Practical Handbook*, Chapter 4.2 "Threshold-based metrics" ([fraud-detection-handbook.github.io](https://fraud-detection-handbook.github.io/fraud-detection-handbook/Chapter_4_PerformanceMetrics/ThresholdBased.html)) | the page | B10, B11: why accuracy fails for fraud |
| S4 | Saito, Rehmsmeier, "The Precision-Recall Plot Is More Informative than the ROC Plot When Evaluating Binary Classifiers on Imbalanced Datasets", PLOS ONE 10(3): e0118432, 2015, doi [10.1371/journal.pone.0118432](https://doi.org/10.1371/journal.pone.0118432) | full text (PLOS) | B05/B12: accuracy hides what precision shows (peer-reviewed) |
| S5 | scikit-learn 1.6, `sklearn.dummy.DummyClassifier` documentation | the page | B03: what the do-nothing model is |

### What the sources say (verbatim)

- **S1.** "The datasets contains transactions made by credit cards in September 2013 by european cardholders. This
  dataset present transactions that occurred in two days, where we have 492 frauds out of 284,807 transactions. The
  dataset is highly unbalanced, the positive class (frauds) account for 0.172% of all transactions." · "Features V1,
  V2, ... V28 are the principal components obtained with PCA, the only features which have not been transformed with
  PCA are 'Time' and 'Amount'." · "due to confidentiality issues, we cannot provide the original features".
- **S2.** "Accuracy is the proportion of all classifications that were correct, whether positive or negative." ·
  "For heavily imbalanced datasets, where one class appears very rarely, say 1% of the time, a model that predicts
  negative 100% of the time would score 99% on accuracy, despite being useless." · recall: "the proportion of all
  actual positives that were classified correctly as positives" · "Precision is the proportion of all the model's
  positive classifications that are actually positive." · "increasing the classification threshold tends to
  decrease the number of false positives and increase the number of false negatives, while decreasing the threshold
  has the opposite effects. As a result, precision and recall often show an inverse relationship, where improving one
  of them worsens the other." · "A model that never predicts positive, for example, would have 0 TPs and 0 FPs and
  thus a calculation of its precision would result in NaN." · "The metric(s) you choose to prioritize when evaluating
  the model and choosing a threshold depend on the costs, benefits, and risks of the specific problem."
- **S3.** "The MME is usually a good indicator of a classifier performance for balanced datasets. For cost-sensitive
  problems such as fraud detection, the MME has several shortcomings." · "This high percentage of correct
  classifications is however an artifact of the class imbalance of the dataset. The predictor is mostly useless since
  it does not detect any fraudulent transactions." · "it gives the same weight to false negatives and false
  positives." (MME = misclassification error = 1 − accuracy, as the handbook states.)
- **S4.** "these unchanged measures fail to capture the poor performance of the classifier for the imbalanced sample.
  For example, accuracy (ACC) indicates that the performance of the classifier is fine for both samples (0.6).
  However, precision (PREC/PPV) indicates that the performance of the classifier is fine on the balanced (0.6) but
  relatively poor on the imbalanced dataset (0.33). Hence, precision reveals differences in performance that go
  unnoticed when using accuracy."
- **S5.** "DummyClassifier makes predictions that ignore the input features. This classifier serves as a simple
  baseline to compare against other more complex classifiers."

## Run provenance

| | |
|---|---|
| Software | Python 3.13.1; scikit-learn 1.6.0, scipy 1.18.0, pandas 2.2.3, numpy 2.3.5 (all free, already installed) |
| Data | `py/data.py` downloads the ARFF from OpenML if missing and refuses any file whose MD5 differs. The 150 MB file is not committed (GitHub's limit is 100 MB); `py/.gitignore` excludes it. Tested from an empty folder: download + checksum + counts OK |
| Split | 70/30, stratified by class, `random_state=6`: 85,443 test transactions, 148 fraud (`data.out`) |
| Models | `baseline.py`: `DummyClassifier(strategy="most_frequent")`. `model.py`: `StandardScaler` + `LogisticRegression(max_iter=1000)`, cutoffs 0.9, 0.5, 0.1, 0.01 on `predict_proba`. `warnings` filtered in `model.py` only to hide a harmless scipy/scikit-learn option message (`iprint`); results unaffected |
| Repeatability | All three scripts run twice on 2026-12-05; outputs byte-identical (`_sanity/run2/`). To verify, run each `py/*.py` and compare to `py/*.out` |
| Code width | On-screen code (`baseline.py` lines 9–14; `model.py` lines 17–30) is ≤ 35 characters per line, shown verbatim. Reflowed before rendering; outputs unchanged |

## Claims

| # | Beat | Claim (spoken or on screen) | Evidence | Status |
|---|---|---|---|---|
| 1 | B01 | Real card data: nearly 285,000 transactions, 492 fraud | S1; `data.out` (284,807 · 492) | ✓ |
| 2 | B01 | Fraud share about 0.17% (on screen) | `data.out` 0.173% (492 ÷ 284,807 = 0.1727%); S1 says 0.172% | ✓, Flag B |
| 3 | B01 | A model that never says fraud: 99.83% accuracy, catches none | `baseline.out` | ✓ |
| 4 | B03 | It ignores every input and always gives the most common answer | S5; `baseline.py` (`most_frequent`) | ✓ |
| 5 | B03 | Tested on the 30% held back, 148 frauds among them | `data.py`, `data.out` (85,443 · 148) | ✓ |
| 6 | B04 | Four boxes: 85,295 passed · 0 false alarms · 0 caught · 148 missed | `baseline.out` | ✓ |
| 7 | B05 | Accuracy = right answers ÷ all answers | S2 | ✓ |
| 8 | B05 | 99.8% of transactions are legitimate | `data.out` (1 − 0.173%); test set 85,295 ÷ 85,443 = 99.83% | ✓ |
| 9 | B05 | Getting those right is almost the entire score; accuracy never asks about the fraud | arithmetic on `baseline.out`; S2 ("despite being useless"); S3 ("an artifact of the class imbalance") | ✓ |
| 10 | B06 | Recall: of the real frauds, how many caught; 0 of 148 | S2; `baseline.out` | ✓ |
| 11 | B06 | Precision: of its alarms, how many real; none raised, nothing to measure | S2 (NaN); `baseline.out` "undefined (no alarms)" | ✓, Flag D |
| 12 | B07–B08 | A real model gives each transaction a fraud probability; a cutoff turns it into yes/no | `model.py` (`predict_proba`, `p >= cut`) | ✓ |
| 13 | B08 | Four cutoffs, 90% down to 1% | `model.py` (.9, .5, .1, .01) | ✓ |
| 14 | B09 | Accuracy 99.76%–99.93% | `model.out` | ✓, Flag E |
| 15 | B09 | Caught 70 → 124; false alarms 7 → 178 | `model.out` | ✓ |
| 16 | B10 | Most fraud caught (124 of 148) at lower accuracy than catching none (99.76% < 99.83%) | `model.out`, `baseline.out` | ✓ |
| 17 | B10 | "By accuracy, the useless model wins" | claim 16; S3 (same point with its own example) | ✓ |
| 18 | B11 | More fraud caught means more false alarms; precision 91% → 41% | `model.out` (90.9% → 41.1%); S2 ("inverse relationship") | ✓ |
| 19 | B11 | The right cutoff depends on what each mistake costs | S2 ("depend on the costs, benefits, and risks"); S3 ("cost-sensitive problems such as fraud detection") | ✓ |
| 20 | B12 | Accuracy answers neither question | S2, S3, S4 | ✓ |
| 21 | B13 | The handoff prompt asks for counts, precision, recall vs cutoff | instruction only; no claim | ✓ |

## Flags (approved by Supriya 2026-12-05, as suggested in PLAN.md)

- **Flag A: one split, one simple model.** The numbers are "this split, this model". Logistic regression is a
  standard simple model, not a production fraud system. The point doesn't depend on it.
- **Flag B: the 0.17% share.** 492 ÷ 284,807 = 0.1727%; S1 truncates to 0.172%. The video says "492 of 284,807" and
  "about 0.17%".
- **Flag C: anonymised features.** S1's publishers transformed 28 of 30 inputs. The video never shows or interprets
  them, only predictions.
- **Flag D: precision of the do-nothing model** is undefined (0 ÷ 0), shown as "undefined (no alarms)" (S2: NaN).
- **Flag E: accuracy isn't monotonic.** It peaks at cutoff 0.1 (99.93%), not 0.5. The video says only "barely
  moves" and the twist.
- **Flag F: licence.** OpenML lists "Public"; we cite the dataset paper as its page asks.

New, from writing the script (for your review in PEDAGOGY.md):

- **Flag G: "missed fraud vs blocked honest customer" (B11).** "Blocked" is our plain example of what a false alarm
  costs; the dataset doesn't record what happened to flagged transactions. S2 and S3 support the general point (costs
  decide the threshold), not this particular cost. **Suggest** no change; it's framed as an example ("depends on what
  a missed fraud costs, compared with blocking an honest customer").
- **Flag H: "money left out" (your decision 2).** The scripts no longer compute amounts at all, so nothing on screen
  or in `py/*.out` mentions money.
