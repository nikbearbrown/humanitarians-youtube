# Frictional Log

## 2026-12-13: Compare at the same cost

- **Work and expectation:** explain how to compare two autoscalers fairly, with the scoring change made in the project this week.
- **What I tried:** ran HPA at 76 targets on each app to draw its curve of cost against late requests, read HPA's late requests at the agent's cost, scored each app alone and took the median over apps and the middle half of 15 runs.
- **Where it resisted:**
  - With only 6 HPA targets and straight lines between them, HPA looked worse than it is, because its real curve bends below the lines.
  - Adding all apps together let a few large apps decide the result.
- **AI and other contributions:** Claude Code wrote the evidence script and made the video under my direction; I reviewed the topic, the results and the video. Narration is an AI voice (Kokoro `af_bella`).
- **What I understand now:** fewer late requests mean nothing on their own, because more servers always buy them. A fair test compares at the same cost, with a dense baseline curve, one app at a time.
- **Evidence:** [README](README.md#watch-and-review), [FACTCHECK.md](FACTCHECK.md), [evidence/evidence.json](evidence/evidence.json)
