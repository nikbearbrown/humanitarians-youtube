# Weekly Hours: Week 8 — Grid PPO to 3M Steps, Direction Probe, Lower Discount and Action-Gap Explainer

**Individual Project:** [Ant foraging, multi-agent RL](https://github.com/Nenyax-AI/team-work/tree/ant-head-research/projects/learning-environments/ant-foraging)  
**Group Project:** [RL Environments](https://github.com/Nenyax-AI/team-work/tree/ant-head-research/projects/learning-environments) (Nenyax-AI/team-work)  
**Project Managers:** Dhruv P. and Dev S.  
**Weekly Report:** [README.md](README.md) · **Frictional Log:** [FRICTIONAL.md](FRICTIONAL.md) · **Slides:** [slides.html](slides.html)  
**Report Week:** Dec 7 to Dec 13, 2026  
**Total Hours:** 22.0 hrs

---

## Weekly Hours Breakdown

| Category | Activity / Task Description | Evidence | Hours |
|---|---|---|---:|
| **Grid PPO to 3M Steps** | IPPO and MAPPO trained to 3M steps on the grid, seeds 0–4 (10 runs): IPPO 11.94 and MAPPO 11.79; at equal steps, tuned VDN and QMIX trail by 0.65–1.27 (sampled) | [`6584894`](https://github.com/Nenyax-AI/team-work/commit/65848940dc746641808face5f05a312cb0ce4f8a) ([mirror](https://github.com/sdevanathan96/ant-head-rl-research/commit/5390149)) | 6.0 |
| **Direction Probe** | The holder probe breaks each preferred action down by where the load stands (nest straight or diagonal, steps home, steps to spare). Value-based holders pull toward the nest less often when the nest is near (VDN least when exactly one move leads home); running out of time and tied moves don't explain it. 28 earlier probe files regenerated; 49 tests pass | [`6584894`](https://github.com/Nenyax-AI/team-work/commit/65848940dc746641808face5f05a312cb0ce4f8a) ([mirror](https://github.com/sdevanathan96/ant-head-rl-research/commit/5390149)) | 6.0 |
| **Lower Discount (γ = 0.95)** | All four learners trained with γ = 0.95 for 1M steps in both worlds (32 runs): QMIX 8.44 → 11.73 on the grid and 5.47 → 10.71 in the free world; VDN and QMIX holders pull toward the nest on 88–100% of steps; PPO gains at most 0.13 on the grid and loses 0.6–0.8 in the free world. The default stays γ = 0.99 | [`6584894`](https://github.com/Nenyax-AI/team-work/commit/65848940dc746641808face5f05a312cb0ce4f8a) ([mirror](https://github.com/sdevanathan96/ant-head-rl-research/commit/5390149)) | 4.0 |
| **Project Update and STEM Explainer Videos** | Project update and action-gap explainer, 16:9 and 9:16 | Update [16:9](https://drive.google.com/file/d/1dZ8em2qs2CpeeaWdaTKEtgYX9Bsut-rS/view?usp=sharing) · [9:16](https://drive.google.com/file/d/19REPXkR8faVB-q5NhuJpuEu9GP2Jjq7X/view?usp=sharing) · Explainer [16:9](https://drive.google.com/file/d/1u0A4EGNFaOWaC2Qpqwmjg55EFDuOuo8F/view?usp=sharing) · [9:16](https://drive.google.com/file/d/1FQLyHHR_4uhtdSBHHcnFh-zuNcjnzm4Z/view?usp=sharing) · Beat sheets: [update](ant-head-rl-research/) · [explainer](action-gap/) | 4.0 |
| **Weekly Presentation Slides** | HTML deck of the week's results, and presenting it to the team | [slides.html](slides.html) | 1.0 |
| **Research, Engineering, Video & Slides Subtotal** | | | **21.0** |
| **Documentation** | RESULTS.md §6.4, §8.5, §8.6 and §9.8 and the README; weekly report, verification record and Frictional log | [`6584894`](https://github.com/Nenyax-AI/team-work/commit/65848940dc746641808face5f05a312cb0ce4f8a) ([mirror](https://github.com/sdevanathan96/ant-head-rl-research/commit/5390149)) · [README.md](README.md) · [VERIFICATION.md](VERIFICATION.md) · [FRICTIONAL.md](FRICTIONAL.md) | 1.0 |
| **Meetings** | Presented this week's work to the team; the time is counted in the slides row | [slides.html](slides.html) | 0.0 |
| **Total** | | | **22.0** |
