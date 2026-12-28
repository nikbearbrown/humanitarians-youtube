# Friction Log — 2026-11-27

> **Backfill:** Covers work completed during **November 21–27, 2026**.

- **Project:** Madison — VeriScope
- **Fellow:** Karishma Suresh Kumar

## Focus of the week

Connected the dashboard to the API, strengthened model transparency, added cross-validation and external-validation workflows, and renamed the product VeriScope.

## What was tried and expected

- Connected dashboard scoring to the FastAPI backend and added a demo runbook.
- Improved contrast, keyboard focus, provenance, model scope, and review context.
- Added five-fold cross-validation metrics.
- Added an independent external-validation workflow and documentation.
- Updated the product branding from SignalGuard to VeriScope.

## Point of resistance

A polished interface could obscure model scope, provenance, and the difference between internal and external validation.

## Response

Added explicit transparency fields and separate internal cross-validation and external-validation workflows.

## Evidence and verification

- [Dashboard-to-API connection](https://github.com/SKKarishma20/instagram-authenticity-tool/commit/e9eed33)
- [Demo runbook](https://github.com/SKKarishma20/instagram-authenticity-tool/commit/3dc8194)
- [Model provenance and scope](https://github.com/SKKarishma20/instagram-authenticity-tool/commit/fc5ab1d)
- [VeriScope branding](https://github.com/SKKarishma20/instagram-authenticity-tool/commit/2669469)
- [Five-fold cross-validation](https://github.com/SKKarishma20/instagram-authenticity-tool/commit/f86af0f)
- [Independent external validation](https://github.com/SKKarishma20/instagram-authenticity-tool/commit/94ee842)

## AI contribution

AI-assisted tools were used for planning, drafting, coding support, and/or video production where applicable. Claims in this report are bounded by the linked commits and the explicitly identified local artifacts. Human review remained responsible for scope, accuracy, and approval.

## What remained unresolved

Internal and external benchmark results did not establish production readiness or validate the system on live Instagram accounts.

## Next step

Consolidate the prototype into a clear, repeatable demonstration and document threshold-calibration work.
