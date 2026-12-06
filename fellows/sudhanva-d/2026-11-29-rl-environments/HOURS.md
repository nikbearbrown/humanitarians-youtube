# Weekly Hours: Week 6 — Two-Puller Free World, PPO Screen and Winner's Curse Explainer

**Project:** RL Environments (ant foraging, multi-agent RL)  
**Report & Friction Log:** [FRICTIONAL.md](FRICTIONAL.md)  
**Work Record:** [WORK_PROGRESS.md](https://github.com/Nenyax-AI/team-work/blob/ant-head-research/projects/learning-environments/ant-foraging/WORK_PROGRESS.md) ([public mirror](https://github.com/sdevanathan96/ant-head-rl-research/blob/main/WORK_PROGRESS.md))  
**Report Week:** Nov 23 to Nov 29, 2026  
**Total Hours:** 21.0 hrs

---

## Weekly Hours Breakdown

| Category | Activity / Task Description | Evidence | Hours |
|---|---|---|---:|
| **Sampled Scores During Training** | Every evaluation during training also scores sampled actions on the same held-out episodes and logs them as `s_*` columns of `metrics.csv`; a test confirms training is unchanged | [`9601baf`](https://github.com/Nenyax-AI/team-work/commit/9601bafbd2f1cf59d820201c0be77eb6292b6f58) ([mirror](https://github.com/sdevanathan96/ant-head-rl-research/commit/28a7df261b52f4dd0d99373f3ac007196af17f01)) | 4.0 |
| **Two-Puller Free World** | `--env no_solo_drag=true`: a free-world piece moves only when at least two holders pull, so one ant can't drag it alone; new test, 41 tests pass | [`9601baf`](https://github.com/Nenyax-AI/team-work/commit/9601bafbd2f1cf59d820201c0be77eb6292b6f58) ([mirror](https://github.com/sdevanathan96/ant-head-rl-research/commit/28a7df261b52f4dd0d99373f3ac007196af17f01)) | 4.0 |
| **PPO Screen and 5-Seed Confirmation** | Five single changes on seed 0 for IPPO and MAPPO in both worlds (24 runs, defaults included); the winner, 256-step rollouts, rerun on seeds 1–4 (16 runs) trailed the defaults in the free world (8.65 / 8.81 against 9.59 / 9.43), so PPO keeps its defaults | [`9601baf`](https://github.com/Nenyax-AI/team-work/commit/9601bafbd2f1cf59d820201c0be77eb6292b6f58) ([mirror](https://github.com/sdevanathan96/ant-head-rl-research/commit/28a7df261b52f4dd0d99373f3ac007196af17f01)) | 4.0 |
| **Two-Puller Runs** | IPPO, MAPPO, tuned IQL and tuned VDN with two pullers required, seeds 0–2, 1M steps (12 runs): IPPO 8.54, IQL 7.58, VDN 7.57, MAPPO 7.40 (sampled) | [`9601baf`](https://github.com/Nenyax-AI/team-work/commit/9601bafbd2f1cf59d820201c0be77eb6292b6f58) ([mirror](https://github.com/sdevanathan96/ant-head-rl-research/commit/28a7df261b52f4dd0d99373f3ac007196af17f01)) | 4.0 |
| **Project Update and STEM Explainer Videos** | Project update and winner's-curse explainer, 16:9 and 9:16 | Update [16:9](https://drive.google.com/file/d/1i2n42UB53XT-1BZx1dsB70_iJ5YppuT9/view?usp=sharing) · [9:16](https://drive.google.com/file/d/1yaDc1LIZ-rXsI7sYiWQyQDlXnQ9h0s8Z/view?usp=sharing) · Explainer [16:9](https://drive.google.com/file/d/1846zbumIUD_UQ5yejqiogl6RE1aUgJj4/view?usp=sharing) · [9:16](https://drive.google.com/file/d/1Dwpctaund72nzt8Rfgs2wWM1x31Xd5FV/view?usp=sharing) · Beat sheets: [update](ant-head-rl-research/) · [explainer](winners-curse/) | 4.0 |
| **Research, Engineering & Video Subtotal** | | | **20.0** |
| **Documentation** | RESULTS.md §4.1, §8.4 and §9.5 and the README; weekly report and Frictional log | [`9601baf`](https://github.com/Nenyax-AI/team-work/commit/9601bafbd2f1cf59d820201c0be77eb6292b6f58) ([mirror](https://github.com/sdevanathan96/ant-head-rl-research/commit/28a7df261b52f4dd0d99373f3ac007196af17f01)) · [FRICTIONAL.md](FRICTIONAL.md) | 1.0 |
| **Meetings** | No meetings this week | — | 0.0 |
| **Total** | | | **21.0** |
