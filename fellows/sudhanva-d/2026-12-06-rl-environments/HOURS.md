# Weekly Hours: Week 7 — Value-Based Learners to 3M Steps, Holder Probe and Discount-Factor Explainer

**Project:** RL Environments (ant foraging, multi-agent RL)  
**Project Managers:** Dhruv P. and Dev S.  
**Report & Friction Log:** [FRICTIONAL.md](FRICTIONAL.md) · **Slides:** [slides.html](slides.html)  
**Work Record:** [WORK_PROGRESS.md](https://github.com/Nenyax-AI/team-work/blob/ant-head-research/projects/learning-environments/ant-foraging/WORK_PROGRESS.md) ([public mirror](https://github.com/sdevanathan96/ant-head-rl-research/blob/main/WORK_PROGRESS.md))  
**Report Week:** Nov 30 to Dec 6, 2026  
**Total Hours:** 23.0 hrs

---

## Weekly Hours Breakdown

| Category | Activity / Task Description | Evidence | Hours |
|---|---|---|---:|
| **Tuned VDN and QMIX to 3M Steps** | Tuned VDN and QMIX trained to 3M steps, seeds 0–4, both worlds (20 runs). Grid: VDN 10.67 and QMIX 11.14 (8.55 and 8.44 at 1M); free world: VDN 9.88 and QMIX 9.11, behind IPPO 10.86 and MAPPO 10.27 at the same 3M budget (sampled) | [`d1226dc`](https://github.com/Nenyax-AI/team-work/commit/d1226dcb83b37e0a99adce50c1cf3a384812130f) ([mirror](https://github.com/sdevanathan96/ant-head-rl-research/commit/dbf8c2626069d6c58d96ee16020e4b98f65ca894)) | 7.0 |
| **Holder Probe and Copy Test** | `antrl/probe.py` and `scripts/holder_probe.py`: what each ant id would choose for the same observation, and a copy test in which one holder copies the other. Value-based holders prefer different actions on 15–24% of grid co-holding steps (PPO 0–1%) because their top two actions are near-ties; copying adds only 0.22–0.28 food on the grid. 5 new tests, 46 pass | [`d1226dc`](https://github.com/Nenyax-AI/team-work/commit/d1226dcb83b37e0a99adce50c1cf3a384812130f) ([mirror](https://github.com/sdevanathan96/ant-head-rl-research/commit/dbf8c2626069d6c58d96ee16020e4b98f65ca894)) | 4.0 |
| **Two-Puller Free World to 3M Steps** | IPPO, MAPPO, tuned IQL and tuned VDN with two pullers required, seeds 0–2, 3M steps (12 runs): IPPO 10.45, MAPPO 9.85, IQL 8.85, VDN 8.42 (sampled); every PPO seed scores above every value-based seed | [`d1226dc`](https://github.com/Nenyax-AI/team-work/commit/d1226dcb83b37e0a99adce50c1cf3a384812130f) ([mirror](https://github.com/sdevanathan96/ant-head-rl-research/commit/dbf8c2626069d6c58d96ee16020e4b98f65ca894)) | 7.0 |
| **Project Update and STEM Explainer Videos** | Project update and discount-factor explainer, 16:9 and 9:16 | Update [16:9](https://drive.google.com/file/d/11cM5XQ6L87xFKEiLLWlhNKZsarg3x0so/view?usp=sharing) · [9:16](https://drive.google.com/file/d/12MB_rAN9J84spiav2-vxZo-Bhjqj95Ql/view?usp=sharing) · Explainer [16:9](https://drive.google.com/file/d/1lTLfCSzixjr1qvw5O1eGH5CBNN--waKO/view?usp=sharing) · [9:16](https://drive.google.com/file/d/1KgzgXPRWLzNBCKoBL-QZ-lZJuW2nSn7u/view?usp=sharing) · Beat sheets: [update](ant-head-rl-research/) · [explainer](discount-factor/) | 3.0 |
| **Weekly Presentation Slides** | HTML deck of the week's results, and presenting it to the team | [slides.html](slides.html) | 1.0 |
| **Research, Engineering, Video & Slides Subtotal** | | | **22.0** |
| **Documentation** | RESULTS.md §4.2, §6.3, §8.5 and §9.7 and the README; weekly report and Frictional log | [`d1226dc`](https://github.com/Nenyax-AI/team-work/commit/d1226dcb83b37e0a99adce50c1cf3a384812130f) ([mirror](https://github.com/sdevanathan96/ant-head-rl-research/commit/dbf8c2626069d6c58d96ee16020e4b98f65ca894)) · [FRICTIONAL.md](FRICTIONAL.md) | 1.0 |
| **Meetings** | Presented this week's work to the team; the time is counted in the slides row | [slides.html](slides.html) | 0.0 |
| **Total** | | | **23.0** |
