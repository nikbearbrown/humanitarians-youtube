# Explainer — MAPPO: Why Plain PPO Works for Cooperative Multi-Agent Teams

- **Week:** 9–15 Nov 2026
- **Type:** Topic explainer
- **Explainer video:** https://drive.google.com/file/d/1aTe-W2_xOBPg4wFBpQ71xZgVzlob25fQ/view?usp=sharing
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)
- **Beat sheet:** [beatsheet.md](beatsheet.md) · [beat_sheet.json](beat_sheet.json) · **Narration:** [script.md](script.md)

## What it covers

A 12-beat teardown (about 2 minutes, 16:9 and 9:16) of **MAPPO**, from Yu et al., *The Surprising Effectiveness of PPO in Cooperative, Multi-Agent Games* (NeurIPS 2022). The paper's claim is that plain PPO, with a few careful implementation choices, works remarkably well for cooperative teams.

The explainer walks through:
1. **Centralized training, decentralized execution (CTDE):** each agent's actor acts on its own local observation; a centralized critic sees global information, but only during training.
2. **Parameter sharing and IPPO:** agents that are alike share one policy network and one critic. Replacing the centralized critic with a local one gives IPPO, which was also strong in the paper.
3. **Four implementation factors:**
   - **Value normalization:** normalize value targets with running statistics (PopArt-style). It consistently helped and rarely hurt.
   - **Critic input:** an agent-specific global state (the global state plus that agent's own features) works better than concatenating every agent's observation, which is too high-dimensional.
   - **Limited data reuse:** few epochs (about 15 on easy tasks, 5–10 on hard ones) and few minibatches (often one), because other agents keep changing and old data goes stale.
   - **PPO clip at 0.2 or below:** $\epsilon = 0.2$ keeps the probability ratio in $[0.8, 1.2]$, so updates stay conservative while every agent changes at once.
4. **Death masking:** when an agent drops out mid-episode, the critic gets zeros plus that agent's ID. It matters in StarCraft (SMAC), not where agents never leave.

**Link to Carry the Couch:** the project's policy is a MAPPO shared actor-critic with a Deep Sets teammate encoder. Week 7's setup review checked the run against several of these factors (epochs, value normalization, death masking), and the week 9 v13 design added value-target normalisation from the paper.

Produced through human research direction and AI-assisted Remotion video generation voiced by Kokoro `am_onyx` (Liam in for Kriti).

## Evidence — Open Directly

- [Adapted beat sheet (12 beats)](beat_sheet.json).
- [Frictional log](FRICTIONAL.md).
- [Explainer video](https://drive.google.com/file/d/1aTe-W2_xOBPg4wFBpQ71xZgVzlob25fQ/view?usp=sharing).
- [Progress video](https://drive.google.com/file/d/1-5aRGzOjscuj7Q4YpFtoHTtEjrXViceF/view?usp=drive_link).

## Attribution and Contribution

Work by Kriti S.: MAPPO notes from Yu et al. (NeurIPS 2022) structured into a 12-beat teardown (`claude-liam-mappo`), narration reviewed and approved with edits, voiced via Kokoro `am_onyx` (Liam in for Kriti). Research and review by Kriti S.: the MAPPO notes on CTDE, parameter sharing, IPPO, value normalization, critic inputs, data reuse, PPO clipping and death masking. AI assistance: Claude Code built the beat sheet and Remotion scenes, fact-checked each claim against the notes and the paper, and ran the Gate T / Gate V checks.
