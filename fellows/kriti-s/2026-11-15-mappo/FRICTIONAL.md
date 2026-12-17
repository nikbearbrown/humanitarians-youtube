# Frictional Log — mappo

## 2026-11-15 — Build Explainer Video on MAPPO in 16:9 and 9:16 format

Drafted by Claude Code from the video build folder (`claude-liam-mappo`) and reviewed by me.

- **Work and expectation:** In the scenario, I turn my MAPPO notes from Yu et al. (NeurIPS 2022) into a 12-beat explainer (16:9 and 9:16, voiced by Kokoro `am_onyx` as Liam in for Kriti), expecting it to explain why plain PPO works for cooperative teams and which implementation choices matter, in about two minutes.
- **What I try:**
  - Explain centralized training with decentralized execution: actors on local observations, a centralized critic used only in training.
  - Contrast MAPPO with IPPO: the same shared policy, with a local critic instead of a centralized one.
  - Walk through the implementation factors: value normalization, agent-specific critic input, limited data reuse and the PPO clip, plus death masking.
- **Where it resists, and what I do next:**
  - *Number of factors:* the notes listed five factors, including larger batches. I removed the fifth (larger batches) from the narration and visuals, and the video says "four" throughout.
  - *Death masking:* it is part of the paper but does not apply where agents never leave an episode, so the beat says where it matters (StarCraft) and where it does not.
- **AI and other contributions:** Claude Code compiled the 12-beat sheet, built the Remotion scenes, fact-checked each claim against the notes and the paper in `FACTCHECK.md`, and ran the Gate T / Gate V checks on the 4K master (0 blockers, 0 major issues). Audio voiced via Kokoro `am_onyx` (Liam in for Kriti). Human fellow wrote the MAPPO notes and approved the narration with the edits above.
- **What I understand:** MAPPO is mostly PPO with a centralized critic and shared weights; what makes it work is careful implementation, especially value normalization and limited data reuse, because the other agents keep changing and old data goes stale.
- **Evidence:** [beat_sheet.json](beat_sheet.json)
