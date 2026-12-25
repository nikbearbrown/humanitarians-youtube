# Verification: Week 8 (Dec 7 – Dec 13, 2026)

**What was checked:** the week-8 results of the ant-foraging project at
[`6584894`](https://github.com/Nenyax-AI/team-work/commit/65848940dc746641808face5f05a312cb0ce4f8a)
(Nenyax-AI/team-work) and its public mirror
[`5390149`](https://github.com/sdevanathan96/ant-head-rl-research/commit/5390149).  
**When:** December 13, 2026.  
**How:** by re-reading the committed evaluation and probe files and re-running the test suite. No
training was re-run, so this checks that the reported numbers match the committed runs, not that a
fresh training run would reproduce them.

## Checks and results

| Check | Command or method | Result |
|---|---|---|
| Mirror holds the same files | Compare the git tree of `projects/learning-environments/ant-foraging` at `6584894` with the mirror's tree at `5390149` | Identical (tree `git rev-parse` hashes match) |
| Test suite | `.venv/bin/python -B -m pytest -q -p no:cacheprovider` in the mirror | **49 passed** |
| Discount used by each run | `learner.gamma` in every run's `config.json` | All 32 `gamma95/` runs: 0.95. All 10 `honest-3m/` runs: 0.99 |
| Reported scores and probe numbers | Recomputed from the committed files under `results/fix-compare/` (see below) | Match RESULTS.md §6.4, §8.5 and §8.6, except the items below |

## How the numbers were recomputed

All from the committed files under `results/fix-compare/` at `6584894`:

- **Team food:** `team_value` in each run's `eval_sampled.json`, averaged over seeds. The ± spread in
  RESULTS.md is the population standard deviation over seeds.
- **Direction shares:** the `hold_by` breakdowns in each run's `holder_probe.json` (`nest_dir`,
  `steps_home`, `spare`), pooled over seeds by weighting each seed's share by its `steps_per_ep`.
- **Late steps:** `hold_by.spare.late.steps_per_ep`, averaged over seeds.
- **Wrong pulls by steps to spare:** for each `spare` bucket, (1 − `nestward`) × `steps_per_ep`,
  summed over seeds, as a share of all wrong pulls.
- **Pulls toward the nest, holders preferring different actions, gaps:** `hold_nestward`,
  `hold_split` and `hold_margin`, each averaged over seeds; `hold_top` gives the preferred
  action's Q-value.

## Recomputed numbers

Sampled team food per episode (out of 12), mean over seeds:

| Runs | IPPO | MAPPO | VDN, tuned | QMIX, tuned |
|---|---:|---:|---:|---:|
| Grid, 3M steps, γ = 0.99 (seeds 0–4) | 11.94 | 11.79 | 10.67 | 11.14 |
| Grid, 1M steps, γ = 0.95 | 11.98 | 11.67 | 10.72 | 11.73 |
| Free world, 1M steps, γ = 0.95 | 8.76 | 8.84 | 10.35 | 10.71 |

With γ = 0.95, IPPO and MAPPO have seeds 0–4 and VDN and QMIX seeds 0–2. One IPPO free-world seed
scores 5.30.

Share of holders' preferred actions that point toward the nest, grid, 3M steps, pooled over seeds 0–4:

| Learner | Nest straight / diagonal | Steps home 0–2 / 3–4 / 5–8 | Late co-holding steps / episode |
|---|---|---|---:|
| VDN, tuned | 0.53 / 0.72 | 0.58 / 0.68 / 0.72 | 0.20 |
| QMIX, tuned | 0.69 / 0.78 | 0.70 / 0.79 / 0.78 | 0.41 |
| IPPO | 0.99 / 0.98 | 1.00 / 0.99 / 0.96 | 0.01 |
| MAPPO | 0.99 / 0.98 | 1.00 / 0.98 / 0.97 | 0.06 |

## Where the files differ from RESULTS.md

- RESULTS.md §6.4 says most wrong pulls happen with 30 or more steps to spare. That holds for VDN
  (61–63% of its wrong pulls) but not for QMIX (48–49%). The slides and videos don't use that claim.
- RESULTS.md §6.4 says a held piece can no longer get home on "at most 0.4" steps per episode. For
  QMIX it is 0.41, so the slides say "under half a step".
- The free-world QMIX gain from γ = 0.95 is 5.25 from the unrounded means; RESULTS.md says 5.2.
- RESULTS.md §8.6 compares the gap between the best and second-best action as a share of the
  preferred action's |Q|. That ratio grows partly because QMIX's top Q changes sign (grid −1.25 → 0.47,
  free −1.91 → 0.28). In Q units, VDN's gap about doubles (grid 0.038 → 0.091, free 0.022 → 0.041),
  QMIX's grows on the grid (0.050 → 0.065) but not in the free world (0.017 → 0.016). The slides use Q units.
