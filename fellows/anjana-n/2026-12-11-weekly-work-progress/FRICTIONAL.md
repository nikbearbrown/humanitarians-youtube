# Friction Log: Week 24 (Phase 24)

**Project:** Mycroft — ECIS + Decision Scorecard
**Week:** December 6 – December 12, 2026

---

## 1. Focus of the week

- **Multi-task learning:** one model predicting guidance direction, revision size, and revision timing together, compared against separate models.
- **Reinforcement learning:** a PPO agent that adjusts how much each reader is trusted.
- **LLM benchmarking:** Phi-3, Gemma-2, and Mixtral-8x7B added, for six models on identical data.
- **Portfolio simulation:**
  - confidence-weighted position sizing
  - paper trading
  - risk metrics
  - comparison against baseline strategies
- **Dashboard:**
  - multi-task prediction panel
  - LLM comparison arena
  - portfolio performance view
  - position sizing visualization


## 2. What was tried, and what was expected

- **Multi-task training:** expected all three tasks to learn evenly from a simple combined loss.
- **RL agent:** expected the quarterly Brier skill score to be enough of a reward to learn from.
- **Mixtral:** expected to run at full precision alongside the other models.

## 3. Points of resistance, and next steps taken

### The direction task dominated multi-task training (load-bearing)
- **What happened:** direction had about five times more labeled data than timing. Training was driven almost entirely by direction, and the size and timing heads barely learned.
- **Next step:** switched to an uncertainty-weighted loss, which learns how much weight to give each task based on how noisy it is. About 45 minutes of training runs went in before the cause was clear.
- **Lesson:** the learned weights reflect how clean each task's data is, not how much each task matters. Timing is the most useful prediction for the project, but the model may still favor direction because its signal is cleanest.

### The RL agent got too little feedback to learn
- **What happened:** the Brier skill score only updates once a quarter. The agent got meaningful feedback roughly every 90 simulated days, so it couldn't tell whether a weight change had helped.
- **Next step:** added intermediate rewards based on how much calibration improves in each batch, so the agent gets feedback at every training step.
- **Lesson:** calibration improvement is a stand-in for the real goal, not the goal itself. A model can become better calibrated without getting more answers right, so the stand-in needs checking against the quarterly score.

### Mixtral lost accuracy on hedged language when compressed
- **What happened:** Mixtral at full precision needed more than 32 GB of memory, which wasn't available. Compressing it to 4 bits made it run, but extraction quality dropped specifically on hedged language.
- **Next step:** recorded as a known limitation, not fixed.
- **Lesson:** hedging is one of the project's core signals, so Mixtral's overall benchmark scores overstate how well it suits this pipeline. Other compressed models may have the same weakness.


## 4. AI and other contributions: accepted, changed, rejected

### Claude + Humanitarians AI video generation tool
- **Original work:** the concept, ideas, narration, and direction for both videos.
- **Claude's part:** assembled the videos using the video generation tool created by Humanitarians AI.

### Claude (artifact)
- **RL Weight Policy Viewer:** shows how the RL agent adjusts the reader weights as the context sliders change.

### Gru (SDD session)
- Documented this week's architecture changes.

### Eddy
- Reviewed "The Reinforcement Learning Loop: Agent, Environment, State, Action, Reward". 

## 5. Understood now, and still unresolved

### Understood
- **Uneven data needs balanced training.** Without it, the task with the most data takes over.
- **Sparse rewards stall reinforcement learning.** Intermediate rewards help, but they have to track the real goal.
- **Compression has uneven costs.** 4-bit quantization hurt Mixtral most on the subtle language the project depends on.
- **Predictions are now tied to decisions.** Portfolio simulation tests whether confidence is useful for sizing positions, not just whether predictions are accurate.

### Unresolved
- None