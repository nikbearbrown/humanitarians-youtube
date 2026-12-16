# Narration — From SignalGuard to VeriScope: Validation and Transparency

## B00 — OPEN
Hi, I’m Karishma. This week, the Instagram account-review prototype became VeriScope. I connected the dashboard to the scoring API, improved the review experience, and added stronger internal and external model validation.

## B01 — END-TO-END WORKFLOW
The manual review screen now sends profile signals to the FastAPI scoring endpoint. The backend validates the request, runs the saved Random Forest model, and returns a risk estimate, review priority, and supporting ratios to the dashboard.

## B02 — SAFER FALLBACK AND DEMO FLOW
If the local API is unavailable, the dashboard clearly warns the reviewer before using the local model directly. I also added a demo runbook covering the backend, dashboard, health check, single-profile review, and batch audit workflow.

## B03 — VERISCOPE EXPERIENCE
I renamed the prototype VeriScope and polished the interface for clearer review. The dashboard now includes stronger contrast, visible keyboard focus, a username label, and a command-center summary showing that this is an offline demo trained on 1,165 labeled records and ten profile signals.

## B04 — PROVENANCE AND SCOPE
Transparency is now part of the product, not just the documentation. A model-information endpoint explains the training source, feature list, and intended interpretation. The interface also states that the score is a suspicious-pattern estimate for review prioritization—not proof of identity or intent.

## B05 — FIVE-FOLD CROSS-VALIDATION
I added stratified five-fold cross-validation to both baseline models. For the Random Forest, the mean ROC-AUC was 0.9902, with mean accuracy of 0.9631, precision of 0.897, recall of 0.89, and F1 of 0.8923 across the folds.

## B06 — INDEPENDENT EXTERNAL TEST
I then evaluated the saved model, without retraining, on a separate balanced benchmark containing 5,000 records. The external ROC-AUC was 0.9654, showing that the model still ranked many suspicious examples above genuine examples on different data.

## B07 — THE THRESHOLD FINDING
But the default 0.50 cutoff did not transfer well. At that threshold, fake-account precision was about 99.9 percent, while recall was only 34.8 percent. In other words, the model was very cautious when it flagged an account, but it missed many suspicious examples.

## B08 — LIMITS AND NEXT STEP
This is benchmark transfer validation, not live Instagram validation. Two username inputs were unavailable in the external dataset and were median-imputed. Next, I need to calibrate the decision threshold on representative labeled data and choose the precision-recall tradeoff based on the reviewer’s actual goal.

## B09 — CLOSE
This week moved VeriScope from a working demo toward a more transparent and testable research prototype. I’m Karishma, with Humanitarians AI.
