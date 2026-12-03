# SOURCES: When Test Data Looks Different

- Project code: https://github.com/lakshdhamija/rl-autoscaler @ 9ce5367 (9ce5367dfaa36dfd3379b07f8034c4d602d3db98,
  "Test the agents on web-server traffic they never saw", 2026-11-29): `scripts/new_domains.py` (the agents and HPA on
  the web logs, each run against HPA at the same cost), `scripts/prepare_new_domains.py` (requests per minute from the
  logs, the 16-per-minute rule, counting noise), `scripts/stress.py` and `scripts/frontier.py` (`rule_late_at`),
  `src/rl_autoscaler/data.py` (`episodes`, `scale`, P99_TARGET), `src/rl_autoscaler/train.py` (ALL_DATA, Headroom,
  HEADROOM_TARGETS, WEEKLY), `src/rl_autoscaler/policies.py` (ThresholdPolicy); results `results/new-domains.json`,
  `results/stress-hpa.json`, `results/ppo-hpa/*.json`.
- Training data: Azure Functions Trace 2019, https://github.com/Azure/AzurePublicDataset, CC-BY 4.0 (Shahrad et al.,
  USENIX ATC 2020). Huawei Cloud traces 2023, https://github.com/sir-lab/data-release, CC BY 4.0 (Joosen et al.,
  "How Does It Function?", ACM SoCC 2023).
- Test-only data: NASA Kennedy Space Center WWW server log (1 July to 31 August 1995) and ClarkNet WWW server log
  (28 August to 10 September 1995), Internet Traffic Archive, https://ita.ee.lbl.gov/html/traces.html, freely
  redistributable. The B03 and B06 charts use NASA day 11 (11 July 1995) and Azure training app 73c0b04d, day 8.
- HPA rule: Kubernetes Horizontal Pod Autoscaler documentation (desired replicas = ceil(current x current metric / target)),
  as implemented in `policies.py`.
- Distribution shift: the standard machine-learning term for test data drawn from a different distribution than the
  training data. The example, numbers and practices on screen are the repo's own.
- Numbers on screen: `evidence/make_evidence.py` -> `evidence/evidence.json`, embedded into `scenes.py` and
  `vertical/scenes.py`. Deterministic; it asserts the expected counts and the clean checkout of 9ce5367 and stops on any
  difference.
- Toolkit: brutalist.art commit 3a6d3979 (Fellow Tier ai-explainer, hai persona, Kokoro af_bella).
- Template: `when-history-misleads` (structure, metadata, paperwork, scene helpers and layouts).
