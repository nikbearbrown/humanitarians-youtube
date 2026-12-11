# Sources

## Grounding example

- `instagram-authenticity-tool/models/train_baseline.py`
- `instagram-authenticity-tool/models/artifacts/metrics.json`
- `instagram-authenticity-tool/models/validate_external.py`
- `instagram-authenticity-tool/models/artifacts/external_validation.json`
- `instagram-authenticity-tool/models/EXTERNAL_VALIDATION.md`

## Claims requiring careful interpretation

- Cross-validation estimates stability across partitions of the available dataset; it does not create a new population.
- External validation evaluates a fixed model on independently sourced data and can reveal dataset shift, feature mismatch, and cutoff-calibration problems.
- ROC-AUC summarizes ranking across thresholds, while precision and recall depend on a selected threshold.
- A strong ROC-AUC can coexist with weak recall at a particular cutoff.

The explainer will not claim that either method proves fairness, causal validity, live-platform performance, or production readiness.
