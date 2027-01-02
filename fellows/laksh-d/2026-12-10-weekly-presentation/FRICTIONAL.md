# Frictional Log

## 2026-12-10: RL group meeting

- **Work and expectation:** present every version of the agent that we tried, scored with a fairer test, and what the results say.
- **What I presented:** the data split, how each app is scored against HPA at the same cost, the three learning methods, the 13 versions of the agent (189 runs) and their results. The agent beats HPA only on Huawei 2023, where traffic repeats each day; on Azure and Huawei 2025 no version beats HPA.
- **AI and other contributions:** Claude Code drafted the slides, the graphs and the speaker notes from the results; I chose what to present and cut the slides down to what the group needs.
- **What I understand now:** when many different changes give the same result, the limit is in what the traffic tells the agent, not in the learning method.
- **Evidence:** [slides.html](slides.html), [rl-autoscaler aea2690](https://github.com/lakshdhamija/rl-autoscaler/commit/aea2690)
