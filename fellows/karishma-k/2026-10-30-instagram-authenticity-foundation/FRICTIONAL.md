# Friction Log — 2026-10-30

> **Backfill:** Covers work completed during **October 24–30, 2026**.

- **Project:** Madison — Instagram Engagement Authenticity / VeriScope
- **Fellow:** Karishma Suresh Kumar

## Focus of the week

Created the engineering foundation for the Instagram engagement-authenticity extension and prepared a local benchmark dataset.

## What was tried and expected

- Initialized the project repository and dependency structure.
- Added the project plan, data contract, and responsible-use boundaries.
- Added scraper foundations and a dataset-preparation script.
- Prepared derived account-level features and documented the local dataset workflow.

## Point of resistance

The extension needed a reproducible data contract while avoiding claims that benchmark labels prove real-world deception.

## Response

Documented responsible-use rules, kept local data out of Git, and separated dataset preparation from model conclusions.

## Evidence and verification

- [Initialize repository](https://github.com/SKKarishma20/instagram-authenticity-tool/commit/5f8ede5)
- [Scraper foundation and structure](https://github.com/SKKarishma20/instagram-authenticity-tool/commit/5f93f5f)
- [Project plan and data contract](https://github.com/SKKarishma20/instagram-authenticity-tool/commit/d36b17f)
- [Dataset preparation script](https://github.com/SKKarishma20/instagram-authenticity-tool/commit/882f87a)
- [Local-data safeguards](https://github.com/SKKarishma20/instagram-authenticity-tool/commit/341e7a2)

## AI contribution

AI-assisted tools were used for planning, drafting, coding support, and/or video production where applicable. Claims in this report are bounded by the linked commits and the explicitly identified local artifacts. Human review remained responsible for scope, accuracy, and approval.

## What remained unresolved

No classifier, risk score, API, dashboard, live-account analysis, or production scraper integration was complete. Dataset labels were not proof that a person or account was fake.

## Next step

Train an explainable baseline and expose its limitations clearly.
