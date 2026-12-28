# SOURCES: Real Servers, Honest Tests

- Project code and results: the rl-autoscaler repository (main) @ c1b4565 (2026-12-06, "Calibrated servers, rebuilt
  data with a validation group, Huawei 2025"; first checked on the uncommitted tree on top of 67df2c1, every input
  SHA-256 unchanged at the commit). Used: `src/rl_autoscaler/train.py` (calibrated servers, boot delays, balanced
  domains), `env.py` (boot delay in the observation, request cost), `policies.py` (the HPA rule), `data.py`;
  `scripts/evaluate.py` (validation scoring: 1,000 app resamples, interquartile mean, 95% range, test log),
  `scripts/frontier.py`, `scripts/calibrated.py`; `results/calibrated.json` and `results/ppo-calibrated/*.json`
  (the earlier data selection); `results/evaluate-val.json` and `results/ppo-rebuild-all/*.json` (validation);
  `data/*.json` (selection and splits); README sections on data, measured servers and approach.
- Earlier data selection (500 requests a minute on every day): `data/azure2019_http_apps.json` at 67df2c1.
- Training and test traffic: Azure Functions Trace 2019 (Shahrad et al., USENIX ATC 2020, CC-BY 4.0); Huawei Cloud
  traces 2023 (Joosen et al., ACM SoCC 2023, CC BY 4.0); Huawei Public time series 2025 (Joosen et al., EuroSys 2025,
  CC BY 4.0), https://github.com/sir-lab/data-release.
- Measured servers: Huawei Public cold start traces 2025, Region 2, 31 daily files in `data/raw/huawei2025/coldstarts/R2`
  (Joosen et al., Serverless Cold Starts and Where to Find Them, EuroSys 2025, CC BY 4.0); virtual machine start-up
  56 s to 124 s on average (Hao et al., An Empirical Analysis of VM Startup Times in Public IaaS Clouds, IEEE CLOUD 2021),
  as cited in the README; request cost from Huawei Private `function_delay_minute` (`data/huawei2023_private_cost.*`).
- Ranges: Agarwal et al., Deep Reinforcement Learning at the Edge of the Statistical Precipice, NeurIPS 2021
  (interquartile mean and bootstrap ranges), as cited in the README.
- Recorded runs (this folder): `evidence/pytest_stdout.txt` (29 passed, at c1b4565).
- Numbers and curves on screen: `evidence/make_evidence.py` -> `evidence/evidence.json` (with the SHA-256 of all 122
  inputs), embedded into `scenes.py`. Deterministic; HPA is re-run on the validation apps with the repo's own
  functions, and `results/evaluate-val.json` is replayed exactly. It never opens a test set.
- Toolkit: brutalist.art commit 3a6d3979 (Fellow Tier ai-explainer, hai persona, Kokoro af_bella).
