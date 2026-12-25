# Week 15 — Dec 1, 2026 to Dec 5, 2026

**Reporting period:** Dec 1, 2026 – Dec 5, 2026  
**Entry status:** Backfilled — written Dec 17, 2026

## Previous week

Built a 1,165-record Instagram training set with 10 engineered features; Random Forest beat the Logistic Regression baseline with 5-fold CV ROC-AUC 0.990 and 96.3% accuracy.

## Work that was done this week

Built the supporting infrastructure. The FastAPI backend has three endpoints: a health check, a scoring endpoint that returns a risk score for an account, and a model-info endpoint that reports which model version is running.

The Streamlit dashboard is where a reviewer works. It shows a risk score with a visual risk meter, a feature-importance view explaining which signals drove the score, an engagement evidence view, and batch auditing so a CSV or XLSX of many accounts can be scored at once. The design keeps VeriScope as a review aid: it helps a person decide which accounts to look at closely, rather than issuing an automatic accusation.

Wrote three smoke tests (all passing) and a demo runbook so someone else can run the tool from scratch. This is roughly the work captured in the December 7 upload.

## Next steps

- Run the external validation on a separate dataset the model has never seen.
- Prepare a status update for Komal.

## Placeholder for evidence

- FastAPI backend code: [ADD LINK]
- Streamlit dashboard (screenshot / demo): [ADD LINK]
- Smoke tests + demo runbook: [ADD LINK]
- Instagram series video: [ADD LINK]
