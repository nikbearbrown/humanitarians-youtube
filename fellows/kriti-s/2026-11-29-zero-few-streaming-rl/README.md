# Explainer — Zero-Shot, Few-Shot and Streaming RL: Three Ways an Agent Adapts Without Full Retraining

- **Week:** 23–29 Nov 2026
- **Type:** Topic explainer
- **Explainer video:** https://drive.google.com/file/d/1mhAlARONA7GgYLJL500P9k9vvX605t14/view?usp=sharing
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)
- **Beat sheet:** [beatsheet.md](beatsheet.md) · [beat_sheet.json](beat_sheet.json) · **Narration:** [script.md](script.md)

## What it covers

A 12-beat teardown (about 1 minute 40 seconds, 16:9) of three ways a reinforcement learning agent adapts to something new without full retraining:

| Mode | New data | How it works |
|---|---|---|
| **Zero-shot** | None | Handles a new task or goal immediately at test time, with no task-specific training or planning. It relies on what was learned before: representations from reward-free pre-training, such as successor features or forward-backward representations, and structure shared across tasks. The payoff is instant deployment on new objectives. |
| **Few-shot** | A handful of demonstrations or interactions | Combines pre-trained skills or meta-learned priors with a small number of samples. It bridges zero-shot and full retraining: more reliable on a specific task, while keeping data needs low. |
| **Streaming** | Continuous, step by step | Updates right after every step as experience arrives; each sample is used once, then discarded, with no large replay buffer and no multi-batch updates. It suits changing environments and low-memory hardware. |

**Link to Carry the Couch:** the project's team-size test is zero-shot in this sense. v16 was trained with 2 agents and run on teams of 3–12 with no weight updates; 

Sources: the author's notes, citing FAIR, "Does Zero-Shot Reinforcement Learning Exist?"; a Cerenaut blog post (4 Mar 2026); and arXiv 2510.20542.

Produced through human research direction and AI-assisted Remotion video generation voiced by Kokoro `am_onyx` (Liam in for Kriti).

## Evidence — Open Directly

- [Adapted beat sheet (12 beats)](beat_sheet.json).
- [Frictional log](FRICTIONAL.md).
- [Explainer video](https://drive.google.com/file/d/1mhAlARONA7GgYLJL500P9k9vvX605t14/view?usp=sharing).
- [Progress video](https://drive.google.com/file/d/1UfkwDCvIX8BlvBil4UB8kMiUpPiZ_LWX/view?usp=sharing).

## Attribution and Contribution

Work by Kriti S.: notes on zero-shot, few-shot and streaming RL structured into a 12-beat teardown (`claude-liam-zero-few-streaming-rl`), narration reviewed and approved as written, voiced via Kokoro `am_onyx` (Liam in for Kriti). Research and review by Kriti S.: the notes on the three adaptation modes and their sources. AI assistance: Claude Code built the beat sheet and Remotion scenes, fact-checked each claim against the notes, and ran the Gate T / Gate V checks.
