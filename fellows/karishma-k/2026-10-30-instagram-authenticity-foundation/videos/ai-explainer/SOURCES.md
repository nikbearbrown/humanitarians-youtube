# Sources — Why Accuracy Can Mislead on Imbalanced Data

Primary project source:

- `instagram-authenticity-tool/data/processed/account_features.csv`

Supporting project records:

- `instagram-authenticity-tool/PROJECT_PLAN.md`
- `instagram-authenticity-tool/features/prepare_dataset.py`

## Verified calculation

- Total rows: 1,165.
- Genuine-labeled rows: 965.
- Suspicious/fake-labeled rows: 200.
- Majority-class share: `965 / 1165 = 0.828326...`, or approximately 82.8%.
- An always-genuine hypothetical baseline would have approximately 82.8% accuracy and zero recall for the suspicious-labeled class.

## Claim controls

- The baseline is hypothetical, not a trained-model result.
- Dataset labels are benchmark labels and may contain errors.
- No actual precision, recall, F1, ROC-AUC, false-positive rate, or confusion-matrix result is claimed.
