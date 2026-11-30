# Frictional Log

## 2026-11-29: When test data looks different

- **Work and expectation:** explain distribution shift with this week's result. I expected the explanation to be about the agent alone.
- **What I tried:** compared the training traffic with the web logs on one number, burstiness (mean minute-to-minute change over mean load), and set it next to the win counts against HPA.
- **Where it resisted:**
  - Burstiness goes from about 0.05 to 0.07 in training to 0.22 and 0.31 on the web logs, and the wins against HPA fall from 53 of 60 to 2 to 4 of 15.
  - Part of the web burstiness is counting noise at low request rates, so the test is harsher than a large real service would be.
  - The comparison only works because HPA has no training: it is the fixed reference that does not shift.
- **AI and other contributions:** Claude Code wrote the evidence script and made the video under my direction; I chose the topic and reviewed the results. Narration is an AI voice (Kokoro `af_bella`).
- **What I understand now:** a model's results hold only for data like its training data. Measure how different new data is before trusting the model on it, and test on a whole kind of data left out of training.
- **Evidence:** [README](README.md#watch-and-review), [FACTCHECK.md](FACTCHECK.md), [evidence/evidence.json](evidence/evidence.json)
