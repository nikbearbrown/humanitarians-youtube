# Frictional Log

## 2026-11-29: Project week 4

- **Work and expectation:** test the trained agents on traffic of a kind they never saw, web-server logs instead of serverless functions. I expected them to keep part of their lead over HPA.
- **What I tried:** counted the NASA and ClarkNet 1995 web logs per minute and ran the 30 agents and HPA on them at equal cost, with no retraining. NASA's log has two gaps, so the week after them has real misleading history.
- **Where it resisted:**
  - Two of the four downloaded traces could not be used: the Saskatchewan log has too few requests per minute, and BurstGPT's LLM requests have an almost empty first week and three weeks with none.
  - The agents mostly lose to HPA on the web logs: NASA 2 of 15 runs better, ClarkNet 4 of 15.
  - The web logs are 3 to 6 times burstier than the training traffic, and part of that is counting noise, because their request rates are low and the simulator scales them up.
- **AI and other contributions:** Claude Code wrote the scripts, ran the tests and made the video under my direction; I chose the plan and reviewed the results. Narration is an AI voice (Kokoro `af_bella`).
- **What I understand now:** an agent can only be trusted on traffic like what it trained on. Beating HPA on new kinds of traffic is the real goal, so training data has to cover those shapes, and the simulated servers should come from real data first.
- **Evidence:** [README](README.md#watch-and-review), [FACTCHECK.md](FACTCHECK.md), [rl-autoscaler 9ce5367](https://github.com/lakshdhamija/rl-autoscaler/commit/9ce5367)
