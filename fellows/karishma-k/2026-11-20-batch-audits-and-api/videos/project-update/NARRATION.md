# Narration — From Single Accounts to Batch Audits and an API

## B00 — OPEN
Hi, I’m Karishma. This week, SignalGuard moved beyond reviewing one account at a time. I added a batch-audit workflow and the first API service for programmatic account scoring.

## B01 — BATCH UPLOAD
The dashboard can now accept a CSV or Excel file containing multiple public-account records. Each row represents one account, with fields for followers, following, posts, biography length, username properties, profile picture, and privacy status.

## B02 — INPUT VALIDATION
Before scoring, the workflow checks that the required columns are present. If anything is missing, the dashboard names the missing fields and directs the reviewer to the upload template instead of silently producing incomplete results.

## B03 — DERIVED FEATURES
For every valid row, the workflow calculates followers divided by following and posts divided by followers. These derived ratios are combined with the original account signals in the same ten-feature structure used by the trained baseline.

## B04 — BATCH SCORING
The random-forest baseline then produces a model-based risk score for each account. The dashboard maps that score to lower, mixed, or higher review priority using the same thresholds as the single-account workflow.

## B05 — REVIEW AND DOWNLOAD
Reviewers can inspect usernames, scores, priority levels, and key account counts in one table. They can then download the complete audit results as a CSV for further review and documentation.

## B06 — API SERVICE
I also added a FastAPI service. Its health endpoint confirms that the service and model are available, while its scoring endpoint accepts one validated account request and returns a structured response.

## B07 — EXPLAINABLE RESPONSE
The API response includes the risk score, review priority, two derived ratios, and a clear disclaimer that the output is a risk estimate—not proof that an account is fake.

## B08 — CURRENT BOUNDARY
This is a local research prototype, not a deployed production service. It still needs automated API tests, authentication, persistent storage, security review, independent model validation, and careful scraper integration.

## B09 — CLOSE
This week turned SignalGuard from a single review screen into the foundation for repeatable batch and API workflows. I’m Karishma, with Humanitarians AI.
