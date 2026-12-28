# Week 16 — Dec 8, 2026 to Dec 12, 2026

**Reporting period:** Dec 8, 2026 – Dec 12, 2026  
**Entry status:** Backfilled — written Dec 17, 2026

## Previous week

Built the FastAPI backend, the Streamlit reviewer dashboard with batch auditing, three passing smoke tests, and a demo runbook.

## Work that was done this week

Tested the model on a completely separate 5,000-record Hugging Face dataset, without retraining. This was the most important result of the project so far.

The underlying signal held up: external ROC-AUC was 0.965, so the model still ranks suspicious accounts above genuine ones well. But at the default decision threshold, accuracy fell to 67.4% and recall on fake accounts dropped to 34.8%, meaning about two of every three fake accounts in that set would be missed. Precision on flagged accounts was 99.9%, so when the model flags something it is almost always right; it is just too cautious at the current cutoff.

The practical conclusion is that the model is sound, but the threshold has to be calibrated for each use case, depending on whether the client cares more about catching more fakes or avoiding false alarms. It should not be treated as a fixed value. Documented the external validation, prepared a status update and a slide for Komal, wrote a plain-language version for non-technical readers, and produced a VeriScope status video.

## Next steps

- Write a full end-to-end report on VeriScope.
- Restructure weekly reports so each clearly states its reporting period.

## Placeholder for evidence

- External validation notebook + results: [ADD LINK]
- Status update slide: [ADD LINK]
- Email update to Komal: [ADD LINK]
- VeriScope status video: [ADD LINK]
