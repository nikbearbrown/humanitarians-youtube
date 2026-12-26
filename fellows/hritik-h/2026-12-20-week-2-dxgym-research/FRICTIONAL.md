# Frictional log — week 2 DxGym research

## 2026-12-21

**Tried and expected.** I expected the gap to be simple: existing diagnosis benchmarks test prompted models, so training one with RL would be new.

**Where it resisted.** A check of recent papers showed LA-CDM, DiagGym and GPAgentBench-2K already train or target RL-trained diagnostic agents. I narrowed DxGym to chest pain, real dollar costs and a can't-miss penalty, and found a paper reporting that RL can make clinical agents cheaper but less safe, which is the failure DxGym is designed to measure.

**What Claude contributed.** I used Claude to brainstorm environment ideas and to check whether each one really needed RL training. Claude suggested SOC triage first; I chose healthcare and sequential diagnosis. Claude's first gap statement was too broad; the correction came from checking the papers, and I kept the narrower version.

**Now understood / still open.** The RL part is the training loop, not the environment alone, so a small training run should happen early. Dhruv approved the topic after we discussed it. Still open: case construction.
