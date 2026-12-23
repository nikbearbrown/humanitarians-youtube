# Weekly Report: Week 26 (Phase 26)

**Project:** Mycroft — ECIS (Earnings Call Intelligence System) + Decision Scorecard
**Week:** December 20 – December 26, 2026
**Total hours:** 28.0

---

## Summary

- **Consensus benchmarking:** ECIS compared with analyst consensus on accuracy, calibration, and timing.
- **Model governance:** A/B testing, model freshness scoring, and automated retraining triggers.
- **Feature store:** versioned features with lineage  rollback
- **Dashboard:** consensus leaderboard, A/B results, freshness indicators, and feature store browser.

## PRs Merged

### Mycroft (ECIS)
- **[#122](https://github.com/nikbearbrown/mycroft/pull/122) — Adds phase 26 of the ECIS project, covering the week of 2026-12-25, under projects/ecis/.**
  - Repo: `nikbearbrown/mycroft`
  - Branch: `anjana-s/phase-26-update`

### Humanitarians YouTube (Fellows)
- **[#669](https://github.com/nikbearbrown/humanitarians-youtube/pull/669) — Add 2026-12-25 video deliverables under fellows/anjana-n**
  - Repo: `nikbearbrown/humanitarians-youtube`
  - Branch: `anjana-n/weekly-video-update-2026-12-25`

## Links to the Work

- **Code:**
  - https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/prediction/consensus.py
  - https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/governance/consensus.py
  - https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/governance/abtest.py
  - https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/governance/freshness.py
  - https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/governance/feature_store.py
- **Dashboard views:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/dashboard/views.py
- **Tests:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/tests/test_phase26.py
- **Presentation:** https://github.com/nikbearbrown/humanitarians-youtube/tree/main/fellows/anjana-n/2026-12-25-weekly-work-progress/slides.html
- **Article:** https://mycroftproject.substack.com/p/ab-testing-ml-models-production-finance
- **Videos:** https://github.com/nikbearbrown/humanitarians-youtube/tree/main/fellows/anjana-n/2026-12-25-ecis-explained · https://github.com/nikbearbrown/humanitarians-youtube/tree/main/fellows/anjana-n/2026-12-25-ab-testing-explainer

---

## Work Completed

### Consensus Benchmarking

#### 1. Analyst Consensus Estimate Collection
- Built a historical database of analyst consensus estimates for the 25 companies.
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/prediction/consensus.py
- **Status:** Complete

#### 2. ECIS vs Analyst Consensus Accuracy Comparison
- Compared ECIS and consensus on guidance direction accuracy across all companies and quarters.
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/governance/consensus.py
- **Status:** Complete

#### 3. Calibration Comparison & Timing Evaluation
- Compared calibration, and whether ECIS spots revisions before consensus shifts.
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/governance/consensus.py
- **Status:** Complete

#### 4. Early Signal Detection Analysis
- Measured how far ahead of consensus revisions ECIS signals appear (21 companies with complete data).
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/governance/consensus.py
- **Status:** Complete

### Model Governance

#### 5. A/B Testing Framework
- Sector-stratified A/B testing with significance tests for model comparison.
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/governance/abtest.py
- **Status:** Complete

#### 6. Model Freshness Scoring
- One freshness score per model from concept drift, prediction decay, and embedding drift.
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/governance/freshness.py
- **Status:** Complete

#### 7. Automated Retraining Triggers
- Retraining recommendations when freshness drops below a threshold.
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/governance/freshness.py
- **Status:** Complete

### Feature Infrastructure

#### 8. Feature Store with Versioned Vectors
- Versioned feature vectors with lineage and freshness metadata.
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/governance/feature_store.py
- **Status:** Complete

#### 9. Feature Version Rollback Capability
- Restores earlier feature versions; pruned features kept read-only for reproducibility.
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/governance/feature_store.py
- **Status:** Complete

#### 10. Feature Flagging
- Alerts when a feature goes too long without updating.
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/governance/feature_store.py
- **Status:** Complete

### Dashboard

#### 11. Analyst Consensus Comparison Leaderboard
- ECIS vs consensus on accuracy, calibration, and timing.
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/dashboard/views.py
- **Status:** Complete

#### 12. A/B Test Results Panel
- Effects and significance for current and past experiments.
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/dashboard/views.py
- **Status:** Complete

#### 13. Model Freshness Indicators
- Freshness scores and retraining recommendations per model.
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/dashboard/views.py
- **Status:** Complete

#### 14. Feature Store Version Browser
- Feature versions, lineage, freshness, and rollbacks.
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/dashboard/views.py
- **Status:** Complete

### Debugging

#### 15. Debugging & Testing
- Fixed missing consensus data handling, unbalanced A/B groups, and pruned-feature references; integration tests across new components.
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/tests/test_phase26.py
- **Status:** Complete

### Research

#### 16. Analyst Consensus Data Sources & Benchmarking Methodologies
- Consensus data sources and fair comparison methods.
- **Link:** https://github.com/nikbearbrown/mycroft/tree/main/projects/ecis/docs/research
- **Status:** Complete

#### 17. A/B Testing Design for ML Model Rollout
- Stratified assignment, treatment effects, and significance thresholds.
- **Link:** https://github.com/nikbearbrown/mycroft/tree/main/projects/ecis/docs/research
- **Status:** Complete

#### 18. Model Freshness & Retraining Strategies
- Performance-based triggers and automated retraining.
- **Link:** https://github.com/nikbearbrown/mycroft/tree/main/projects/ecis/docs/research
- **Status:** Complete

#### 19. SEC EDGAR API for 10-K, 10-Q, 8-K Extraction
- Filing extraction, as a Phase 27 pre-read.
- **Link:** https://github.com/nikbearbrown/mycroft/tree/main/projects/ecis/docs/research
- **Status:** Complete

#### 20. Insider Transaction Signal Extraction from Form 4
- Insider buying and selling as a signal, as a Phase 27 pre-read.
- **Link:** https://github.com/nikbearbrown/mycroft/tree/main/projects/ecis/docs/research
- **Status:** Complete

#### 21. FRED Macro Data Integration for Financial ML
- Macroeconomic data as features, as a Phase 27 pre-read.
- **Link:** https://github.com/nikbearbrown/mycroft/tree/main/projects/ecis/docs/research
- **Status:** Complete

### Writing

#### 22. Substack Article: "A/B Testing Machine Learning Models in Production"
- Why A/B testing ML models is hard, and why finance needs conservative rollout rules.
- **Link:** https://mycroftproject.substack.com/p/ab-testing-ml-models-production-finance
- **Status:** Complete 

### Artifact

#### 23. A/B Test Simulator
- Interactive demo of how group sizes, sector rules, and significance levels affect results.
- **Link:** https://github.com/nikbearbrown/mycroft/tree/main/projects/ecis/docs/artifacts
- **Status:** Complete

### Presentation and Reporting

#### 24. Weekly Presentation (Phase 26)
- Phase 26 progress: benchmarking, A/B testing, freshness, and the feature store.
- **Link:** https://github.com/nikbearbrown/humanitarians-youtube/tree/main/fellows/anjana-n/2026-12-25-weekly-work-progress/slides.html
- **Status:** Complete

#### 25. Weekly Report
- Phase 26 deliverables, decisions, and next-sprint plan.
- **Link:** https://github.com/nikbearbrown/humanitarians-youtube/tree/main/fellows/anjana-n/2026-12-25-weekly-work-progress/REPORT.md
- **Status:** Complete

### Video

- **Concept, ideas, narration, and direction:** original work.
- **Assembly:** Claude, using the video generation tool created by Humanitarians AI.

#### 26. Video: "ECIS Episode 21: Weekly Project Update"
- Consensus benchmarking, A/B testing, model freshness, and the feature store.
- **Links:** https://github.com/nikbearbrown/humanitarians-youtube/tree/main/fellows/anjana-n/2026-12-25-ecis-explained · https://drive.google.com/drive/folders/1sy4od_MrFplefb-H4d48slYCB_XOe2Hz
- **Status:** Complete

#### 27. Video: "A/B Testing Explainer"
- Offline metrics vs real tests, fair splits, significance, guardrail metrics, and the four-checkpoint gate.
- **Links:** https://github.com/nikbearbrown/humanitarians-youtube/tree/main/fellows/anjana-n/2026-12-25-ab-testing-explainer · https://drive.google.com/drive/folders/1BzU9n2QwNSp6MRMNw6T6V-othg9prjho
- **Status:** Complete