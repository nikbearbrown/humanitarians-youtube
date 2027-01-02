# Frictional Log

## 2026-12-17: RL group meeting

- **Work and expectation:** present the results of fine-tuning a copy of the agent for each app, and what they mean.
- **What I presented:** how each copy is trained on its app's earlier days and scored on later days, the results on the three datasets against HPA at the same cost, and the check that trains the agents longer without the app's own data. Fine-tuning helps on all three datasets; it beats HPA on Huawei 2023 by 11 to 16% and brings Azure and Huawei 2025 closer to HPA.
- **AI and other contributions:** Claude Code drafted the slides, the graphs and the speaker notes from the results; I chose what to present and what to cut.
- **What I understand now:** the gain comes from each app's own data, not from training longer. Where an app's traffic repeats, a copy tuned on its past days beats HPA clearly.
- **Evidence:** [slides.html](slides.html), [rl-autoscaler 1cc0a23](https://github.com/lakshdhamija/rl-autoscaler/commit/1cc0a23)
