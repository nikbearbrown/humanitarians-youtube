# Frictional Log

## 2026-12-13: Project week 6

- **Work and expectation:** find a version of the agent that beats HPA on all three datasets, and judge every version with a fairer test.
- **What I tried:** a stricter scoring (each app against HPA at 76 targets, at the agent's own cost); three learning methods (PPO, DQN, RecurrentPPO); a settings search with Optuna; four groups of training data; four extra inputs (feedback, a forecast from yesterday, rise, match); 13 versions and 189 runs on Modal.
- **Where it resisted:**
  - The stricter scoring made the earlier gain on Huawei 2023 smaller: 2 to 9% fewer late requests at the same cost, not 10 to 13%.
  - Every version stopped at about the same level. None beats HPA on Azure or Huawei 2025.
  - DQN and the tuned settings did worse than plain PPO.
- **AI and other contributions:** Claude Code wrote the code, ran the training and the scoring, and made the video under my direction; I chose what to try and reviewed the results. Narration is an AI voice (Kokoro `af_bella`).
- **What I understand now:** the agent can only use what the traffic tells it. Where traffic repeats each day it wins; where it does not, it has nothing that HPA lacks. Next I fine-tune a copy of the agent for each app.
- **Evidence:** [README](README.md#watch-and-review), [FACTCHECK.md](FACTCHECK.md), [rl-autoscaler aea2690](https://github.com/lakshdhamija/rl-autoscaler/commit/aea2690)
