# Friction Log: Week 26 (Phase 26)

**Project:** Mycroft — ECIS + Decision Scorecard
**Week:** December 20 – December 26, 2026

---

## 1. Focus
- **Benchmarking:** ECIS compared with analyst consensus, the project's first outside benchmark.
- **Model governance:** A/B testing, model freshness scoring, and retraining triggers.
- **Feature store:** versioned features with lineage, rollback, and alerts.

## 2. What was tried, and what was expected
- **A/B assignment:** random assignment within sectors was expected to give balanced groups.
- **Feature store:** versioning was expected to work alongside automated feature pruning.

## 3. Points of resistance, and next steps taken
- **Pruned features broke older predictions (load-bearing):** past predictions referred to features that pruning had removed.
  - **Fix:** removed features are now kept read-only for reproducibility.
  - **Still needed:** this archive will keep growing, so it needs a retention policy.
- **Missing consensus quarters:** four companies had gaps, and filling them in would have meant inventing data.
  - **Fix:** they were kept in the accuracy comparison but left out of the timing comparison
- **Unbalanced A/B groups:** with 25 companies across about 11 sectors, random assignment left some sectors with one company in a group.
  - **Fix:** each group now has at least two companies per sector. This leaves little randomization, so results are a structured comparison rather than a true experiment.

## 4. AI and other contributions
- **Videos:** the concept, ideas, narration, and direction are original work. Claude assembled them using the video generation tool created by Humanitarians AI.
- **Claude artifact:** A/B Test Simulator.
- **Gru:** documented the week's design.
- **Eddy:** reviewed the Substack article.

## 5. Understood now, and still unresolved
- **Understood:**
  - ECIS's value may depend on speed as much as accuracy.
- **Unresolved:**
  - none