# Friction Log — 2026-11-09

> **Backfill:** Covers work completed during **October 31–November 9, 2026**.

- **Project:** Madison — SignalGuard / VeriScope
- **Fellow:** Karishma Suresh Kumar

## Focus of the week

Added explainable baseline models and a local account-risk review dashboard, then improved its product-style review experience.

## What was tried and expected

- Trained and documented explainable baseline models and evaluation outputs.
- Added a local dashboard for account-risk review.
- Displayed model feature importance and improved form readability.
- Separated engagement evidence review from the account-risk score.

## Point of resistance

A single risk result could be misread as a definitive authenticity judgment, while class imbalance made metric selection important.

## Response

Added model transparency, feature importance, responsible wording, and a separate engagement-evidence section.

## Evidence and verification

- [Baseline models and evaluation](https://github.com/SKKarishma20/instagram-authenticity-tool/commit/e964611)
- [Local review dashboard](https://github.com/SKKarishma20/instagram-authenticity-tool/commit/ae0a55e)
- [Feature importance](https://github.com/SKKarishma20/instagram-authenticity-tool/commit/96a9400)
- [Product-style dashboard](https://github.com/SKKarishma20/instagram-authenticity-tool/commit/c2d4b6f)
- [Input contrast](https://github.com/SKKarishma20/instagram-authenticity-tool/commit/197db15)
- [Separate engagement evidence](https://github.com/SKKarishma20/instagram-authenticity-tool/commit/da03f78)

## AI contribution

AI-assisted tools were used for planning, drafting, coding support, and/or video production where applicable. Claims in this report are bounded by the linked commits and the explicitly identified local artifacts. Human review remained responsible for scope, accuracy, and approval.

## What remained unresolved

This was a local prototype trained on a benchmark dataset. It was not production-ready and did not prove that an account was fake.

## Next step

Strengthen the separation between model risk and engagement evidence, and prevent leakage in later validation.
