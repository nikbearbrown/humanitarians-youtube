# Weekly Report: Week 25 (Phase 25)

**Project:** Mycroft — ECIS (Earnings Call Intelligence System) + Decision Scorecard
**Week:** December 13 – December 19, 2026
**Total hours:** 31.5

---

## Summary

Week 25 evaluated the pipeline instead of adding features. It asked whether the system works, and whether it works fairly.

- **Walk-forward backtesting:** every model family was tested quarter by quarter across 20 quarters, using only data available at the time.
  - accuracy, Brier score, and skill score tracked for each model
  - strong and weak periods identified for each model
- **Component impact:** each of 10 components was removed in turn to measure what it adds.
  - components ranked by contribution
  - places where the pipeline could be simplified identified
- **Fairness audit:** accuracy compared across sectors and company sizes.
  - fixes recommended for each segment
- **Dashboard additions:**
  - rolling accuracy curves
  - a component contribution chart
  - a sector accuracy heatmap
  - company-size equity metrics

---
## PRs Merged

### Mycroft (ECIS)
- **[#113](https://github.com/nikbearbrown/mycroft/pull/113) — ECIS phase 25 updates for the week of 2026-12-18**
  - Repo: `nikbearbrown/mycroft`
  - Branch: `anjana-s/2026-12-18-update-ecis`

### Humanitarians YouTube (Fellows)
- **[#633](https://github.com/nikbearbrown/humanitarians-youtube/pull/633) — Add 2026-12-18 video deliverables under fellows/anjana-n**
  - Repo: `nikbearbrown/humanitarians-youtube`
  - Branch: `anjana-n/video-deliverables-update-2026-12-18`

## Links to the Work

- **Model validation:**
  - https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/validation/walkforward.py
  - https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/validation/models.py
- **Component impact:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/validation/impact.py
- **Fairness audit:**
  - https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/validation/sectors.py
  - https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/validation/caps.py
- **Dashboard views:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/dashboard/views.py
- **Tests:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/tests/test_phase25.py
- **Weekly presentation:** https://github.com/nikbearbrown/humanitarians-youtube/tree/main/fellows/anjana-n/2026-12-18-weekly-work-progress/slides.html
- **Substack article:** https://mycroftproject.substack.com/p/evaluate-ml-model-end-to-end-calibration-metrics
- **Videos:**
  - https://github.com/nikbearbrown/humanitarians-youtube/tree/main/fellows/anjana-n/2026-12-18-ecis-explained
  - https://github.com/nikbearbrown/humanitarians-youtube/tree/main/fellows/anjana-n/2026-12-18-ml-eval-explainer

---

## Work Completed

### Model Validation

#### 1. Walk-Forward Backtesting Framework
*Development · Model Validation*
- Trains on all quarters up to a point, predicts the next quarter, then moves forward one quarter and repeats.
- **Deliverable:** walk-forward backtesting framework with expanding window
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/validation/walkforward.py
- **Status:** Complete

#### 2. Cross-Model Family Backtesting
*Development · Model Validation*
- Ran the walk-forward backtest for every model family:
  - tree-based models (XGBoost, LightGBM, Random Forest, CatBoost)
  - sequence models (LSTM, GRU)
  - the Temporal Fusion Transformer
  - the multi-task model
  - the GNN
- **Deliverable:** walk-forward results across all model families
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/validation/models.py
- **Status:** Complete

#### 3. Rolling Accuracy & Metric Tracking
*Development · Model Validation*
- Tracked accuracy, Brier score, and skill score for each model in each quarter, to show how performance changes over time.
- **Deliverable:** rolling metric time-series per model per quarter
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/validation/walkforward.py
- **Status:** Complete

#### 4. Model Strength & Weakness Period Identification
*Development · Model Validation*
- Identified when each model does well or poorly, and linked those periods to market regime, sector conditions, and data characteristics.
- **Deliverable:** per-model strength/weakness period analysis report
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/validation/walkforward.py
- **Status:** Complete

### Component Impact

#### 5. Systematic Component Ablation Study
*Development · Component Impact*
- Removed each of 10 pipeline components one at a time and measured the effect on prediction accuracy:
  - calibration
  - contradiction detection
  - uncertainty ensemble
  - spillover modeling
  - analyst intelligence
  - attention weighting
  - topic modeling
  - signal decay
  - false positive filtering
  - multi-quarter chaining
- Removing spillover modeling broke the GNN, which depends on it, so static edge weights were used for that run.
- **Deliverable:** component ablation study with per-component impact measurements
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/validation/impact.py
- **Status:** Complete

#### 6. Component Contribution Ranking
*Development · Component Impact*
- Ranked every component by how much it adds to accuracy.
- Shows which components are worth their complexity and where the pipeline could be simplified.
- **Deliverable:** component contribution ranking with simplification recommendations
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/validation/impact.py
- **Status:** Complete

### Fairness Audit

#### 7. Per-Sector Accuracy Breakdown
*Development · Fairness Audit*
- Measured accuracy for each GICS sector in the 25-company set, to find sectors where the system does better or worse than average.
- Two sectors with fewer than 10 test samples were merged with neighboring sectors so the results would be statistically meaningful.
- **Deliverable:** per-sector accuracy analysis across GICS sectors
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/validation/sectors.py
- **Status:** Complete

#### 8. Market Cap Equity Audit
*Development · Fairness Audit*
- Compared accuracy for large, mid, and small companies, and flagged any systematic gaps.
- Size tiers are based on percentiles within the company set, because fixed dollar thresholds misclassified companies near the boundaries.
- **Deliverable:** market cap equity audit with bias identification
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/validation/caps.py
- **Status:** Complete

#### 9. Bias Mitigation Recommendations
*Development · Fairness Audit*
- Documented the biases found across sectors and company sizes.
- Recommended fixes for each segment, such as recalibration, more training data, or adjusting confidence.
- **Deliverable:** bias mitigation recommendations per segment
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/validation/sectors.py
- **Status:** Complete

### Dashboard

#### 10. Backtesting Results with Rolling Accuracy Curves
*Development · Dashboard*
- Shows each model's accuracy over time across the backtest period.
- **Deliverable:** rolling accuracy curve dashboard view per model
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/dashboard/views.py
- **Status:** Complete

#### 11. Component Contribution Bar Chart
*Development · Dashboard*
- Shows how much each component adds to accuracy, from the ablation study.
- **Deliverable:** component contribution bar chart dashboard view
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/dashboard/views.py
- **Status:** Complete

#### 12. Sector Accuracy Heatmap
*Development · Dashboard*
- Shows accuracy by GICS sector, color-coded by tier.
- **Deliverable:** sector accuracy heatmap dashboard view
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/dashboard/views.py
- **Status:** Complete

#### 13. Market Cap Equity Metrics
*Development · Dashboard*
- Shows accuracy for each company-size tier, with bias indicators and the size of each gap.
- **Deliverable:** market cap equity metrics dashboard view
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/dashboard/views.py
- **Status:** Complete

### Debugging

#### 14. Debugging & Testing
*Development · Debugging*
- Resolved issues across the backtesting framework, the ablation study, and the fairness audit. 
- **Deliverable:** resolved issues and verified fixes
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/tests/test_phase25.py
- **Status:** Complete

### Research

#### 15. Walk-Forward Validation Best Practices Review
*Research · Model Validation*
- Reviewed walk-forward validation for financial ML, including expanding windows, time-based splits, and preventing lookahead in quarterly predictions.
- **Deliverable:** research notes on walk-forward validation methods
- **Link:** https://github.com/nikbearbrown/mycroft/tree/main/projects/ecis/docs/research
- **Status:** Complete

#### 16. Component Impact Analysis Design Study
*Research · Component Analysis*
- Studied how to measure each component's contribution in a multi-component pipeline, including ablation study methods.
- **Deliverable:** research notes on component impact analysis design
- **Link:** https://github.com/nikbearbrown/mycroft/tree/main/projects/ecis/docs/research
- **Status:** Complete

#### 17. Fairness Metrics Across Company Sizes and Sectors
*Research · Fairness*
- Surveyed fairness metrics and audit frameworks for detecting bias in financial prediction across company sizes and sectors.
- **Deliverable:** research notes on fairness metrics for financial ML
- **Link:** https://github.com/nikbearbrown/mycroft/tree/main/projects/ecis/docs/research
- **Status:** Complete

#### 18. Human vs Model Comparison Methodologies Review
*Research · Human Baseline*
- Reviewed how studies compare ML predictions against analysts and other human experts. This is preparation for Phase 26.
- **Deliverable:** research notes on human-model comparison frameworks
- **Link:** https://github.com/nikbearbrown/mycroft/tree/main/projects/ecis/docs/research
- **Status:** Complete

#### 19. A/B Testing Design for ML Model Rollout
*Research · A/B Testing*
- Reviewed A/B testing for rolling out ML models, including traffic splitting, choosing metrics, and statistical power. This is preparation for Phase 26.
- **Deliverable:** research notes on A/B testing for ML deployment
- **Link:** https://github.com/nikbearbrown/mycroft/tree/main/projects/ecis/docs/research
- **Status:** Complete

#### 20. Model Freshness & Retraining Trigger Strategies
*Research · Model Freshness*
- Studied when to retrain models in changing conditions: on a schedule, when performance drops, or when the data shifts. This is preparation for Phase 26.
- **Deliverable:** research notes on retraining trigger strategies
- **Link:** https://github.com/nikbearbrown/mycroft/tree/main/projects/ecis/docs/research
- **Status:** Complete

### Writing

#### 21. Substack Article: "How to Evaluate a Machine Learning Model, End to End"
*Writing · Substack Article*
- A complete walkthrough of evaluating an ML model.
- Covers the gap between offline metrics and real-world performance, with practical evaluation frameworks.
- **Deliverable:** published Substack article
- **Link:** https://mycroftproject.substack.com/p/evaluate-ml-model-end-to-end-calibration-metrics
- **Status:** Complete (published)

### Artifact

#### 22. Model Family Scorecard
*Artifact · Claude Artifact*
- One-page comparison of every model family across every Scorecard metric: trees, LSTM, GRU, TFT, multi-task, and GNN.
- **Deliverable:** Claude Artifact: Model Family Scorecard
- **Link:** https://github.com/nikbearbrown/mycroft/tree/main/projects/ecis/docs/artifacts
- **Status:** Complete

### Presentation and Reporting

#### 23. Weekly Presentation (Phase 25)
*Documentation · Presentation*
- Prepared and delivered the Phase 25 progress presentation.
- **Deliverable:** Phase 25 weekly presentation
- **Link:** https://github.com/nikbearbrown/humanitarians-youtube/tree/main/fellows/anjana-n/2026-12-18-weekly-work-progress/slides.html
- **Status:** Complete

#### 24. Weekly Report
*Documentation · Report*
- Wrote the weekly progress report summarizing the Phase 25 deliverables, technical decisions, and next-sprint planning.
- **Deliverable:** Week 25 progress report
- **Link:** https://github.com/nikbearbrown/humanitarians-youtube/tree/main/fellows/anjana-n/2026-12-18-weekly-work-progress/REPORT.md
- **Status:** Complete

### Video

Both videos follow the same split.
- **Concept, ideas, narration, and direction:** original work.
- **Assembly:** Claude, using the video generation tool created by Humanitarians AI.

#### 25. Video: "ECIS Episode 20: Weekly Project Update"
*Documentation · Video Production*
- Weekly Mycroft ECIS project update. 
- **Deliverable:** Video: ECIS Episode 20
- **Links:**
  - https://github.com/nikbearbrown/humanitarians-youtube/tree/main/fellows/anjana-n/2026-12-18-ecis-explained
  - https://drive.google.com/drive/folders/1iUjWNFjs7zSyzhzKxqz8RzqwDZAgulvY
- **Status:** Complete

#### 26. Video: "ML Evaluation Explainer"
*Documentation · Video Production*
- STEM educational video on evaluating machine learning models.
- Covers why accuracy can mislead, the precision-recall trade-off, confusion matrices, calibration diagrams, and rules for splitting data.
- **Deliverable:** Video: ML Evaluation Explainer
- **Links:**
  - https://github.com/nikbearbrown/humanitarians-youtube/tree/main/fellows/anjana-n/2026-12-18-ml-eval-explainer
  - https://drive.google.com/drive/folders/1UkehnoivH26rdAITiuCT0mak3paJRK-l
- **Status:** Complete