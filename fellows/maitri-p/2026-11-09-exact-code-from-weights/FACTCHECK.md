# FACTCHECK — policy-decompilation-exact

All numbers were checked against `results/CartPole-v1_legacy-reinforce/results.json` in https://github.com/maitripasale/policy-decompilation.

| # | Claim (beat) | Verdict | Source |
|---|---|---|---|
| 1 | Last week: tree code about 96% same move, 0 of 100 games exact (B00) | TRUE: week 7 reported 95.91%; this week's protocol gives a depth-6 tree 96.98%, 0/100 | Week 7 README; results.json |
| 2 | Each ReLU neuron is dead, always on or switching; dead and always-on neurons fold away; each switching neuron becomes one line (B01) | TRUE | `src/exact_decompiler.py` |
| 3 | Empirical folding: 1 dead, 5 always on folded; 98/100 games exact (B02) | TRUE: `dead: 1, always_on: 5, switching: 18`, `perfect_episodes: 98` | results.json |
| 4 | The missed neuron switches off when the cart goes further left than in training (B02) | As reported by the fellow | Fellow's analysis |
| 5 | Certified mode uses interval bound propagation over an input box; no neuron proven removable, all 24 kept (B03) | TRUE: certified row `dead: 0, always_on: 0, switching: 24` | results.json |
| 6 | Box: position and angle at the game's limits, speeds assumed (B03) | TRUE: `bounds_note` | results.json |
| 7 | Decompile seeds 500–529, test seeds 1000–1099, 100 unseen games (B04) | TRUE: `decompile_seeds [500, 530)`, `test_seeds [1000, 1100)` | results.json |
| 8 | Perfect games: tree d6 0 (191 nodes), empirical 98 (1,354), certified 100 (1,640), 3-digit 88 (1,640), one rule 0 (60) (B05) | TRUE | results.json |
| 9 | Exact program is 1,640 nodes; one linear rule is 60 nodes, 95.96%, 0 perfect (B06) | TRUE: 95.958% | results.json |
| 10 | Neuron-by-neuron simplification is erratic (B06) | TRUE: perfect games 46 → 78 → 86 → 72 → 64 → 52 → 6 → 0 as neurons are removed | results.json |
