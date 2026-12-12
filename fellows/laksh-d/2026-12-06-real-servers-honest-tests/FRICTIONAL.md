# Frictional Log

## 2026-12-06: Project week 5

- **Work and expectation:** make the simulated servers behave like measured ones and make the tests unable to leak, then see where the agent really stands against HPA.
- **What I tried:** boot delays of 0 to 6 minutes and measured request costs from Huawei's data; apps picked on training days only; a validation group for every choice; locked test sets; 95% ranges; Huawei Cloud 2025 as newer data; retraining on Modal.
- **Where it resisted:**
  - Azure records no run times, so each Azure app borrows a Huawei function's cost: training apps from training functions, test apps from held-out functions, so no test cost is trained on.
  - The old app selection read the unseen test days; fixing it changed which apps are in the data.
  - On the rebuilt validation sets the agent clearly beats HPA only on Huawei 2023; on Azure and Huawei 2025 it is even or slightly behind.
- **AI and other contributions:** Claude Code wrote the code, ran the training and tests and made the video under my direction; I chose the plan and reviewed the results. Narration is an AI voice (Kokoro `af_bella`).
- **What I understand now:** a win only counts on tests that no data choice has seen. The honest result is a clear win on one dataset of three, and it shows where to look next.
- **Evidence:** [README](README.md#watch-and-review), [FACTCHECK.md](FACTCHECK.md), [rl-autoscaler c1b4565](https://github.com/lakshdhamija/rl-autoscaler/commit/c1b4565)
