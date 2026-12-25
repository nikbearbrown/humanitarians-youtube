# Sources

## Local project evidence

- `instagram-authenticity-tool/dashboard/app.py`
- `instagram-authenticity-tool/api/main.py`
- `instagram-authenticity-tool/DEMO.md`
- `instagram-authenticity-tool/models/train_baseline.py`
- `instagram-authenticity-tool/models/artifacts/metrics.json`
- `instagram-authenticity-tool/models/validate_external.py`
- `instagram-authenticity-tool/models/artifacts/external_validation.json`
- `instagram-authenticity-tool/models/EXTERNAL_VALIDATION.md`
- Git commits dated 2026-11-24 and 2026-11-27

## Claims verified from generated artifacts

- Training rows: 1,165
- Model signals: 10
- Random Forest five-fold mean ROC-AUC: 0.9902
- Random Forest five-fold mean accuracy: 0.9631
- Random Forest five-fold mean precision: 0.8970
- Random Forest five-fold mean recall: 0.8900
- Random Forest five-fold mean F1: 0.8923
- External benchmark rows: 5,000, balanced 2,500/2,500
- External ROC-AUC: 0.9654
- Accuracy at threshold 0.50: 0.6736
- Fake-class precision at threshold 0.50: 0.99885
- Fake-class recall at threshold 0.50: 0.3476

## Interpretation boundary

The external evaluation is a benchmark transfer test, not live Instagram validation. Two unavailable username inputs were left missing and handled by the trained pipeline's median imputation. Metrics describe this specific evaluation and do not establish production readiness.
