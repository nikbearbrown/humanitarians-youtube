# Weekly Report: Week 23 (Phase 23)

**Project:** Mycroft — ECIS (Earnings Call Intelligence System) + Decision Scorecard
**Week:** November 29 – December 5, 2026
**Total hours:** 34.5

---

## Summary

Week 23 focused on production readiness.

- **Attention and learning:** signals now carry learned, context-dependent weights.
  - Contrastive learning on consecutive quarters captures what changed between calls.
- **Uncertainty models:** new uncertainty estimates feed a single combined score.
  - a Bayesian neural network
  - a Gaussian process
  - the existing conformal prediction, MC dropout, and ensemble disagreement
- **Notification system:** turns findings into alerts.
  - configurable thresholds
  - delivery by dashboard, email, and webhook
- **Dashboard additions:**
  - attention heatmaps
  - a five-method uncertainty panel
  - notification configuration, feed, and history

---

## PRs Merged

- **mycroft#100: ECIS phase 23 updates**
  - Repo: `nikbearbrown/mycroft`
  - Folder: `projects/ecis`

- **fellows#504: Add 2026-12-04 video deliverables under fellows/anjana-n**
  - Repo: `nikbearbrown/humanitarians-youtube`
  - Folders:
    - `fellows/anjana-n/2026-12-04-ecis-explained`
    - `fellows/anjana-n/2026-12-04-encoder-decoder-explainer`

---
## Links to the Work

- **Project Repository:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis
- **Weekly presentation:** https://github.com/nikbearbrown/humanitarians-youtube/tree/main/fellows/anjana-n/2026-12-04-weekly-work-progress/presentation-slides.html
- **Substack article:** https://mycroftproject.substack.com/p/scaled-dot-product-attention-queries-keys-values-finance
- **Videos:**
  - https://github.com/nikbearbrown/humanitarians-youtube/tree/main/fellows/anjana-n/2026-12-04-ecis-explained
  - https://github.com/nikbearbrown/humanitarians-youtube/tree/main/fellows/anjana-n/2026-12-04-encoder-decoder-explainer

---

## Work Completed

### Attention & Learning

#### 1. Attention-Based Signal Weighting
*Development · Attention & Learning*
- Replaced the fixed triangulation weights with learned attention weights that change with each prediction's context.
- For example, hedging can count most for one company while dodge scores count most for another.
- **Deliverable:** attention-based signal weighting module replacing static triangulation
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/attention/weighting.py
- **Status:** Complete

#### 2. Contrastive Learning on Transcript Pairs
*Development · Attention & Learning*
- Trains on pairs of transcripts from the same company in consecutive quarters.
- Learns what changed in the language between quarters, not just what the current quarter says.
- **Deliverable:** contrastive learning module with consecutive-quarter transcript pairs
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/attention/contrastive.py
- **Status:** Complete

#### 3. Change Embeddings as Predictive Feature
*Development · Attention & Learning*
- Added the learned quarter-over-quarter change representations as a new input to the guidance revision models.
- **Deliverable:** change embedding feature integration into prediction pipeline
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/attention/contrastive.py
- **Status:** Complete

### Uncertainty Models

#### 4. Bayesian Neural Network with Variational Inference
*Development · Uncertainty Models*
- Learns a range of plausible weights instead of a single set, so each prediction comes with its own uncertainty.
- Sampling reduced from 10 to 3 per training step, with caching, after training ran four times slower than a standard network.
- **Deliverable:** BNN module with variational inference uncertainty quantification
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/attention/bnn.py
- **Status:** Complete

#### 5. Gaussian Process Regression
*Development · Uncertainty Models*
- Gaussian process with a Matérn 5/2 kernel and automatic relevance determination, which learns how much each feature matters.
- Switched to a sparse version with inducing points once the data passed about 500 points.
- **Deliverable:** GP regression module with ARD kernel for uncertainty estimation
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/attention/gp.py
- **Status:** Complete

#### 6. Meta-Uncertainty Ensemble
*Development · Uncertainty Models*
- Combines five uncertainty methods into one score:
  - conformal prediction
  - MC dropout
  - ensemble disagreement
  - Bayesian neural network
  - Gaussian process
- **Deliverable:** five-method meta-uncertainty ensemble module
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/attention/ensemble.py
- **Status:** Complete

#### 7. Selective Prediction Threshold Update
*Development · Uncertainty Models*
- Recalibrated when the system abstains, using the combined uncertainty score.
- **Deliverable:** updated selective prediction thresholds with meta-uncertainty
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/attention/ensemble.py
- **Status:** Complete

### Notification System

#### 8. Signal Trigger Rule Engine
*Development · Notification System*
- Rule engine that raises alerts for six kinds of events
- **Deliverable:** signal trigger rule engine with six event categories
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/attention/rules.py
- **Status:** Complete

#### 9. Per-Alert Threshold Configuration
*Development · Notification System*
- Each alert type has its own threshold and a severity level
- **Deliverable:** per-alert threshold configuration with severity classification
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/attention/rules.py
- **Status:** Complete

#### 10. Suppression Logic & Cooldown Periods
*Development · Notification System*
- Cooldown periods, deduplication, and batching to prevent alert fatigue.
- Cooldowns are tracked per company and alert type, so one kind of alert no longer silences unrelated alerts for the same company.
- **Deliverable:** alert suppression module with cooldown and deduplication
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/attention/rules.py
- **Status:** Complete

#### 11. Multi-Channel Delivery
*Development · Notification System*
- Delivers alerts through dashboard push notifications, email digests, and webhooks to external systems.
- **Deliverable:** multi-channel delivery module (dashboard, email, webhook)
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/attention/notify.py
- **Status:** Complete

### Dashboard

#### 12. Attention Heatmaps per Prediction
*Development · Dashboard*
- Shows which signals the attention mechanism weighted most for each forecast.
- **Deliverable:** attention heatmap dashboard view
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/dashboard/views.py
- **Status:** Complete

#### 13. Uncertainty Comparison Panel
*Development · Dashboard*
- Shows all five uncertainty methods side by side for each prediction, so disagreements are visible.
- **Deliverable:** five-method uncertainty comparison dashboard panel
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/dashboard/views.py
- **Status:** Complete

#### 14. Notification Configuration Panel
*Development · Dashboard*
- Threshold sliders for each alert type.
- **Deliverable:** notification configuration dashboard panel with threshold sliders
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/dashboard/views.py
- **Status:** Complete

#### 15. Real-Time Notification Feed
*Development · Dashboard*
- Shows alerts
- **Deliverable:** real-time notification feed with severity filtering
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/dashboard/views.py
- **Status:** Complete

#### 16. Notification History Timeline
*Development · Dashboard*
- Lists past alerts with timestamps, severity, and resolution status, plus trends over time.
- **Deliverable:** notification history timeline dashboard view
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/dashboard/views.py
- **Status:** Complete

### Research

#### 17. Attention Mechanisms for Feature Weighting Review
*Research · Attention Mechanisms*
- Reviewed research on learned, context-dependent feature weighting in financial prediction as a replacement for fixed weights.
- **Deliverable:** research notes on attention-based feature weighting
- **Link:** https://github.com/nikbearbrown/mycroft/tree/main/projects/ecis/docs/research
- **Status:** Complete

#### 18. Contrastive Learning for Time-Series Change Detection
*Research · Contrastive Learning*
- Surveyed contrastive learning approaches for detecting meaningful shifts in earnings call language across quarters.
- **Deliverable:** research notes on contrastive learning for change detection
- **Link:** https://github.com/nikbearbrown/mycroft/tree/main/projects/ecis/docs/research
- **Status:** Complete

#### 19. Bayesian Neural Networks vs Gaussian Processes Comparison
*Research · Uncertainty Models*
- Compared the two methods for estimating uncertainty from small financial datasets.
- **Deliverable:** research notes on BNN vs GP uncertainty methods
- **Link:** https://github.com/nikbearbrown/mycroft/tree/main/projects/ecis/docs/research
- **Status:** Complete

#### 20. Alerting System Design Patterns Review
*Research · Notification Systems*
- Reviewed alerting design patterns for production ML monitoring, including threshold tuning, suppression, and preventing alert fatigue.
- **Deliverable:** research notes on alerting system design patterns
- **Link:** https://github.com/nikbearbrown/mycroft/tree/main/projects/ecis/docs/research
- **Status:** Complete

### Writing

#### 21. Substack Article: "Scaled Dot-Product Attention from Scratch"
*Writing · Substack Article*
- Builds scaled dot-product attention step by step: queries, keys, values, and the scaling factor.
- Explains why attention helps connect distant signals in financial text.
- **Deliverable:** published Substack article
- **Links:**
  - https://mycroftproject.substack.com/p/scaled-dot-product-attention-queries-keys-values-finance
  - https://drive.google.com/drive/folders/1bp9feLc3pFEh55kSjiijShZQhPMNtINa
- **Status:** Complete (published)

### Artifact

#### 22. Attention Weight Explorer
*Artifact · Claude Artifact*
- Interactive artifact: pick a prediction and see which signals the attention mechanism weighted highest, with a visual explanation of each weight.
- **Deliverable:** Claude Artifact: Attention Weight Explorer
- **Link:** https://github.com/nikbearbrown/mycroft/tree/main/projects/ecis/docs/artifacts
- **Status:** Complete

### Presentation and Reporting

#### 23. Weekly Presentation (Phase 23)
*Documentation · Presentation*
- Prepared and delivered the Phase 23 progress presentation, covering:
  - attention-based signal weighting
  - the uncertainty ensemble
  - the notification system
- **Deliverable:** Phase 23 weekly presentation
- **Link:** https://github.com/nikbearbrown/humanitarians-youtube/tree/main/fellows/anjana-n/2026-12-04-weekly-work-progress/presentation-slides.html
- **Status:** Complete

#### 24. Weekly Report
*Documentation · Report*
- Wrote the weekly progress report summarizing the Phase 23 deliverables, technical decisions, and next-sprint planning.
- **Deliverable:** Week 23 progress report
- **Link:** https://github.com/nikbearbrown/humanitarians-youtube/tree/main/fellows/anjana-n/2026-12-04-weekly-work-progress/report.md
- **Status:** Complete

### Video


#### 25. Video: "ECIS Episode 18: Weekly Project Update"
*Documentation · Video Production*
- Weekly Mycroft ECIS project update. Covers:
  - learned signal weighting
  - contrastive change detection
  - the five-method uncertainty ensemble
  - production alerting
- **Deliverable:** Video: ECIS Episode 18
- **Links:**
  - https://github.com/nikbearbrown/humanitarians-youtube/tree/main/fellows/anjana-n/2026-12-04-ecis-explained
  - https://drive.google.com/drive/folders/1FGufvpYNrn0oNdZsm_G1N-fQoqXOvgH7
- **Status:** Complete

#### 26. Video: "Encoder-Decoder Explainer"
*Documentation · Video Production*
- STEM educational video on encoder-decoder architecture.
- Explains how the encoder compresses the input, how the decoder produces output word by word, and how attention removes the fixed-vector bottleneck.
- **Deliverable:** Video: Encoder-Decoder Explainer
- **Link:** https://github.com/nikbearbrown/humanitarians-youtube/tree/main/fellows/anjana-n/2026-12-04-encoder-decoder-explainer
- **Status:** Complete