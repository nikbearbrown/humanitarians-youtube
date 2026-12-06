# Frictional Log — zero-few-streaming-rl

## 2026-11-27 — Build Explainer Video on Zero-Shot, Few-Shot and Streaming RL in 16:9 format

Drafted by Claude Code from the video build folder (`claude-liam-zero-few-streaming-rl`) and reviewed by me.

- **Work and expectation:** In the scenario, I turn my notes on zero-shot, few-shot and streaming RL into a 12-beat explainer (voiced by Kokoro `am_onyx` as Liam in for Kriti), expecting it to separate the three modes by how much new data each needs, in under two minutes.
- **What I try:**
  - Contrast the three modes: no new examples, a handful, and continuous step-by-step learning.
  - Explain what zero-shot relies on: reward-free pre-training, successor features, forward-backward representations and shared structure.
  - Place few-shot as the bridge between zero-shot and full retraining, and streaming as one-sample-at-a-time learning for changing environments and low-memory hardware.
- **Where it resists, and what I do next:**
  - *A truncated trade-off:* my notes' line on the cost of zero-shot was cut off, so the video uses only "instant deployment on new objectives" and makes no claim about its cost.
  - *A label off the frame:* the final visual check failed because B06's "Full retraining" label crossed the right safe edge; it was shortened to "Retraining / lots of data".
- **AI and other contributions:** Claude Code compiled the 12-beat sheet, built the Remotion scenes, fact-checked each claim against the notes in `FACTCHECK.md`, and ran the Gate T / Gate V checks on the 4K master (0 blockers, 0 major issues). Audio voiced via Kokoro `am_onyx` (Liam in for Kriti). Human fellow wrote the notes, chose the sources, and approved the narration as written.
- **What I understand:** the three modes differ in how much new experience they need: zero-shot needs none because the work was done in pre-training, few-shot needs a little, and streaming never stops learning. Carry the Couch's team-size test is zero-shot transfer, so its success depends on what the 2-agent training already covered.
- **Evidence:** [beat_sheet.json](beat_sheet.json)
