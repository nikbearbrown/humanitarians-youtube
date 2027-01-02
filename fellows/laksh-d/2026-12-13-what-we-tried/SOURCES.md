# SOURCES: What We Tried, and What We Found

- Project code and results: the rl-autoscaler repository (main) @ aea2690 (2026-12-13, "Score every agent version
  against HPA at the same cost, per app; remove unused code and data"), on top of c1b4565. First checked on the
  uncommitted working tree on top of c1b4565; every input SHA-256 compared at the commit. Used: `scripts/evaluate.py`
  (HPA at 76 targets, per-app change at the agent's cost, median over apps, interquartile mean; `hpa_eval`, `change`,
  `point`, `compare`, `iqm`, `load_runs`, `rule_late_at`), `scripts/modal_train.py` (what each version trains on),
  `src/rl_autoscaler/train.py` (the agent's six HPA targets), `env.py`, `data.py`, `policies.py`;
  `results/evaluate-val-*.json` (4 files: the stored validation scores of all 13 versions) and the 13 run folders
  (`results/ppo-rebuild-all`, `ppo-rebuild-azure`, `ppo-rebuild-huawei`, `ppo-rebuild-all2025`,
  `ppo-rebuild-all2025-feedback`, `ppo-tuned-16`, `ppo-tuned-16-all2025`, `dqn-rebuild-all`, `rppo-rebuild-all`,
  `ppo-forecast-7d`, `ppo-forecast-1d`, `ppo-rise-all2025`, `ppo-rise-match-all2025`); `data/*.json` (splits);
  README sections Approach and Everything tried.
- The earlier scoring: `scripts/frontier.py` and `scripts/evaluate.py` at c1b4565 (read with `git show`). The code for
  DQN, RecurrentPPO, the settings search (Optuna) and the feedback input is at c1b4565, as the README says; aea2690
  keeps their results.
- Previously reported figures: the earlier project update's README
  (`humanitarians-youtube/fellows/laksh-d/2026-12-06-real-servers-honest-tests/README.md`), its
  `evidence/evidence.json` and beat sheet (`rl-autoscaler-videos/youtube/real-servers-honest-tests/`).
- Traffic: Azure Functions Trace 2019 (Shahrad et al., USENIX ATC 2020, CC-BY 4.0); Huawei Cloud traces 2023 (Joosen
  et al., ACM SoCC 2023, CC BY 4.0); Huawei Public time series 2025 (Joosen et al., EuroSys 2025, CC BY 4.0),
  https://github.com/sir-lab/data-release.
- Interquartile mean over runs: Agarwal et al., Deep Reinforcement Learning at the Edge of the Statistical Precipice,
  NeurIPS 2021, as cited in the README.
- Learning methods and search: PPO and DQN from Stable-Baselines3, RecurrentPPO from sb3-contrib, settings search with
  Optuna, as used in the repository.
- Recorded runs (this folder): `evidence/pytest_stdout.txt` (30 passed, at aea2690).
- Numbers and charts on screen: `evidence/make_evidence.py` -> `evidence/evidence.json` (with the SHA-256 of every
  input), embedded into `scenes.py`. HPA is re-run on the validation apps with the repo's own functions to recompute
  each plain PPO agent's score; nothing is trained and nothing is written inside the repo. It never opens a test set.
- Toolkit: brutalist.art commit 3a6d3979 (Fellow Tier ai-explainer, hai persona, Kokoro af_bella).
