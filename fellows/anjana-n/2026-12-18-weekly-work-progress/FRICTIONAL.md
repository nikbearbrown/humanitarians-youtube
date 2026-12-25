# Friction Log: Week 25 (Phase 25)

**Project:** Mycroft — ECIS + Decision Scorecard
**Week:** December 13 – December 19, 2026

---

## 1. Focus of the week

- **Evaluation:** the week went into testing the pipeline that already exists.
- **Walk-forward backtesting:** six model families tested quarter by quarter across 20 quarters.
- **Component impact:** 10 components removed one at a time to measure what each adds.
- **Fairness audit:** accuracy compared across sectors and company sizes, with fixes recommended.
- **Dashboard:**
  - rolling accuracy curves
  - component contribution chart
  - sector heatmap
  - company-size equity metrics

## 2. What was tried, and what was expected

- **Backtesting:** expected all 120 runs (six model families × 20 quarters) to finish in reasonable time on a single thread.
- **Component impact:** expected each component to be removable on its own, with the rest of the pipeline unaffected.
- **Fairness audit:** expected every sector to have enough test data for a reliable comparison.
- **Company-size tiers:** expected fixed thresholds to sort companies cleanly into large, mid, and small.

## 3. Points of resistance, and next steps taken

### Removing spillover modeling broke the GNN (load-bearing)
- **What happened:** the GNN's connections between companies come from the spillover model. Removing spillover left the GNN with no graph to work on.
- **Next step:** spillover was replaced with static edge weights for that run, rather than removed fully.
- **Lesson:** the pipeline's components are less independent than its modular design suggests.

### Removing components broke model loading
- **What happened:** the models expect features in fixed positions. Taking a component out shifted every feature after it, so the saved models no longer loaded correctly.
- **Next step:** the feature pipeline is rebuilt for each run instead of loading pre-trained models. About 30 minutes went into this.
- **Lesson:** features should be referenced by name, not position, so the pipeline can handle changes to the feature set. This would also help with future retraining.

### The full backtest was too slow
- **What happened:** 120 evaluation runs on a single thread were estimated at more than 8 hours.
- **Next step:** runs were parallelized by model family and intermediate features cached. About 40 minutes went into restructuring.
- **Lesson:** a full backtest is a periodic audit, not something that can run on every change. That matters for how quickly a retrained model could be validated.

### Some sectors had too little data to audit
- **What happened:** two sectors had fewer than 10 test samples after the time-based split.
- **Next step:** they were merged with neighboring sectors so the results would be statistically meaningful.
- **Lesson:** merging hides detail. The segments with the least data, such as niche sectors and small companies, are also the most likely to hide the biases the audit is meant to find.

### Fixed size thresholds misclassified companies
- **What happened:** companies near threshold moved between tiers from one quarter to the next.
- **Next step:** tiers are now based on percentiles within the 25-company set.
- **Lesson:** percentile tiers shift if the company set changes. They work for this audit, but tracking performance over time will need fixed tiers alongside them.

## 4. AI and other contributions: accepted, changed, rejected

### Claude + Humanitarians AI video generation tool
- **Original work:** the concept, ideas, narration, and direction for both videos.
- **Claude's part:** assembled the videos using the video generation tool created by Humanitarians AI.

### Claude (artifact)
- **Model Family Scorecard:** a one-page comparison of every model family across every Scorecard metric.

### Gru (SDD session)
- Documented this week's evaluation design and findings.

### Eddy
- Reviewed "How to Evaluate a Machine Learning Model, End to End" before publication.

## 5. Understood now, and still unresolved

### Understood
- **Honest evaluation has to follow time order.** Walk-forward testing is the first evaluation with no chance of using future data.
- **Modular doesn't mean independent.** Removing one component can break another.

### Unresolved
- None