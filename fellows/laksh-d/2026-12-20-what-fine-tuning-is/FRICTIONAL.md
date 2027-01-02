# Frictional Log

## 2026-12-20: What fine-tuning is

- **Work and expectation:** explain fine-tuning and the three rules that keep its test fair, with the fine-tuning done in the project this week.
- **What I tried:** a copy of each agent trained on one app's days 2 to 7 and scored on days 8 onward; HPA at 76 targets on the same app and days, compared at the same cost; a check that trains the original agents for the same extra steps on the training apps.
- **Where it resisted:**
  - Without the check, a gain could come from training longer instead of from the app's own data.
  - On Azure and Huawei 2025 the copies got closer to HPA but stayed behind.
- **AI and other contributions:** Claude Code wrote the evidence script and made the video under my direction; I reviewed the topic, the results and the video. Narration is an AI voice (Kokoro `af_bella`).
- **What I understand now:** fine-tuning helps only when the specific data holds a pattern the general model missed. A fair test needs new data, the same chance for the baseline, and a check.
- **Evidence:** [README](README.md#watch-and-review), [FACTCHECK.md](FACTCHECK.md), [evidence/evidence.json](evidence/evidence.json)
