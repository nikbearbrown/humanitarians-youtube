# Frictional Log

## 2026-12-06: Look at the test set only once

- **Work and expectation:** explain data leakage with the leak fixed in the project this week.
- **What I tried:** traced every step that reads data. The app selection read the unseen test days, so both selection scripts now judge each app on the training days only; every design choice moved to validation groups, and the test sets are locked behind one logged final run.
- **Where it resisted:**
  - A steadiness check had dropped one Huawei function only for a spike on the test days, so the test days had shaped the data.
  - With few validation apps the Azure range crosses zero, so there is no conclusion there yet.
- **AI and other contributions:** Claude Code wrote the evidence script and made the video under my direction; I reviewed the results and the video. Narration is an AI voice (Kokoro `af_bella`).
- **What I understand now:** any step that reads the test rows is a leak, picking the data included. Make every choice on validation data, report a range across apps, and score the test set once.
- **Evidence:** [README](README.md#watch-and-review), [FACTCHECK.md](FACTCHECK.md), [evidence/evidence.json](evidence/evidence.json)
