# Weekly Report: Week 24 (Phase 24)

**Project:** Mycroft — ECIS (Earnings Call Intelligence System) + Decision Scorecard
**Week:** December 6 – December 12, 2026
**Total hours:** 30.75

---

## Summary

Week 24 deepened the modeling and added the system's first decision-making layer.

- **Multi-task learning:** one model now predicts guidance direction, revision size, and revision timing together.
  - It outperformed separate models on size and timing.
- **Reinforcement learning:** an agent adjusts how much each reader is trusted, based on context and outcomes.
- **LLM benchmarking:** Phi-3, Gemma-2, and Mixtral-8x7B were added, so six models are now compared on identical data.
- **Portfolio simulation:** turns prediction confidence into simulated positions.
  - paper trading on historical data
  - risk metrics
  - comparison against baseline strategies
- **Dashboard additions:**
  - a multi-task prediction panel
  - an LLM comparison arena
  - a portfolio performance view
  - position sizing visualization
  
---

## PRs Merged

### Mycroft (ECIS)
- **[#105](https://github.com/nikbearbrown/mycroft/pull/105) — ECIS phase 24 updates for the week of 2026-12-11**
  - Repo: `nikbearbrown/mycroft`
  - Branch: `anjana-s/2026-12-11-update-ecis`

### Humanitarians YouTube (Fellows)
- **[#567](https://github.com/nikbearbrown/humanitarians-youtube/pull/567) — Add 2026-12-11 video deliverables under fellows/anjana-n**
  - Repo: `nikbearbrown/humanitarians-youtube`
  - Branch: `anjana-n/video-deliverables-update-2026-12-11`

## Links to the Work

- **Multi-task learning:**
  - https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/portfolio/encoder.py
  - https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/portfolio/compare.py
- **Reinforcement learning:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/portfolio/ppo.py
- **LLM benchmarking:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/portfolio/llm_bench.py
- **Portfolio simulation:**
  - https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/portfolio/sizing.py
  - https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/portfolio/paper.py
  - https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/portfolio/risk.py
- **Dashboard views:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/dashboard/views.py
- **Tests:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/tests/test_phase24.py
- **Weekly presentation:** https://github.com/nikbearbrown/humanitarians-youtube/tree/main/fellows/anjana-n/2026-12-11-weekly-work-progress/slides.html
- **Substack article:** https://mycroftproject.substack.com/p/reinforcement-learning-loop-agent-reward-finance
- **Videos:**
  - https://github.com/nikbearbrown/humanitarians-youtube/tree/main/fellows/anjana-n/2026-12-11-ecis-explained
  - https://github.com/nikbearbrown/humanitarians-youtube/tree/main/fellows/anjana-n/2026-12-11-rl-explainer

---

## Work Completed

### Multi-Task Learning

#### 1. Multi-Task Learning Model
*Development · Multi-Task Learning*
- Predicts guidance direction, revision size, and revision timing together, from one shared representation.
- Information useful for one task can help the others.
- **Deliverable:** multi-task prediction model with joint direction/magnitude/timing
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/portfolio/encoder.py
- **Status:** Complete

#### 2. Task-Specific Heads with Shared Encoder
*Development · Multi-Task Learning*
- A shared transformer encoder feeds three separate prediction heads, one per task.
- Trained with a weighted loss so the task with the most data doesn't dominate. Task weights are learned from each task's own noise level.
- **Deliverable:** shared encoder architecture with task-specific prediction heads
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/portfolio/encoder.py
- **Status:** Complete

#### 3. Multi-Task vs Single-Task Performance Comparison
*Development · Multi-Task Learning*
- Compared the multi-task model against separate single-task models, with bootstrap confidence intervals and paired permutation tests.
- The multi-task model performed better on revision size and timing.
- **Deliverable:** multi-task vs single-task comparison report with statistical tests
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/portfolio/compare.py
- **Status:** Complete

### Reinforcement Learning

#### 4. RL for Dynamic Triangulator Weight Adjustment
*Development · Reinforcement Learning*
- A reinforcement learning agent (PPO) adjusts how much each reader is trusted, based on context and past outcomes.
- Example: it learns to rely less on FinBERT for hedged language and more on the LLM reader.
- Intermediate rewards based on calibration were added, because the main score only updates once a quarter.
- **Deliverable:** PPO-based RL agent for dynamic triangulator weight optimization
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/portfolio/ppo.py
- **Status:** Complete

### LLM Benchmarking

#### 5. Phi-3, Gemma-2, Mixtral-8x7B Setup via Ollama
*Development · LLM Benchmarking*
- Set up three more models for extraction, using the same prompts, few-shot examples, and self-consistency decoding as the existing models, for a fair comparison.
- **Deliverable:** three new LLM models configured for extraction pipeline
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/portfolio/llm_bench.py
- **Status:** Complete

#### 6. Full Extraction Pipeline Across New Models
*Development · LLM Benchmarking*
- Ran the full extraction pipeline on identical transcripts with all six models: Llama, Mistral, Qwen, Phi, Gemma, and Mixtral.
- **Deliverable:** six-model extraction run on identical transcript data
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/portfolio/llm_bench.py
- **Status:** Complete

#### 7. Scorecard Comparison Against Existing Stack
*Development · LLM Benchmarking*
- Compared all six models on Brier score, skill score, ECE, Murphy decomposition, self-consistency, and reasoning quality, with significance testing.
- **Deliverable:** six-model Scorecard comparison with per-model strengths documented
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/portfolio/llm_bench.py
- **Status:** Complete

#### 8. Extraction Quality, Speed & Resource Evaluation
*Development · LLM Benchmarking*
- Measured extraction quality, speed, and memory use for each model.
- Documented where each model is strongest, including hedged language, the maintained/none boundary, and reliable JSON output.
- Mixtral needed 4-bit quantization to fit in memory, which lowered its accuracy on hedged language.
- **Deliverable:** per-model performance, speed, and resource usage report
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/portfolio/llm_bench.py
- **Status:** Complete

### Portfolio Simulation

#### 9. Confidence-Weighted Position Sizing Engine
*Development · Portfolio Simulation*
- Turns prediction confidence into simulated position sizes.
- Sizes are adjusted for uncertainty from the meta-ensemble and capped per company and sector.
- **Deliverable:** confidence-weighted position sizing engine
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/portfolio/sizing.py
- **Status:** Complete

#### 10. Paper-Trading Simulation on Historical Data
*Development · Portfolio Simulation*
- Simulates trading on historical predictions and outcomes, using walk-forward validation so no future data is used.
- **Deliverable:** paper-trading simulation with walk-forward equity curve
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/portfolio/paper.py
- **Status:** Complete

#### 11. Risk Metrics Computation
*Development · Portfolio Simulation*
- Calculates risk measures for the simulated results:
  - Sharpe ratio
  - maximum drawdown
  - Sortino ratio
  - Calmar ratio
  - sector concentration
  - win/loss ratio
- **Deliverable:** portfolio risk metrics (Sharpe, drawdown, Sortino, sector exposure)
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/portfolio/risk.py
- **Status:** Complete

#### 12. Backtest Comparison — Model-Guided vs Baseline
*Development · Portfolio Simulation*
- Compared the confidence-weighted strategy with an equal-weight baseline and with buying and holding a sector ETF.
- Tests whether prediction confidence adds value to position sizing.
- **Deliverable:** strategy comparison report (model-guided vs baselines)
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/portfolio/risk.py
- **Status:** Complete

### Dashboard

#### 13. Multi-Task Prediction Panel
*Development · Dashboard*
- Shows the direction, size, and timing predictions together for each company, with confidence indicators.
- **Deliverable:** multi-task prediction dashboard panel
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/dashboard/views.py
- **Status:** Complete

#### 14. LLM Comparison Arena
*Development · Dashboard*
- Compares the six models; sortable by any Scorecard metric and filterable by sector and quarter.
- **Deliverable:** LLM comparison arena dashboard view
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/dashboard/views.py
- **Status:** Complete

#### 15. Portfolio Performance View
*Development · Dashboard*
- Shows the simulated portfolio's value over time, with drawdowns and a risk metrics summary.
- **Deliverable:** portfolio equity curve and risk metrics dashboard view
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/dashboard/views.py
- **Status:** Complete

#### 16. Position Sizing Visualization
*Development · Dashboard*
- Shows how each prediction's confidence maps to a position size, including the uncertainty adjustment.
- **Deliverable:** position sizing visualization dashboard view
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/src/ecis/dashboard/views.py
- **Status:** Complete

### Debugging

#### 17. Debugging & Testing
*Development · Debugging*
- Resolved issues across multi-task learning, RL weight adjustment, LLM benchmarking, and portfolio simulation. The main ones:
  - the direction task dominating multi-task training
  - sparse rewards slowing RL learning
  - Mixtral's memory limits
- Ran integration testing across all the new components.
- **Deliverable:** resolved issues and verified fixes
- **Link:** https://github.com/nikbearbrown/mycroft/blob/main/projects/ecis/tests/test_phase24.py
- **Status:** Complete

### Research

#### 18. Multi-Task Learning Architectures for Financial Prediction
*Research · Multi-Task Learning*
- Reviewed shared-encoder and task-specific head designs for predicting direction, size, and timing together.
- **Deliverable:** research notes on multi-task learning architectures
- **Link:** https://github.com/nikbearbrown/mycroft/tree/main/projects/ecis/docs/research
- **Status:** Complete

#### 19. Reinforcement Learning for Dynamic Weight Optimization
*Research · Reinforcement Learning*
- Surveyed reinforcement learning methods, including PPO and policy gradients, for adjusting weights by context.
- **Deliverable:** research notes on RL approaches for weight optimization
- **Link:** https://github.com/nikbearbrown/mycroft/tree/main/projects/ecis/docs/research
- **Status:** Complete

#### 20. Open-Source LLM Comparison for Financial Text
*Research · LLM Benchmarking*
- Compared Phi-3, Gemma-2, and Mixtral-8x7B on financial text benchmarks, including extraction quality, instruction following, and JSON reliability.
- **Deliverable:** research notes on LLM comparison for financial text
- **Link:** https://github.com/nikbearbrown/mycroft/tree/main/projects/ecis/docs/research
- **Status:** Complete

#### 21. Portfolio Simulation Frameworks & Position Sizing
*Research · Portfolio Simulation*
- Reviewed simulation frameworks and position sizing approaches, including confidence-weighted allocation, walk-forward validation, and risk metrics.
- **Deliverable:** research notes on portfolio simulation and position sizing
- **Link:** https://github.com/nikbearbrown/mycroft/tree/main/projects/ecis/docs/research
- **Status:** Complete

### Writing

#### 22. Substack Article: "The Reinforcement Learning Loop: Agent, Environment, State, Action, Reward"
*Writing · Substack Article*
- Explains how the reinforcement learning loop works and how it differs from supervised learning.
- Argues that financial decision-making is a natural fit for reinforcement learning.
- **Deliverable:** reviewed Substack article 
- **Link:** https://mycroftproject.substack.com/p/reinforcement-learning-loop-agent-reward-finance
- **Status:** Complete 

### Artifact

#### 23. RL Weight Policy Viewer
*Artifact · Claude Artifact*
- Interactive artifact: move context sliders for regime, uncertainty, and contradiction level, and see how the RL agent adjusts the triangulator weights.
- **Deliverable:** Claude Artifact: RL Weight Policy Viewer
- **Link:** https://github.com/nikbearbrown/mycroft/tree/main/projects/ecis/docs/artifacts
- **Status:** Complete

### Presentation and Reporting

#### 24. Weekly Presentation (Phase 24)
*Documentation · Presentation*
- Prepared and delivered the Phase 24 progress presentation, covering:
  - multi-task learning
  - RL weight optimization
  - the six-model benchmarking arena
  - portfolio simulation results
- **Deliverable:** Phase 24 weekly presentation
- **Link:** https://github.com/nikbearbrown/humanitarians-youtube/tree/main/fellows/anjana-n/2026-12-11-weekly-work-progress/slides.html
- **Status:** Complete

#### 25. Weekly Report
*Documentation · Report*
- Wrote the weekly progress report summarizing the Phase 24 deliverables, technical decisions, and next-sprint planning.
- **Deliverable:** Week 24 progress report
- **Link:** https://github.com/nikbearbrown/humanitarians-youtube/tree/main/fellows/anjana-n/2026-12-11-weekly-work-progress/report.md
- **Status:** Complete

### Video

#### 26. Video: "ECIS Episode 19: Weekly Project Update"
*Documentation · Video Production*
- Weekly Mycroft ECIS project update. Covers:
  - multi-task prediction
  - RL-adjusted triangulator weights
  - the six-model benchmarking arena
  - portfolio simulation
- **Deliverable:** Video: ECIS Episode 19
- **Links:**
  - https://github.com/nikbearbrown/humanitarians-youtube/tree/main/fellows/anjana-n/2026-12-11-ecis-explained
  - https://drive.google.com/drive/folders/1bOw2mCiP1-Pxv8GOI53NxiUcrvrl00KN
- **Status:** Complete

#### 27. Video: "RL Explainer: The Agent-Environment Loop"
*Documentation · Video Production*
- STEM educational video on reinforcement learning.
- Covers the agent-environment loop, common pitfalls in designing rewards, and the trade-offs.
- **Deliverable:** Video: RL Explainer
- **Links:**
  - https://github.com/nikbearbrown/humanitarians-youtube/tree/main/fellows/anjana-n/2026-12-11-rl-explainer
  - https://drive.google.com/drive/folders/1uiQcepNP1-86abYu94tMrBrpDZCBpeFA
- **Status:** Complete