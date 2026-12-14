# Sudhanva D.

**Agreement end date (per Fellows roster):** February 28, 2027

**Role:** Software Engineer  
**Individual project:** [Ant foraging, multi-agent RL](https://github.com/Nenyax-AI/team-work/tree/ant-head-research/projects/learning-environments/ant-foraging): training ant agents to forage alone, then together (public mirror: [sdevanathan96/ant-head-rl-research](https://github.com/sdevanathan96/ant-head-rl-research))  
**Group project:** [RL Environments](https://github.com/Nenyax-AI/team-work/tree/ant-head-research/projects/learning-environments) (Nenyax-AI/team-work)  
**Project managers:** Dhruv P. and Dev S. ([Project Manager directory](../project-managers/README.md))  
**GitHub:** [@sdevanathan96](https://github.com/sdevanathan96)

## Weekly Work

Each week's report is linked first on its line. From week 8 the report is the week folder's `README.md`, with a separate Frictional log and a verification record; weeks 1–7 combine the report and the log in `FRICTIONAL.md`.
Hours for every week, with evidence links: [HOURS.md](HOURS.md).
Renewal requests: [renewal-requests/](renewal-requests/).

- [Week 1: October 25](2026-10-25-rl-environments/): research for the RL Environments project (training ant agents to forage alone, then together, with multi-agent RL) and a quotient-filter explainer. [Frictional log](2026-10-25-rl-environments/FRICTIONAL.md)
  - [ant-head-rl-research/](2026-10-25-rl-environments/ant-head-rl-research/): project-update beat sheets, 16:9 and 9:16
  - [quotient-filter/](2026-10-25-rl-environments/quotient-filter/): explainer beat sheets, 16:9 and 9:16
- [Week 2: November 1](2026-11-01-rl-environments/): first code and results for the RL Environments project (two foraging worlds, six multi-agent learners, and a check of what the 12/12 result actually measures) and a HyperLogLog explainer. [Frictional log](2026-11-01-rl-environments/FRICTIONAL.md)
  - [ant-head-rl-research/](2026-11-01-rl-environments/ant-head-rl-research/): project-update beat sheets, 16:9 and 9:16
  - [hyperloglog/](2026-11-01-rl-environments/hyperloglog/): explainer beat sheets, 16:9 and 9:16
- [Week 3: November 8](2026-11-08-rl-environments/): the RL Environments ants without the scripted cue (a timeout bug fixed and longer training; pairs of ants learn to carry pieces home, 11.77/12 on the grid) and an IPPO explainer. [Frictional log](2026-11-08-rl-environments/FRICTIONAL.md)
  - [ant-head-rl-research/](2026-11-08-rl-environments/ant-head-rl-research/): project-update beat sheets, 16:9 and 9:16
  - [ippo/](2026-11-08-rl-environments/ippo/): explainer beat sheets, 16:9 and 9:16
- [Week 4: November 15](2026-11-15-rl-environments/): all six RL Environments learners compared in both worlds, a count of pieces ants carry in pairs, and how paired ants coordinate (IPPO 11.75/12 on the grid), plus a value-decomposition explainer. [Frictional log](2026-11-15-rl-environments/FRICTIONAL.md)
  - [ant-head-rl-research/](2026-11-15-rl-environments/ant-head-rl-research/): project-update beat sheets, 16:9 and 9:16
  - [value-decomposition/](2026-11-15-rl-environments/value-decomposition/): explainer beat sheets, 16:9 and 9:16
- [Week 5: November 22](2026-11-22-rl-environments/): why QMIX collapsed in the RL Environments project and how two settings fixed it (grid QMIX 0.13 → 8.44/12), sampled scores as the headline, and the move to Nenyax-AI/team-work, plus a target-networks explainer. [Frictional log](2026-11-22-rl-environments/FRICTIONAL.md)
  - [ant-head-rl-research/](2026-11-22-rl-environments/ant-head-rl-research/): project-update beat sheets, 16:9 and 9:16
  - [target-networks/](2026-11-22-rl-environments/target-networks/): explainer beat sheets, 16:9 and 9:16
- [Week 6: November 29](2026-11-29-rl-environments/): requiring two pullers in the RL Environments free world (every learner loses 1.0–2.3 points; IQL stays level with VDN at 1M steps), sampled scores logged during training, and a PPO screen whose winner trailed the defaults on fresh seeds, plus a winner's-curse explainer. [Frictional log](2026-11-29-rl-environments/FRICTIONAL.md)
  - [ant-head-rl-research/](2026-11-29-rl-environments/ant-head-rl-research/): project-update beat sheets, 16:9 and 9:16
  - [winners-curse/](2026-11-29-rl-environments/winners-curse/): explainer beat sheets, 16:9 and 9:16
- [Week 7: December 6](2026-12-06-rl-environments/): tuned VDN and QMIX trained to 3M steps in the RL Environments project (grid 10.67 and 11.14; behind PPO in the free world at the same budget), a probe showing value-based holders split on near-tied action values at little cost, and the two-puller free world at 3M steps, where PPO pulls ahead, plus a discount-factor explainer. [Report and Frictional log](2026-12-06-rl-environments/FRICTIONAL.md) · [Slides](2026-12-06-rl-environments/slides.html)
  - [ant-head-rl-research/](2026-12-06-rl-environments/ant-head-rl-research/): project-update beat sheets, 16:9 and 9:16
  - [discount-factor/](2026-12-06-rl-environments/discount-factor/): explainer beat sheets, 16:9 and 9:16
- [Week 8: December 13](2026-12-13-rl-environments/): [Report](2026-12-13-rl-environments/README.md) · [Frictional log](2026-12-13-rl-environments/FRICTIONAL.md) · [Verification](2026-12-13-rl-environments/VERIFICATION.md) · [Slides](2026-12-13-rl-environments/slides.html). Grid PPO trained to 3M steps (still ahead of VDN and QMIX at equal steps), where value-based holders pull the wrong way (most often next to the nest), and a lower discount factor (γ = 0.95) that lifts QMIX from 8.44 to 11.73 on the grid, plus an action-gap explainer.
  - [ant-head-rl-research/](2026-12-13-rl-environments/ant-head-rl-research/): project-update beat sheets, 16:9 and 9:16
  - [action-gap/](2026-12-13-rl-environments/action-gap/): explainer beat sheets, 16:9 and 9:16

## Voice

Kokoro `am_onyx` for every report.

## Frictional note

Each weekly folder carries a `FRICTIONAL.md` with dated entries on what was tried
and where the work resisted.
