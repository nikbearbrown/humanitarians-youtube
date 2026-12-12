# Week 6 Tasks

## 1. RL Environments project update: "Making the Ants Need Each Other"

Week-6 update on the ant-foraging code in
[Nenyax-AI/team-work](https://github.com/Nenyax-AI/team-work/tree/ant-head-research/projects/learning-environments/ant-foraging)
(public mirror: [sdevanathan96/ant-head-rl-research](https://github.com/sdevanathan96/ant-head-rl-research)):
a free-world switch under which one ant can no longer drag a piece alone, what it did to each
learner, sampled scores logged during training, and a screen of PPO's settings.

- [16:9 video](https://drive.google.com/file/d/1i2n42UB53XT-1BZx1dsB70_iJ5YppuT9/view?usp=sharing)
- [9:16 video](https://drive.google.com/file/d/1yaDc1LIZ-rXsI7sYiWQyQDlXnQ9h0s8Z/view?usp=sharing)
- Beat sheets: [16:9](ant-head-rl-research/beat_sheet_16x9.json) · [9:16](ant-head-rl-research/beat_sheet_9x16.json)

## 2. STEM explainer: "The Winner's Curse."

Why the best of several noisy scores overstates the winner, shown with a small simulation and
with our one-seed PPO screen, and why the winner is re-tested on fresh seeds.

- [16:9 video](https://drive.google.com/file/d/1846zbumIUD_UQ5yejqiogl6RE1aUgJj4/view?usp=sharing)
- [9:16 video](https://drive.google.com/file/d/1Dwpctaund72nzt8Rfgs2wWM1x31Xd5FV/view?usp=sharing)
- Beat sheets: [16:9](winners-curse/beat_sheet_16x9.json) · [9:16](winners-curse/beat_sheet_9x16.json)
- Sources: Capen, Clapp & Campbell. *Competitive Bidding in High-Risk Situations.* Journal of Petroleum Technology 23(6), 1971. https://doi.org/10.2118/2993-PA ·
  Thaler. *Anomalies: The Winner's Curse.* Journal of Economic Perspectives 2(1), 1988. https://doi.org/10.1257/jep.2.1.191 ·
  Cawley & Talbot. *On Over-fitting in Model Selection and Subsequent Selection Bias in Performance Evaluation.* JMLR 11, 2010. https://jmlr.org/papers/v11/cawley10a.html

## Task Subfolders

- [ant-head-rl-research](ant-head-rl-research/)
- [winners-curse](winners-curse/)

---

# Work Done This Week: RL Environments

All in `9601baf` (mirror [`28a7df2`](https://github.com/sdevanathan96/ant-head-rl-research/commit/28a7df261b52f4dd0d99373f3ac007196af17f01)).

**Sampled scores during training.** Every evaluation during training now also scores sampled
actions on the same held-out episodes, logged as `s_*` columns of `metrics.csv`, so the
learning curves use the headline protocol. A test checks that training is unchanged.

**Two pullers required.** With `--env no_solo_drag=true`, a free-world piece moves only when at
least two holders pull, so one ant can't drag it alone. Off by default.

| Free world, 1M steps, seeds 0–2, sampled | Two pullers required (/12) | Usual free world (/12) | Pieces, all paired (/4) |
|---|---|---|---|
| IPPO | 8.54 | 9.51 | 2.63 |
| IQL, tuned | 7.58 | 9.45 | 2.23 |
| VDN, tuned | 7.57 | 9.48 | 2.61 |
| MAPPO | 7.40 | 9.69 | 2.06 |

Every learner loses 1.0–2.3 points, and stalled pulls rise to 17–23 per episode. IQL, whose ants
can't see each other, still scores level with VDN. PPO is still climbing at 1M steps.

**PPO screen.** Five single changes on seed 0, IPPO and MAPPO, both worlds. 256-step rollouts
won narrowly (11.23 against 11.12 for IPPO, 10.50 against 10.40 for MAPPO). On 5 seeds they
match the defaults on the grid and trail them in the free world (8.65 against 9.59, 8.81
against 9.43), so PPO keeps its defaults.

**Check.** 41 tests pass. Recomputed the RESULTS §4.1 and §8.4 tables from the committed
evaluation files of all 52 runs; every number matched.

**Next.** Train the two-puller free world past 1M steps, and hide one holder's home vector to
see whether the pair still agrees.

---

# Frictional Log

## 2026-11-29: RL Environments, week 6

- Requiring two pullers lowered every score but did not separate IQL from VDN at 1M steps.
- The PPO screen's winner led by about a tenth of a point on one seed, less than the spread
  between seeds, and trailed the defaults on four fresh seeds in the free world.

## 2026-11-29: Winner's curse explainer

- The screen's margin only reads as small next to the spread between seeds. The default runs for
  seeds 1–4 predate sampled logging during training, so that row uses final-model scores.
