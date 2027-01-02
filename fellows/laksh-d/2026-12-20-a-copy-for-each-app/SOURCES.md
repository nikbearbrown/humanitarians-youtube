# SOURCES: A Copy for Each App

- Project code and results: the rl-autoscaler repository (main) @ 1cc0a23 (2026-12-17, "Fine-tune a copy of each agent
  for each validation app, with a longer-training check"), on top of aea2690. Used: `scripts/modal_train.py`
  (`FINETUNE_STEPS`, `FIRST_SCORED_DAY`, `finetune_one`, `more_one`, `scoring`), `src/rl_autoscaler/train.py`
  (`finetune`, `VARIANTS`, `CALIBRATED`, the agent's six HPA targets), `scripts/evaluate.py` (HPA at 76 targets, per-app
  change at the agent's cost, median over apps, interquartile mean; `hpa_eval`, `change`, `point`, `compare`, `iqm`,
  `load_runs`), `src/rl_autoscaler/data.py` (`episodes`, `load`), `env.py`, `policies.py`, `tests/test_train.py`;
  `results/evaluate-val-ppo-forecast-1d+ppo-forecast-1d-more+ppo-forecast-1d-finetuned.json` (the stored validation
  scores of the "forecast, 1 day" agents, the check and the fine-tuned copies), the run folders
  `results/ppo-forecast-1d`, `results/ppo-forecast-1d-more` and `results/ppo-forecast-1d-finetuned` (15 files each,
  with per-app results); the four other `results/evaluate-val-*.json` files and the 13 earlier run folders (the
  versions shown under "Previously"); `data/*.json` (splits and days); README sections Approach, Everything tried and
  One fine-tuned copy per app.
- Previously reported figures: the earlier project update's `evidence/evidence.json`
  (`rl-autoscaler-videos/youtube/what-we-tried/`), cross-checked only: the 13 versions' scores, the squares ahead of
  HPA and the best Huawei 2023 score match.
- Traffic: Azure Functions Trace 2019 (Shahrad et al., USENIX ATC 2020, CC-BY 4.0); Huawei Cloud traces 2023 (Joosen
  et al., ACM SoCC 2023, CC BY 4.0); Huawei Public time series 2025 (Joosen et al., EuroSys 2025, CC BY 4.0),
  https://github.com/sir-lab/data-release.
- Interquartile mean over runs: Agarwal et al., Deep Reinforcement Learning at the Edge of the Statistical Precipice,
  NeurIPS 2021, as cited in the README.
- Learning method: PPO from Stable-Baselines3, as used in the repository; fine-tuning continues training a saved
  model with the same PPO settings (`train.finetune`).
- Recorded runs (this folder): `evidence/pytest_stdout.txt` (31 passed, at 1cc0a23).
- Numbers and charts on screen: `evidence/make_evidence.py` -> `evidence/evidence.json` (with the SHA-256 of every
  input), embedded into `scenes.py`. HPA is re-run on the validation apps with the repo's own functions to recompute
  the main score of all 45 runs shown (15 before, 15 check, 15 fine-tuned); nothing is trained and nothing is written
  inside the repo. It never opens a test set.
- Toolkit: brutalist.art commit 3a6d3979 (Fellow Tier ai-explainer, hai persona, Kokoro af_bella).
