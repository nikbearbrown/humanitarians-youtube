# SOURCES: Look at the Test Set Only Once

Every web source below was fetched and checked on 2026-12-06.

- Project code: rl-autoscaler, the project repository (local checkout) @ c1b4565 (c1b45654bff7abe2c562bbf3e1ca71a541072e01,
  2026-12-06, "Calibrated servers, rebuilt data with a validation group, Huawei 2025"); the code before the fix is its
  parent 67df2c1. The SHA-256 of every input is in `evidence/evidence.json`. Files: `README.md` (Data, Validation and test, Limits), `scripts/prepare_azure.py` and
  `scripts/prepare_huawei.py` (`select()`, before and after the fix), the `data/*.json` metadata selection strings,
  `scripts/evaluate.py` (SAMPLES, `iqm`, `compare`),
  `scripts/modal_train.py` (`--final`, `results/test-log.tsv`), `src/rl_autoscaler/data.py`, `src/rl_autoscaler/train.py`;
  results `results/evaluate-val.json`, `results/ppo-rebuild-all/`, `results/rppo-rebuild-all/`.
- Training data: Azure Functions Trace 2019, https://github.com/Azure/AzurePublicDataset, CC-BY 4.0 (Shahrad et al.,
  "Serverless in the Wild", USENIX ATC 2020). Huawei Cloud traces 2023, https://github.com/sir-lab/data-release,
  CC BY 4.0 (Joosen et al., "How Does It Function?", ACM SoCC 2023).
- scikit-learn user guide, "12. Common pitfalls and recommended practices", section 12.2 Data leakage:
  https://scikit-learn.org/stable/common_pitfalls.html (split into train and test first, before any preprocessing;
  never fit on the test data; leakage gives overly optimistic scores). Used for B01 and the B04 rule.
- scikit-learn user guide, "3.1 Cross-validation: evaluating estimator performance":
  https://scikit-learn.org/stable/modules/cross_validation.html (a validation set for choices; tuning on the test set
  lets knowledge of it leak into the model). Used for B01.
- S. Kaufman, S. Rosset, C. Perlich, O. Stitelman, "Leakage in Data Mining: Formulation, Detection, and Avoidance",
  ACM Transactions on Knowledge Discovery from Data 6(4), article 15, December 2012, doi:10.1145/2382577.2382579
  (checked via https://cris.iucc.ac.il, Tel Aviv University research portal; the ACM page refuses automated fetches).
  Used for B04.
- G. C. Cawley, N. L. C. Talbot, "On Over-fitting in Model Selection and Subsequent Selection Bias in Performance
  Evaluation", JMLR 11:2079-2107, 2010, https://jmlr.org/papers/v11/cawley10a.html. Used for B01 (reusing the data
  that chose a model to score it makes the score optimistic).
- R. Agarwal, M. Schwarzer, P. S. Castro, A. Courville, M. G. Bellemare, "Deep Reinforcement Learning at the Edge of
  the Statistical Precipice", NeurIPS 2021 (Outstanding Paper), https://arxiv.org/abs/2108.13264 (interquartile mean
  and bootstrap confidence intervals for few runs). Used for B06; `evaluate.py` follows it.
- HPA: Kubernetes Horizontal Pod Autoscaler documentation,
  https://kubernetes.io/docs/tasks/run-application/horizontal-pod-autoscale/ (desired replicas = ceil(current x
  current metric / target)), as implemented in `policies.py`.
- Numbers on screen: `evidence/make_evidence.py` -> `evidence/evidence.json`, embedded into `scenes.py` and
  `vertical/scenes.py`. Deterministic; it asserts the expected values and stops on any difference.
- Toolkit: brutalist.art commit 3a6d3979 (Fellow Tier ai-explainer, hai persona, Kokoro af_bella).
- Template: `distribution-shift` (structure, metadata, paperwork, scene helpers, outro).
