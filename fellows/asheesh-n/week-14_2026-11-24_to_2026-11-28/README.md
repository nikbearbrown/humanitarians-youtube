# Week 14 — Nov 24, 2026 to Nov 28, 2026

**Reporting period:** Nov 24, 2026 – Nov 28, 2026  
**Entry status:** Backfilled — written Dec 17, 2026

## Previous week

Trained a baseline classifier on TwiBot-20 and began preparing an Instagram-specific training set built around profile-level features.

## Work that was done this week

Prepared 1,165 training records from public fake/genuine account benchmarks and engineered 10 profile-level features: bio length, follower and following ratios, post frequency, username patterns (such as digit-heavy names), profile picture presence, and privacy status, among others.

Trained two models. Logistic Regression served as the explainable baseline, since its coefficients are easy to interpret. Random Forest outperformed it and was selected for production use. With 5-fold cross-validation, the Random Forest scored ROC-AUC 0.990, accuracy 96.3%, and F1 0.892.

These are in-sample numbers, since the folds all come from the same pool of data. They show the model learns the training distribution well, but they don't show how it handles accounts from a different source. External validation was flagged as needed before treating these numbers as real-world performance.

## Next steps

- Build the backend service and the reviewer dashboard around the model.
- Find an independent dataset for an external validation test.

## Placeholder for evidence

- Feature engineering notebook: [ADD LINK]
- Model comparison and cross-validation results: [ADD LINK]
- Instagram series video: [ADD LINK]
