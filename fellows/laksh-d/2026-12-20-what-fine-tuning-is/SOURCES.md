# SOURCES: What Fine-Tuning Is

Every web source below was fetched and checked on 2026-12-17.

- Project code: rl-autoscaler, the project repository (local checkout), main @ 1cc0a23
  (1cc0a23ebe1ae55e0768faa07b16d47aa001d934, 2026-12-17, "Fine-tune a copy of each agent for each validation app, with
  a longer-training check"), clean tree, on top of aea2690. First read as uncommitted work on top of aea2690 (source
  "PENDING"); the evidence was computed at the commit. The SHA-256 of every input is in `evidence/evidence.json`.
  Files: `scripts/modal_train.py` (STEPS, FINETUNE_STEPS, FIRST_SCORED_DAY, `finetune_one`, `more_one`, `scoring`),
  `src/rl_autoscaler/train.py` (`finetune`: "Same PPO settings as the shared run"; VARIANTS, CALIBRATED, DOMAINS),
  `scripts/evaluate.py` (TARGETS, `hpa_eval`, `change`, `point`, `iqm`, `rule_late_at`, `load_runs`),
  `src/rl_autoscaler/data.py` (`episodes`, `load`), `src/rl_autoscaler/env.py` (late requests: not served in the minute
  they arrive), `src/rl_autoscaler/policies.py`, `README.md` section "One fine-tuned copy per app"; results
  `results/ppo-forecast-1d/`, `results/ppo-forecast-1d-more/`, `results/ppo-forecast-1d-finetuned/` (15 runs each) and
  `results/evaluate-val-ppo-forecast-1d+ppo-forecast-1d-more+ppo-forecast-1d-finetuned.json`; the data and metadata in
  `data/` (validation apps, training days).
- Traffic: Huawei Cloud traces 2023, https://github.com/sir-lab/data-release, CC BY 4.0 (Joosen et al., "How Does It
  Function? Characterizing Long-term Trends in Production Serverless Workloads", ACM SoCC 2023); Azure Functions Trace
  2019, https://github.com/Azure/AzurePublicDataset, CC-BY 4.0 (Shahrad et al., USENIX ATC 2020); Huawei Public time
  series 2025, https://github.com/sir-lab/data-release, CC BY 4.0 (Joosen et al., ACM EuroSys 2025). The example app in
  B03 and B04 is the Huawei Cloud 2023 validation app pri-60 (training days only).
- Fine-tuning as a general method (B02: start from a trained model and keep training it on the target data):
  J. Howard, S. Ruder, "Universal Language Model Fine-tuning for Text Classification", ACL 2018,
  https://arxiv.org/abs/1801.06146 (a pretrained language model fine-tuned on a target task);
  J. Yosinski, J. Clune, Y. Bengio, H. Lipson, "How transferable are features in deep neural networks?", NIPS 2014,
  https://arxiv.org/abs/1411.1792 (a network started from transferred features, then fine-tuned on the target data).
  The reel makes no claim about large language models. The new-hire line is an analogy, stated as one.
- HPA: Kubernetes Horizontal Pod Autoscaler documentation,
  https://kubernetes.io/docs/tasks/run-application/horizontal-pod-autoscale/ (desired replicas = ceil(current x
  current metric / target)), as implemented in `policies.py` (checked for the earlier explainers, unchanged).
- Numbers on screen: `evidence/make_evidence.py` -> `evidence/evidence.json`, embedded into `scenes.py` and
  `vertical/scenes.py`. Deterministic; it asserts the expected values and stops on any difference.
- Toolkit: brutalist.art commit 3a6d3979 (Fellow Tier ai-explainer, hai persona, Kokoro af_bella).
- Template: `compare-at-the-same-cost` (structure, metadata, paperwork, scene helpers, outro), with the later fixes
  from `what-we-tried` (GATE T accent colour in B01, B01 typing speed, em dash clean-up).
