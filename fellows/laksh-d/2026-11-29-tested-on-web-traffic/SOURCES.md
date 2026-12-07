# SOURCES: Tested on Web Traffic

- Project code and results: https://github.com/lakshdhamija/rl-autoscaler @ 9ce5367 (2026-11-29, "Test the agents on
  web-server traffic they never saw"): `scripts/prepare_new_domains.py` (16-a-minute rule, gap days), `scripts/new_domains.py`
  (test sets, each run against HPA at equal cost), `results/new-domains.json`, `results/new-domains.png`,
  `data/nasa1995_http.*`, `data/clarknet1995_http.*`; earlier results `results/stress-hpa.json`, `results/ppo-hpa/*.json`;
  `train.py`, `policies.py`, `env.py`, `data.py`; README sections "Traffic it never saw" and "Plan".
- Web-server logs: NASA Kennedy Space Center WWW server (Jul-Aug 1995) and ClarkNet WWW server (Aug-Sep 1995),
  Internet Traffic Archive, https://ita.ee.lbl.gov/html/traces.html (freely redistributable). Not used: the University of
  Saskatchewan WWW server log (same archive) and BurstGPT (Wang et al., KDD 2025, CC BY 4.0), checked from the raw files.
- Training data of the agents (not shown in detail): Azure Functions Trace 2019 (Shahrad et al., USENIX ATC 2020, CC-BY 4.0);
  Huawei Cloud traces 2023 (Joosen et al., ACM SoCC 2023, CC BY 4.0).
- Recorded runs (this folder): `evidence/pytest_stdout.txt` (13 passed, at 9ce5367).
- Numbers and curves on screen: `evidence/make_evidence.py` -> `evidence/evidence.json`, embedded into `scenes.py`. Deterministic;
  it refuses to run on uncommitted repo changes, records the SHA-256 of each input and asserts every number against the brief.
- Chart in B05: redrawn natively from the evidence numbers; `results/new-domains.png` was the reference.
- Toolkit: brutalist.art commit 3a6d3979 (Fellow Tier ai-explainer, hai persona, Kokoro af_bella).
