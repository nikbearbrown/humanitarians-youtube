# Frictional Log

## 2026-12-20: Project week 7

- **Work and expectation:** test whether a copy of the agent, fine-tuned on one app's own earlier days, beats HPA on that app at the same cost.
- **What I tried:** 405 fine-tuned copies (15 agents × 27 validation apps) of the "forecast, 1 day" agent, each trained 300,000 more steps on its app's days 2 to 7 and scored on days 8 onward against HPA at 76 targets; a check that trains the same agents 300,000 more steps on the training apps; presented the results to the RL group on 17 Dec.
- **Where it resisted:**
  - Plain PPO reads seven days back and Azure has only days 1 to 10, so plain PPO had no days to fine-tune on. I switched to the agent that reads only yesterday.
  - The free Modal plan stops at 250 containers, so the 405 fine-tunes ran in a queue instead of all at once.
  - Azure and Huawei 2025 come closer to HPA but stay behind it.
- **AI and other contributions:** Claude Code wrote the code, ran the fine-tuning and the scoring, and made the video under my direction; I chose what to try and reviewed the results. Narration is an AI voice (Kokoro `af_bella`).
- **What I understand now:** each app's own past helps. On Huawei 2023, where traffic repeats each day, the copies beat HPA by 11 to 16%. On Azure and Huawei 2025 fine-tuning closes part of the gap. Training longer on the training apps does not give the same gain. Next I write up the project.
- **Evidence:** [README](README.md#watch-and-review), [FACTCHECK.md](FACTCHECK.md), [rl-autoscaler 1cc0a23](https://github.com/lakshdhamija/rl-autoscaler/commit/1cc0a23)
