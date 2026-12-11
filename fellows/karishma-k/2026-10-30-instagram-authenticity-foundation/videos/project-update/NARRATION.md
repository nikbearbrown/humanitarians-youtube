# Narration — Building the Instagram Authenticity Dataset for Madison

## B00 — OPEN

Hi, I’m Karishma. This week, Aneesh and I defined a new Madison extension: an explainable tool that estimates whether public Instagram account and engagement signals appear authentic or suspicious.

## B01 — RESPONSIBLE FRAMING

The system is designed to return a risk estimate with supporting evidence—not declare that a person or account is fake. Legitimate accounts can share patterns with suspicious accounts, so uncertainty and missing-data warnings are part of the design.

## B02 — PROJECT FOUNDATION

I created the project repository and organized it into data, scraper, feature, model, API, dashboard, and test areas. I also documented the milestones, data contract, privacy limits, and the responsibilities shared between Aneesh and me.

## B03 — TEAM RESPONSIBILITIES

My role covers dataset auditing, feature engineering, baseline models, evaluation, and explanations. Aneesh’s role covers scraper integration, storage and API work, the review dashboard, and integration testing. Schema, privacy, testing, and the demo remain shared work.

## B04 — DATA PIPELINE

I added a preparation script for the two local public benchmark files. It validates the source labels, combines the account records, removes duplicates, preserves the source filename, and writes one processed feature table.

## B05 — PROCESSED DATASET

The current processed table contains one thousand one hundred sixty-five accounts and twelve columns. The benchmark labels contain nine hundred sixty-five genuine examples and two hundred suspicious or fake-labeled examples, with no duplicate output rows.

## B06 — DERIVED FEATURES

The pipeline also derives two starting ratios: followers divided by following, and posts divided by followers. These are candidate signals for later evaluation, not proof of authenticity by themselves.

## B07 — SAFETY BOUNDARIES

The project rules allow only public, permitted data and small test samples. They prohibit private-account collection, bypassing platform protections, and committing credentials, cookies, proxy lists, or unapproved scraped data.

## B08 — WHAT COMES NEXT

The next step is to audit schema quality, missing values, class balance, licensing, and label reliability before training baseline models. Model performance, explanations, scraper integration, and the dashboard are planned work—not completed results.

## B09 — CLOSE

That is our Madison foundation for this week. I’m Karishma, with Humanitarians AI.
