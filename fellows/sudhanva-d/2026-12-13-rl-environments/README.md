# The Discount Test: grid PPO to 3M steps, the direction probe and γ = 0.95

**Report by Sudhanva D. · dated 13 December 2026 · for Week 8, 7 – 13 December 2026**

- **Individual project:** [Ant foraging, multi-agent RL](https://github.com/Nenyax-AI/team-work/tree/ant-head-research/projects/learning-environments/ant-foraging) (public mirror: [sdevanathan96/ant-head-rl-research](https://github.com/sdevanathan96/ant-head-rl-research))
- **Group project:** [RL Environments](https://github.com/Nenyax-AI/team-work/tree/ant-head-research/projects/learning-environments) (Nenyax-AI/team-work)
- **Project managers:** Dhruv P. and Dev S. ([Project Manager directory](../../project-managers/README.md))
- **Role:** Software Engineer · **GitHub:** [@sdevanathan96](https://github.com/sdevanathan96)
- **Code for this week:** [`6584894`](https://github.com/Nenyax-AI/team-work/commit/65848940dc746641808face5f05a312cb0ce4f8a) in Nenyax-AI/team-work; the same files are public as [`5390149`](https://github.com/sdevanathan96/ant-head-rl-research/commit/5390149)
- **Presentation:** I presented this week's work to the team with [slides.html](slides.html).
- **Videos:** project update "The Discount Test" ([16:9](https://drive.google.com/file/d/1dZ8em2qs2CpeeaWdaTKEtgYX9Bsut-rS/view?usp=sharing) · [9:16](https://drive.google.com/file/d/19REPXkR8faVB-q5NhuJpuEu9GP2Jjq7X/view?usp=sharing)) and STEM explainer "The Action Gap." ([16:9](https://drive.google.com/file/d/1u0A4EGNFaOWaC2Qpqwmjg55EFDuOuo8F/view?usp=sharing) · [9:16](https://drive.google.com/file/d/1FQLyHHR_4uhtdSBHHcnFh-zuNcjnzm4Z/view?usp=sharing))
- **Hours:** 22.0 ([HOURS.md](HOURS.md))
- **Verification:** [VERIFICATION.md](VERIFICATION.md)
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)
- **Previous week:** [Week 7 report](../2026-12-06-rl-environments/FRICTIONAL.md)

## What I did this week

1. **Trained grid PPO to 3M steps** (6 hrs), seeds 0–4, so the 3M-step value-based runs have an
   equal-budget comparison. IPPO scores 11.94 and MAPPO 11.79 out of 12; tuned VDN (10.67) and
   QMIX (11.14) trail by 0.65–1.27.
2. **Broke the holder probe down by where the load stands** (6 hrs): nest straight or diagonal,
   steps home and steps to spare. On the grid, VDN holders prefer pulls toward the nest least when
   exactly one move leads home (53%), and VDN and QMIX holders do so less often within 2 steps of the
   nest than 5–8 steps away (VDN 58% against 72%, QMIX 70% against 78%).
   Running out of time and tied moves don't explain it.
3. **Retrained all four learners with a lower discount, γ = 0.95** (4 hrs), for 1M steps in both
   worlds (32 runs). QMIX rises from 8.44 to 11.73 on the grid and from 5.47 to 10.71 in the free
   world, and VDN and QMIX holders now prefer pulls toward the nest on 88–100% of steps. PPO gains
   at most 0.13 on the grid and loses 0.6–0.8 in the free world. The default stays γ = 0.99.
4. **Made the project update and a STEM explainer on the action gap** (4 hrs), 16:9 and 9:16.
5. **Built the slides and presented them to the team** (1 hr).

Plus 1 hr of documentation. **Week total: 22.0 hrs.**

## Links to the work

| What | Where to see it |
|---|---|
| This week's code, results and evaluation files | [`6584894`](https://github.com/Nenyax-AI/team-work/commit/65848940dc746641808face5f05a312cb0ce4f8a) (mirror [`5390149`](https://github.com/sdevanathan96/ant-head-rl-research/commit/5390149)) |
| Write-up of the results | `RESULTS.md` §6.4, §8.5 and §8.6 at that commit ([mirror copy](https://github.com/sdevanathan96/ant-head-rl-research/blob/5390149/RESULTS.md)) |
| My check of the numbers and tests | [VERIFICATION.md](VERIFICATION.md) |
| The deck I presented | [slides.html](slides.html) |
| Project update, "The Discount Test" | [16:9](https://drive.google.com/file/d/1dZ8em2qs2CpeeaWdaTKEtgYX9Bsut-rS/view?usp=sharing) · [9:16](https://drive.google.com/file/d/19REPXkR8faVB-q5NhuJpuEu9GP2Jjq7X/view?usp=sharing) · [beat sheets](ant-head-rl-research/) |
| STEM explainer, "The Action Gap." | [16:9](https://drive.google.com/file/d/1u0A4EGNFaOWaC2Qpqwmjg55EFDuOuo8F/view?usp=sharing) · [9:16](https://drive.google.com/file/d/1FQLyHHR_4uhtdSBHHcnFh-zuNcjnzm4Z/view?usp=sharing) · [beat sheets](action-gap/) |
| Hours | [HOURS.md](HOURS.md) · [all weeks](../HOURS.md) |
| Process log | [FRICTIONAL.md](FRICTIONAL.md) |

## Evidence for each claim

| Claim | What backs it | How to check it | Evidence class |
|---|---|---|---|
| At 3M steps on the grid, IPPO scores 11.94 and MAPPO 11.79; VDN and QMIX trail by 0.65–1.27 | `results/fix-compare/{honest-3m,tuned-3m}/grid-*/eval_sampled.json` at `6584894` | Average `team_value` over the seeds; [VERIFICATION.md](VERIFICATION.md) has the table | **Committed results, recomputed by me** |
| Value-based holders pull toward the nest less often within 2 steps of it than 5–8 steps away, and VDN least when one move leads home | `hold_by` in `results/fix-compare/tuned-3m/grid-*/holder_probe.json` | Pool the `hold_by` shares over seeds, weighted by steps per episode; [VERIFICATION.md](VERIFICATION.md) has the table | **Committed results, recomputed by me** |
| With γ = 0.95, QMIX reaches 11.73 (grid) and 10.71 (free), and holders pull home on 88–100% of steps | `results/fix-compare/gamma95/*/eval_sampled.json` and `holder_probe.json` | Average `team_value` and `hold_nestward` over the seeds; [VERIFICATION.md](VERIFICATION.md) | **Committed results, recomputed by me** |
| The γ = 0.95 runs really used γ = 0.95 | `learner.gamma` in each run's `config.json` | Read the 32 configs | **Committed configs, checked by me** |
| 49 tests pass | `tests/` at `6584894` | `pytest -q` in the project | **Run by me on December 13** |
| Both videos were made, in two aspect ratios | Drive links and beat sheets above | Open the links | **Viewable by anyone with the link** |
| I presented the deck to the team | [slides.html](slides.html) | Ask the project managers | **Reported by me** |

## Blockers

None.

## What is not yet established

- The γ = 0.95 result is one value of γ at 1M steps, with 3 seeds for VDN and QMIX.
- In the free world, VDN and QMIX lead PPO at 1M steps, but PPO keeps improving long after 1M
  (10.3–10.9 at 3M and 11.4–11.5 at 10M with γ = 0.99), so the lead is learning speed, not a
  final level.
- Why value-based holders err more often near the nest is open.

## Next

1. Firm up the lower-discount result: more seeds for VDN and QMIX, a second value such as γ = 0.97,
   longer runs, and IQL and the two-puller world.
2. Find out why the lower discount hurts PPO in the free world, and why value-based holders err
   more often near the nest.
3. Train the two-puller free world past 3M steps, where MAPPO is still improving.
