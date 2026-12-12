# Friction Log: Week 23 (Phase 23)

**Project:** Mycroft — ECIS + Decision Scorecard
**Week:** November 29 – December 5, 2026

---

## 1. Focus of the week

- **Attention and learning:**
  - learned, context-dependent signal weighting
  - contrastive learning on consecutive-quarter transcripts
  - change embeddings as a new feature
- **Uncertainty models:**
  - Bayesian neural network (BNN)
  - Gaussian process (GP)
  - a meta-ensemble combining five uncertainty methods
  - updated abstention thresholds
- **Notification system:**
  - rule engine for six event types
  - per-alert thresholds and severity
  - multi-channel delivery
- **Dashboard:**
  - attention heatmaps
  - uncertainty comparison panel
  - notification configuration, feed, and history

## 2. What was tried, and what was expected

- **BNN:** expected to train at a pace close to a standard neural network.
- **GP:** expected the full model to handle the pipeline's dataset without issue.
- **Notification cooldowns:** expected a company-level cooldown to be enough to prevent repeated alerts.

## 3. Points of resistance, and next steps taken

### Alert cooldowns silenced unrelated alerts (load-bearing)
- **What happened:** the cooldown was keyed to the company alone. A contradiction alert for one company would silence an unrelated out-of-distribution alert for the same company until the cooldown ended.
- **Next step:** cooldowns are now tracked by company and alert type together.
- **Lesson:** a notification system decides what a person sees. A small design choice about grouping alerts can quietly hide information someone needs.

### BNN training ran four times slower than a standard network
- **What happened:** each training step drew several samples of the network's weights. At 10 samples per step, training was too slow at full scale.
- **Next step:** samples were reduced from 10 to 3 per step.
- **Lesson:** fewer samples make training practical but may make the uncertainty estimates less reliable. That trade-off still needs checking.

### GP ran out of memory beyond about 500 data points
- **What happened:** the full Gaussian process needs a calculation that grows very quickly with the data. It hit memory limits past about 500 points.
- **Next step:** switched to a sparse GP that summarizes the data with a smaller set of representative "inducing" points. About 30 minutes went into this.
- **Lesson:** the sparse version is an approximation. Its uncertainty may be less accurate far from the inducing points, so it's worth comparing against the full GP.

## 4. AI and other contributions: accepted, changed, rejected

### Claude + Humanitarians AI video generation tool
- **Original work:** the concept, ideas, narration, and direction for both videos.
- **Claude's part:** assembled the videos using the video generation tool created by Humanitarians AI.

### Claude (artifact)
- **Attention Weight Explorer:** shows which signals the attention mechanism weighted highest for a chosen prediction, and why.

### Gru (SDD session)
- Documented this week's architecture changes.

### Eddy
- Reviewed "Scaled Dot-Product Attention from Scratch" before publication.

## 5. Understood now, and still unresolved

### Understood
- **Alert design needs fine-grained keys.** Grouping too broadly can silence alerts that matter.
- **Bayesian methods trade accuracy for speed.** Both the BNN and the GP needed approximations to run at this scale.
- **Context-dependent weighting changes the explanations.** The signals that drive a prediction now vary by company and situation instead of repeating the same top features.

### Unresolved
- None