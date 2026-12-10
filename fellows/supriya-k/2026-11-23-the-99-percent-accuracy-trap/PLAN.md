# PLAN — the-99-percent-accuracy-trap (cli-explainer)

**Status: APPROVED 2026-12-05** (decisions 1–3 as suggested: ULB/Worldline data, counts only, cutoffs 0.9/0.5/0.1/0.01; flags A–F approved).
Voice `af_bella` (Bella), persona none, narrator identity "Supriya". Title "The 99% Accuracy Trap".
Same depth standard as `from-rules-to-rag` and the last two reels.

## The dataset (decision 1)

**Real, public, downloaded and checked:** Credit Card Fraud Detection, Worldline and the Machine Learning Group
of ULB (Université Libre de Bruxelles); Dal Pozzolo, Caelen, Johnson, Bontempi, CIDM 2015. Hosted on OpenML
(dataset 1597, licence listed "Public"). Real card transactions by European cardholders over two days in
September 2013: **284,807 transactions, 492 fraud** (about 0.17%). The 28 input features are anonymised by
the publishers (PCA, for confidentiality); only Time and Amount are raw. File MD5 matches OpenML's record
(178bcf9b…). It runs locally in seconds. `py/data.py` downloads it from OpenML if missing and checks the MD5.
The 150 MB file itself is not committed (GitHub's limit is 100 MB).

## What the real demo found (`py/*.out`, each run twice, byte-identical)

Same 70/30 split every run (stratified, seed 6): **85,443 test transactions, 148 fraud.**

1. **The do-nothing model** (`baseline.py`, scikit-learn's `DummyClassifier`, "most frequent"): it calls
   every transaction legitimate.
   - **Accuracy 99.83%. Recall 0%: caught 0 of 148 frauds.** 0 false alarms. Precision is undefined (it never
     raised an alarm, so 0 ÷ 0).
   - Confusion matrix: 85,295 legit passed · 0 false alarms · **148 frauds missed** · 0 caught.
2. **A real model** (`model.py`, logistic regression, standard scaled), with its yes/no threshold moved:

   | threshold | accuracy | frauds caught (recall) | alarms that were fraud (precision) | false alarms |
   |---|---|---|---|---|
   | 0.9 | 99.90% | 70 of 148 (47.3%) | 90.9% | 7 |
   | 0.5 (the usual default) | 99.92% | 89 of 148 (60.1%) | 89.0% | 11 |
   | 0.1 | 99.93% | 114 of 148 (77.0%) | 79.2% | 30 |
   | 0.01 | **99.76%** | **124 of 148 (83.8%)** | 41.1% | 178 |

   - Accuracy barely moves (99.76–99.93%), while caught fraud swings from 47% to 84%.
   - **The twist:** the setting that catches the most fraud (124 of 148) has *lower* accuracy than the model that
     catches none (99.76% < 99.83%). Accuracy would rank the useless model above it.
   - The real trade-off: catching more fraud costs more false alarms (7 → 178), and precision falls (91% → 41%).

## Sources (primary, read at source)

| | Source | Used for |
|---|---|---|
| S1 | The dataset: OpenML 1597 description; Dal Pozzolo et al., CIDM 2015 (dataset citation) | counts, provenance, anonymised features |
| S2 | Google, Machine Learning Crash Course, "Classification: Accuracy, recall, precision": "a model that predicts negative 100% of the time would score 99% on accuracy, despite being useless"; "precision and recall often show an inverse relationship"; a model that never predicts positive gives precision "NaN" | the trap, the trade-off, undefined precision |
| S3 | Le Borgne, Siblini, Lebichot, Bontempi (ULB), *Reproducible Machine Learning for Credit Card Fraud Detection — Practical Handbook*, §4.2: all-genuine scores high, "an artifact of the class imbalance of the dataset. The predictor is mostly useless since it does not detect any fraudulent transactions"; the error rate "gives the same weight to false negatives and false positives" | why accuracy fails for fraud (same research group as the data) |
| S4 | Saito & Rehmsmeier, "The Precision-Recall Plot Is More Informative than the ROC Plot…", PLOS ONE 2015: precision "reveals differences in performance that go unnoticed when using accuracy" | peer-reviewed support |
| S5 | scikit-learn 1.6 docs, `DummyClassifier`: "makes predictions that ignore the input features… serves as a simple baseline" | what the do-nothing model is |

## Beats (15, about 440 words; target under ~175s so the 9:16 is full-length)

| Beat | Type | Content |
|---|---|---|
| B00 INTRO | composer | "Hi, I am Supriya and this video is about why a model can be 99% accurate and still catch nothing, and what to measure instead." |
| B01 PROBLEM | Manim | The real data: 284,807 card transactions, 492 fraud. A "model" that never says fraud: **99.83% accurate**. It catches **0 of 148**. |
| B02 CLI | composer | `claude "score a model that never flags fraud on the real card-fraud data"` |
| B03 CODE | code | `py/baseline.py` (the do-nothing model + scoring) |
| B04 OUTPUT | Manim | The confusion matrix as four boxes: 85,295 legit passed · 0 false alarms · **148 frauds missed** · 0 caught. Every fraud went through. |
| B05 WHY | Manim | Accuracy = right answers ÷ all answers. 99.8% of transactions are legitimate, so getting those right is almost the whole score. It never asks about the fraud. |
| B06 WHAT TO MEASURE | Manim | Recall: of the real frauds, how many did it catch? (0 of 148.) Precision: of its alarms, how many were real fraud? (No alarms: undefined.) |
| B07 CLI (change) | composer | `claude "train a real model, then move its threshold and score each setting"` |
| B08 CODE | code | `py/model.py` (the threshold loop) |
| B09 OUTPUT | Manim | The four thresholds as rows: accuracy column nearly frozen (99.76–99.93%); caught 70 → 124; false alarms 7 → 178. |
| B10 THE TWIST | Manim | The setting that catches 124 of 148 scores **lower** accuracy than catching none: 99.76% vs 99.83%. Accuracy would pick the useless model. |
| B11 THE TRADE-OFF | Manim | More caught ⇄ more false alarms; precision 91% → 41%. Which setting is right depends on what a missed fraud costs versus a blocked customer (S2, S3). |
| B12 SUMMARY | Manim | For rare events, ask two questions: how many of the real cases did it catch, and how many alarms were real? Accuracy answers neither. |
| B13 NEXT STEPS | composer | `claude "for my model, show the confusion matrix, precision and recall, and how they change with the threshold"` |
| B14 OUTRO | outro | "The 99% Accuracy Trap. I am Supriya." |

## Decisions for you

1. **Dataset.** The ULB/Worldline card-fraud data above: real, public, runs locally. **Approve?** (No rare-disease
   dataset is needed; fraud carries the story and the brief names it first.)
2. **Money.** The dataset gives each transaction's Amount but **doesn't state the currency.** The 148 missed frauds
   total 15,605.81 in that unit. **Suggest** leaving money out and using counts ("148 frauds, every one let through").
   Alternatively, show "15,605.81 (currency not stated in the dataset)".
3. **Thresholds shown.** 0.9, 0.5, 0.1 and 0.01, which include the twist at 0.01. **Approve?**

## Flags (for FACTCHECK.md / PEDAGOGY.md)

- **A, one split, one simple model.** The numbers are "this split, this model". Logistic regression is a
  standard simple model, not a state-of-the-art fraud system. The point (accuracy hides the misses) doesn't depend
  on it.
- **B, the 0.17% share.** 492 ÷ 284,807 = 0.1727%. The dataset description says "0.172%" (it truncates); the
  video says "492 of 284,807" and "about 0.17%".
- **C, anonymised features.** The publishers transformed 28 of the 30 inputs for confidentiality. We never show or
  interpret the features, only the predictions.
- **D, precision of the do-nothing model.** It's undefined (0 ÷ 0), not 0%. Shown as "undefined (no alarms)".
- **E, accuracy isn't monotonic.** It peaks at 0.1 (99.93%), not at the default 0.5. The video says only "barely
  moves" and the twist.
- **F, licence.** OpenML lists the dataset as "Public"; we cite the dataset paper as its page asks.

## Hard requirements (unchanged)

1. 16:9 + 9:16, genuine 4K, `--vbitrate 40M`, ffprobe; flag low bitrate, don't pad.
2. 9:16 fills every beat type; 16:9 under ~175s so the 9:16 is full-length.
3. Intro exactly "Hi, I am Supriya and this video is about …".
4. "Supriya" handle on every beat.
5. `2026-11-23-the-99-percent-accuracy-trap.mp4` (3840×2160) and
   `2026-11-23-the-99-percent-accuracy-trap-vertical.mp4` (2160×3840).

## Gates

1. Plan — **APPROVED** 2026-12-05.
2. Demo run (`py/*.out`, byte-identical re-run) — **done** 2026-12-05.
3. Narration (410 words) + `FACTCHECK.md` (21 claims, 5 sources, flags A–H) + `PEDAGOGY.md` — written 2026-12-05; **GATE P PASS** (Supriya, 2026-12-05; G, H no change). Scripts no longer compute amounts (decision 2).
4. Audio → measure: **159.09s** (410 words) — under the ceiling first time, no tightening; 163.59s with the 4.5s
   endcard → full-length 9:16.
5. `scenes.py` + `short/scenes.py` + test renders — done (`_sanity/`; Gates A/W/B clean). Fixes on the way: underlines
   added in B01/B05 (Gate A "shapes never change"); portrait B01 grid laid out 30×20 to fit; portrait B04 boxes narrowed
   (rotated row labels 0.03 outside the safe edge).
6. 16:9 — **done 2026-12-05:** `2026-11-23-the-99-percent-accuracy-trap.mp4` — 3840×2160, 24 fps, 159.09s, **1.35 Mbps
   video** at `--vbitrate 40M` — **flagged, not padded; accepted as-is by Supriya 2026-12-05.** Gate V 0/0 on the master. Outro
   scale 1.5.
7. 9:16 — **done 2026-12-05:** `2026-11-23-the-99-percent-accuracy-trap-vertical.mp4` — 2160×3840, 24 fps, 163.59s (full
   length + endcard), **1.45 Mbps video** — **flagged, not padded; accepted as-is by Supriya 2026-12-05.** Gate V 0/0 on the clean
   master. Outro scale 1.5. END.png native 2160×3840 (same card as the last reels).

**Listen check: OK (Supriya, 2026-12-05):** "99%" in the intro, "ninety-nine point eight three", "a hundred forty-eight".

**Commit note:** `py/creditcard.arff` is a local symlink to the 150 MB dataset; `py/.gitignore` keeps it out.
`py/data.py` re-downloads it from OpenML and checks the MD5.
