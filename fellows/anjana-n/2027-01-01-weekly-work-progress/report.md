# Weekly Report: Week 27 (Phase 27)

**Project:** Mycroft — ECIS (Earnings Call Intelligence System) + Decision Scorecard
**Week:** December 27, 2026 – January 2, 2027

---

## Summary

- **Embedding visualization:** t-SNE/UMAP maps of transcripts, colored by sector, regime, and outcome, with zoom and hover.
- **Model evaluation tools:** confusion matrix heatmaps, an experiment tracker, and a what-if simulator.
- **Company and sector views:** company deep-dives, sector overviews, and an earnings calendar with risk scores.
- **UX and infrastructure:** annotations, a data quality dashboard, a responsive dark-mode UI with export, and redesigned navigation across 25+ views.

## PRs Merged

### Mycroft (ECIS)
- **[#128](https://github.com/nikbearbrown/mycroft/pull/128)
  - Repo: `nikbearbrown/mycroft`

### Humanitarians YouTube (Fellows)
- **[#716](https://github.com/nikbearbrown/humanitarians-youtube/pull/716) 
  - Repo: `nikbearbrown/humanitarians-youtube`

## Links to the Work

- **Studio modules:**
  - https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/studio/project.py
  - https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/studio/confusion.py
  - https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/studio/experiments.py
  - https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/studio/whatif.py
  - https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/studio/annotations.py
  - https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/studio/quality_board.py
- **Dashboard:**
  - https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/dashboard/views.py
  - https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/dashboard/shell.py
  - https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/dashboard/app.py
- **Tests:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/tests/test_phase27.py
- **Presentation:** https://github.com/nikbearbrown/humanitarians-youtube/tree/main/fellows/anjana-n/2027-01-01-weekly-work-progress/slides.html
- **Videos:** https://github.com/nikbearbrown/humanitarians-youtube/tree/main/fellows/anjana-n/2027-01-01-ecis-explained · https://github.com/nikbearbrown/humanitarians-youtube/tree/main/fellows/anjana-n/2027-01-01-open-vs-closed-explainer

---

## Work Completed

### Embedding Visualization

#### 1. t-SNE/UMAP Transcript Embedding Projections
- Projects transcript embeddings into 2D so clusters of similar calls can be explored visually.
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/studio/project.py
- **Status:** Complete

#### 2. Embedding Coloring by Sector, Regime & Outcome
- Colors the projections by sector, market regime, or revision outcome to reveal patterns.
- **Links:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/studio/project.py · https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/dashboard/views.py
- **Status:** Complete

#### 3. Interactive Zoom & Hover with Transcript Details
- Zoom and hover to see a transcript's details, signal summary, and key metrics.
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/dashboard/views.py
- **Status:** Complete

### Model Evaluation

#### 4. Confusion Matrix Heatmaps
- Confusion matrices for each model and quarter, color-coded by accuracy.
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/studio/confusion.py
- **Status:** Complete

#### 5. Experiment Tracker
- Logs model versions, hyperparameters, and training runs, with side-by-side comparison.
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/studio/experiments.py
- **Status:** Complete

#### 6. What-If Simulator
- Adjust feature values and watch predictions change in real time, across all models.
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/studio/whatif.py
- **Status:** Complete

### Company & Sector Views

#### 7. Company Deep-Dive View
- One page per company with its full signal history, model predictions, linguistic profile, and analytics.
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/dashboard/views.py
- **Status:** Complete

#### 8. Sector Overview View
- Sector health, mood index, risk scores, and company summaries at a glance.
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/dashboard/views.py
- **Status:** Complete

#### 9. Earnings Calendar with Predicted Risk Scores
- Upcoming earnings calls with predicted revision risk, confidence, and key signals.
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/dashboard/views.py
- **Status:** Complete

### UX & Infrastructure

#### 10. Annotation Layer
- Lets users tag signals with notes and corrections, for shared review and documenting manual overrides.
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/studio/annotations.py
- **Status:** Complete

#### 11. Data Quality Dashboard
- Completeness, missing values, and pipeline health across all data sources.
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/studio/quality_board.py
- **Status:** Complete

#### 12. UI/UX Overhaul
- Responsive layout, dark mode, and export across all dashboard views.
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/dashboard/shell.py
- **Status:** Complete

#### 13. Navigation Redesign
- Hierarchical menus, breadcrumbs, and cross-view links across 25+ views.
- **Links:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/dashboard/shell.py · https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/dashboard/app.py
- **Status:** Complete

### Dashboard

#### 14. New Views Wiring & Cross-View Filtering
- Connected all new views in Streamlit with shared filters, and sped up the heavy visualization views.
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/dashboard/app.py
- **Status:** Complete

### Debugging

#### 15. Debugging & Testing
- Fixed issues across the embedding maps, what-if simulator, company deep-dive, and UI overhaul; integration tests across all new views.
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/tests/test_phase27.py
- **Status:** Complete

### Research

#### 16. t-SNE/UMAP Best Practices for Embedding Visualization
- Perplexity and neighbor settings, and how to read the maps without over-interpreting them.
- **Link:** https://github.com/nikbearbrown/mycroft/tree/main/projects/ecis/docs/research
- **Status:** Complete

#### 17. Experiment Tracking Patterns Study
- Run logging, hyperparameter comparison, and model versioning, following MLflow and Weights & Biases.
- **Link:** https://github.com/nikbearbrown/mycroft/tree/main/projects/ecis/docs/research
- **Status:** Complete

#### 18. What-If Simulation UX Design Survey
- Interfaces for adjusting features and showing prediction changes in real time.
- **Link:** https://github.com/nikbearbrown/mycroft/tree/main/projects/ecis/docs/research
- **Status:** Complete

#### 19. API Design Patterns for Financial ML Systems
- Endpoints, authentication, rate limits, and response formats, as a Phase 28 pre-read.
- **Link:** https://github.com/nikbearbrown/mycroft/tree/main/projects/ecis/docs/research
- **Status:** Complete

#### 20. Docker Containerization for Multi-Model Pipelines
- Service composition, GPU allocation, and model serving, as a Phase 28 pre-read.
- **Link:** https://github.com/nikbearbrown/mycroft/tree/main/projects/ecis/docs/research
- **Status:** Complete

### Artifact

#### 21. What-If Prediction Playground
- Interactive artifact: adjust signal values and see predictions change across all model families, with feature contributions.
- **Links:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/studio/whatif.py · https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/dashboard/views.py
- **Status:** Complete

### Presentation and Reporting

#### 22. Weekly Presentation (Phase 27)
- Phase 27 progress: embedding maps, the what-if simulator, company deep-dives, and the UI overhaul.
- **Link:** https://github.com/nikbearbrown/humanitarians-youtube/tree/main/fellows/anjana-n/2027-01-01-weekly-work-progress/slides.html
- **Status:** Complete

#### 23. Weekly Report
- Phase 27 deliverables, decisions, and next-sprint plan.
- **Link:** https://github.com/nikbearbrown/humanitarians-youtube/tree/main/fellows/anjana-n/2027-01-01-weekly-work-progress/REPORT.md
- **Status:** Complete

### Video

- **Concept, ideas, narration, and direction:** original work.
- **Assembly:** Claude, using the video generation tool created by Humanitarians AI.

#### 24. Video: "ECIS Episode 22: Weekly Project Update"
- Embedding maps, the what-if simulator, company deep-dives, and a UI overhaul that brings 30+ views into one navigable dashboard.
- **Links:** https://github.com/nikbearbrown/humanitarians-youtube/tree/main/fellows/anjana-n/2027-01-01-ecis-explained · https://drive.google.com/drive/folders/12vkEElWErp8ZWgSh7c0eaH1shEAju6Hs
- **Status:** Complete

#### 25. Video: "Open vs Closed Models Explainer"
- What "open" means for AI models, the trade-off between control and convenience, the cost crossover point, and how to choose for what you're building.
- **Links:** https://github.com/nikbearbrown/humanitarians-youtube/tree/main/fellows/anjana-n/2027-01-01-open-vs-closed-explainer · https://drive.google.com/drive/folders/1PUX_6Bcu_VKDepQFjZRQjiMZNkWEig0U
- **Status:** Complete