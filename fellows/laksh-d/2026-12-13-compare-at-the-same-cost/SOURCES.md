# SOURCES: Compare at the Same Cost

Every web source below was fetched and checked on 2026-12-13.

- Project code: rl-autoscaler, the project repository (local checkout), main @ aea2690
  (aea2690ae66737c70a72b922e1cd909b2ecdd5d0, 2026-12-13, "Score every agent version against HPA at the same cost, per
  app; remove unused code and data"), clean tree. The scoring before this change is its parent c1b4565
  (c1b45654bff7abe2c562bbf3e1ca71a541072e01, 2026-12-06), read with `git show`. The SHA-256 of every input is in
  `evidence/evidence.json`. Files: `scripts/evaluate.py` (TARGETS, `hpa_eval`, `change`, `point`, `iqm`, `compare`,
  `load_runs`), `src/rl_autoscaler/env.py` (boot delay, server-minute cost), `src/rl_autoscaler/train.py` (Headroom:
  the agent sets HPA's target each minute; CALIBRATED), `src/rl_autoscaler/policies.py`, `src/rl_autoscaler/data.py`,
  `README.md`, the Huawei 2023 data and metadata (`data/huawei2023_*.json`, `.csv.gz`); results
  `results/ppo-rebuild-all/` (15 runs) and
  `results/evaluate-val-ppo-rebuild-all+ppo-rebuild-azure+ppo-rebuild-huawei.json`; at c1b4565 `scripts/frontier.py`
  (6 targets), `scripts/evaluate.py` and `results/evaluate-val.json`.
- Previously reported numbers: the published fellowship README
  `fellows/laksh-d/2026-12-06-real-servers-honest-tests/README.md` (row "Huawei 2023 | -12.7% | -12.4% | -9.8%").
- Training data: Huawei Cloud traces 2023, https://github.com/sir-lab/data-release, CC BY 4.0 (Joosen et al., "How
  Does It Function? Characterizing Long-term Trends in Production Serverless Workloads", ACM SoCC 2023).
- R. Agarwal, M. Schwarzer, P. S. Castro, A. Courville, M. G. Bellemare, "Deep Reinforcement Learning at the Edge of
  the Statistical Precipice", NeurIPS 2021 (Outstanding Paper), https://arxiv.org/abs/2108.13264 (point estimates from
  a few runs ignore their uncertainty; report interval estimates and robust aggregates such as the interquartile
  mean). Used for B06; `evaluate.py` follows it.
- P. Henderson, R. Islam, P. Bachman, J. Pineau, D. Precup, D. Meger, "Deep Reinforcement Learning that Matters",
  AAAI 2018, https://arxiv.org/abs/1709.06560 (variance in methods and environments makes reported results hard to
  interpret; calls for significance metrics and standard reporting). Used for B06 (one training run is not enough).
- HPA: Kubernetes Horizontal Pod Autoscaler documentation,
  https://kubernetes.io/docs/tasks/run-application/horizontal-pod-autoscale/ (desired replicas = ceil(current x
  current metric / target)), as implemented in `policies.py` (checked for the previous explainer, unchanged).
- Numbers on screen: `evidence/make_evidence.py` -> `evidence/evidence.json`, embedded into `scenes.py` and
  `vertical/scenes.py`. Deterministic; it asserts the expected values and stops on any difference.
- Toolkit: brutalist.art commit 3a6d3979 (Fellow Tier ai-explainer, hai persona, Kokoro af_bella).
- Template: `test-set-once` (structure, metadata, paperwork, scene helpers, outro).
