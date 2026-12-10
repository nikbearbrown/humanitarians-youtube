# FACTCHECK — policy-decompilation-three-envs

Claims were checked against https://github.com/maitripasale/policy-decompilation: `results/SUMMARY.md`, `results/planted/results.json`, `configs/*.json` and commit `5703a01`.

| # | Claim (beat) | Verdict | Source |
|---|---|---|---|
| 1 | Last week: certified code matched CartPole on 100/100 unseen games (B00) | TRUE | Week 8 results |
| 2 | PPO for CartPole (16×8), DQN 32×32 for Acrobot and MountainCar (B01) | TRUE | `configs/*.json`, results tables |
| 3 | Retraining MountainCar from its config gives bit-identical weights (B01) | TRUE: "retraining the 150k config reproduces the saved weights bit-for-bit" | commit `5703a01` message |
| 4 | 3 planted rules; certified program = network on 20,000 box samples for all 3 (B02) | TRUE: `certified_equals_network_box: 1.0`, `reference_states: 20000` for each rule | `results/planted/results.json` |
| 5 | Both linear rules recovered exactly, cosine 1.0000 (B02) | TRUE: `cosine_to_planted_direction: 1.0` for `cartpole_linear` and `mountaincar_momentum` | `results/planted/results.json` |
| 6 | MountainCar: 32×32 no goal in 150k steps; 64×64 not by 55k; velocity ±0.07 vs position 1.8 (B03) | TRUE | `configs/MountainCar-v0.json` `notes` |
| 7 | Rescaling folded into the first layer; code uses raw units (B03) | TRUE: `scale_obs_to_unit_box: true`, "folded exactly into the first layer on export" | `configs/MountainCar-v0.json` |
| 8 | 300k-step run never reached the goal (B03) | TRUE | commit `5703a01` message |
| 9 | Best tree 92.78% / 0, 94.66% / 2, 97.75% / 22 perfect; certified 100% / 100 in all three (B04) | TRUE for the seed-0 agents (tree depth 8 rows) | `results/SUMMARY.md` |
| 10 | Exact programs about 1,650 nodes (CartPole), about 9,800 (Acrobot); trees beat the simplifier on Acrobot at small sizes (B05) | As reported by the fellow | Fellow's results |
