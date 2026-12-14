# Week 7 Report: RL Environments

**Project:** RL Environments (ant foraging, multi-agent RL)  
**Project Managers:** Dhruv P. and Dev S.  
**Fellow:** Sudhanva D. ([@sdevanathan96](https://github.com/sdevanathan96))  
**Week:** Nov 30 to Dec 6, 2026  
**Slides:** [slides.html](slides.html), presented to the team this week  
**Hours:** 23.0 ([HOURS.md](HOURS.md))

## Summary

I trained the tuned value-based learners (VDN and QMIX) to 3M steps, built a probe of why their
holders split, and trained the two-puller free world to 3M steps. Code, results and evaluation
files are in one commit:
[`d1226dc`](https://github.com/Nenyax-AI/team-work/commit/d1226dcb83b37e0a99adce50c1cf3a384812130f)
(public mirror [`dbf8c26`](https://github.com/sdevanathan96/ant-head-rl-research/commit/dbf8c2626069d6c58d96ee16020e4b98f65ca894)).

- **More training closes most of the grid gap.** Tuned VDN and QMIX score 10.67 and 11.14 / 12
  on the grid at 3M steps (8.55 and 8.44 at 1M), 0.5–1.2 below PPO's 1M scores. In the free world,
  at the same 3M budget, PPO is ahead on average: IPPO 10.86, MAPPO 10.27, VDN 9.88, QMIX 9.11.
- **Value-based holders split on near-ties, and the splits cost little.** On the grid the two
  holders of a piece see identical observations, yet VDN and QMIX holders prefer different actions
  on 15% and 24% of co-holding steps (PPO seed 0: 0–1%). Their top two action values are
  0.02–0.05 apart. Making one holder copy the other adds only 0.22 and 0.28 food.
- **With two pullers required, PPO pulls ahead at 3M steps.** IPPO 10.45, MAPPO 9.85, tuned IQL
  8.85, tuned VDN 8.42, and every PPO seed scores above every value-based seed.
- **Videos:** a project update and a discount-factor explainer (below), 16:9 and 9:16.
- **Slides:** [slides.html](slides.html), the deck I presented this week.

---

# Week 7 Tasks

## 1. RL Environments project update: "Three Million Steps Later"

Week-7 update on the ant-foraging code in
[Nenyax-AI/team-work](https://github.com/Nenyax-AI/team-work/tree/ant-head-research/projects/learning-environments/ant-foraging)
(public mirror: [sdevanathan96/ant-head-rl-research](https://github.com/sdevanathan96/ant-head-rl-research)):
tuned VDN and QMIX trained to 3M steps, a probe of why their holders split and what it costs,
and the two-puller free world trained to 3M steps.

- [16:9 video](https://drive.google.com/file/d/11cM5XQ6L87xFKEiLLWlhNKZsarg3x0so/view?usp=sharing)
- [9:16 video](https://drive.google.com/file/d/12MB_rAN9J84spiav2-vxZo-Bhjqj95Ql/view?usp=sharing)
- Beat sheets: [16:9](ant-head-rl-research/beat_sheet_16x9.json) · [9:16](ant-head-rl-research/beat_sheet_9x16.json)

## 2. STEM explainer: "The Price of Waiting."

What the discount factor γ does: a reward k steps away counts γ^k, a steady reward sums to
r / (1 − γ), and one step of delay costs 1 − γ of the value still to come. Shown with our ants'
γ = 0.99 and the near-tied action values from this week's holder probe.

- [16:9 video](https://drive.google.com/file/d/1lTLfCSzixjr1qvw5O1eGH5CBNN--waKO/view?usp=sharing)
- [9:16 video](https://drive.google.com/file/d/1KgzgXPRWLzNBCKoBL-QZ-lZJuW2nSn7u/view?usp=sharing)
- Beat sheets: [16:9](discount-factor/beat_sheet_16x9.json) · [9:16](discount-factor/beat_sheet_9x16.json)
- Source: Sutton & Barto. *Reinforcement Learning: An Introduction*, 2nd ed. MIT Press, 2018,
  §3.3 "Returns and Episodes". http://incompleteideas.net/book/the-book-2nd.html

## Task Subfolders

- [ant-head-rl-research](ant-head-rl-research/)
- [discount-factor](discount-factor/)

---

# Work Done This Week: RL Environments

All in [`d1226dc`](https://github.com/Nenyax-AI/team-work/commit/d1226dcb83b37e0a99adce50c1cf3a384812130f)
(mirror [`dbf8c26`](https://github.com/sdevanathan96/ant-head-rl-research/commit/dbf8c2626069d6c58d96ee16020e4b98f65ca894)).

**Tuned VDN and QMIX to 3M steps.** Seeds 0–4, both worlds (20 runs), sampled scores.

| Learner | Grid (/12) | Free world, 3M (/12) |
|---|---|---|
| VDN, tuned | 10.67 at 3M (8.55 at 1M) | 9.88 |
| QMIX, tuned | 11.14 at 3M (8.44 at 1M) | 9.11 |
| IPPO | 11.85 at 1M | 10.86 |
| MAPPO | 11.61 at 1M | 10.27 |

PPO was not run to 3M on the grid, where it already scores close to 12 at 1M. In the free world
PPO has seeds 0–2 and the seed ranges overlap (VDN 9.42–10.32, MAPPO 10.02–10.48).

**Holder probe.** `antrl/probe.py` and `scripts/holder_probe.py` ask each network what every ant
id would choose for the same observation, and run a copy test in which the higher-id holder of
every co-held piece takes the lower-id holder's action. On the grid, copying cuts stalled pulls
from 29–33 to 7–9 per episode but adds only 0.22 (VDN) and 0.28 (QMIX) food; in the free world
it changes food by −0.14 and +0.07. Value-based holders' preferred pulls point toward the nest on
70–78% of grid co-holding steps, against 97–100% for PPO.

**Two pullers required, to 3M steps.** IPPO, MAPPO, tuned IQL and tuned VDN, seeds 0–2 (12 runs).

| Free world, two pullers, sampled | 1M (/12) | 3M (/12) |
|---|---|---|
| IPPO | 8.54 | 10.45 |
| MAPPO | 7.40 | 9.85 |
| IQL, tuned | 7.58 | 8.85 |
| VDN, tuned | 7.57 | 8.42 |

The lowest PPO seed (9.16) is 0.06 above the highest value-based seed (9.10). VDN is still not
above IQL, whose ants can't see each other.

**Check.** 46 tests pass, 5 of them new for the probe. I recomputed the 3M-step tables from the
committed evaluation and probe files, and the headline numbers matched, with two exceptions in
RESULTS.md: QMIX's grid copy gain is +0.28 (mean of the per-seed changes), not +0.27, and in the
free world two runs' holders saw identical observations on 99.3% and 99.9% of co-holding steps,
not on every step.

**Next.** Find what else holds the value-based learners back on the grid, train grid PPO to 3M
steps for an equal-budget comparison, and train the two-puller free world past 3M steps, where
MAPPO is still improving.

---

# Frictional Log

## 2026-12-05: RL Environments, week 7

- **What I tried and expected:** Train tuned VDN and QMIX to 3M steps, expecting them to close
  the grid gap to PPO, and probe why their holders split.
- **What happened:** On the grid they closed most of the gap, but in the free world PPO pulled
  ahead at the same 3M budget. The probe showed that value-based holders split on near-tied
  action values, and that the splits cost only 0.22–0.28 food on the grid.
- **What I did next:** Because the copy test showed splits cost at most 0.6 food on any seed, I
  did not run the planned `agent_id=false` test. I also trained the two-puller free world to 3M
  steps, where PPO pulled ahead.
- **Who contributed what:** Everything was done solely by me with assistance from Claude Opus 5.5
- **What I understand now:** Holders agreeing and holders delivering food are different things:
  copying fixed agreement but barely changed food. Still unexplained: why value-based holders'
  preferred pulls point toward the nest less often than PPO's.
- **Evidence:** [`d1226dc`](https://github.com/Nenyax-AI/team-work/commit/d1226dcb83b37e0a99adce50c1cf3a384812130f)
  (mirror [`dbf8c26`](https://github.com/sdevanathan96/ant-head-rl-research/commit/dbf8c2626069d6c58d96ee16020e4b98f65ca894)),
  RESULTS.md §4.2, §6.3 and §8.5.

## 2026-12-05: Project update, discount-factor explainer and slides

- **What I tried and expected:** Make the week's two videos and slides from the committed
  results, with every number read from the evaluation files.
- **What happened:** The fact check found the two places above where RESULTS.md overstates
  (QMIX's copy gain, and identical observations in the free world). The PPO side of the probe is
  one model, seed 0 at 1M steps.
- **What I did next:** The update says "on the grid" for identical observations, shows +0.28,
  and says "in our probe" when comparing splits with PPO.
- **Who contributed what:** I chose the discount-factor topic and both titles, and approved both
  scripts. Claude Code (Claude Opus 5.5) drafted the scripts and slides, built the scenes in
  brutalist.art and ran the fact checks and render gates.
- **What I understand now:** With γ = 0.99, a reward 69 steps away counts about half, and one
  step of delay costs 1% of the value still to come.
- **Evidence:** beat sheets in [ant-head-rl-research/](ant-head-rl-research/) and
  [discount-factor/](discount-factor/); [slides.html](slides.html).
