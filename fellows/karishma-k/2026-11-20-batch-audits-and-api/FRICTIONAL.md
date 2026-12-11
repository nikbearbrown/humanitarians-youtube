# Friction Log — 2026-11-20

> **Backfill:** Covers work completed during **November 14–20, 2026**.

- **Project:** Madison — SignalGuard / VeriScope
- **Fellow:** Karishma Suresh Kumar

## Focus of the week

Extended the prototype from single-account review to batch audits and added a FastAPI scoring service.

## What was tried and expected

- Added CSV batch account upload and audit workflow.
- Added a reusable batch-upload template.
- Created a FastAPI scoring service around the existing model workflow.
- Pinned compatible API dependencies.

## Point of resistance

The original dashboard workflow did not scale beyond one account and tightly coupled the interface to local model logic.

## Response

Added structured batch input and a separate API layer with pinned dependencies.

## Evidence and verification

- [Batch audit workflow](https://github.com/SKKarishma20/instagram-authenticity-tool/commit/c446520)
- [Upload template](https://github.com/SKKarishma20/instagram-authenticity-tool/commit/e9faa47)
- [FastAPI scoring service](https://github.com/SKKarishma20/instagram-authenticity-tool/commit/d2680fb)
- [Compatible API dependencies](https://github.com/SKKarishma20/instagram-authenticity-tool/commit/f07d1bf)

## AI contribution

AI-assisted tools were used for planning, drafting, coding support, and/or video production where applicable. Claims in this report are bounded by the linked commits and the explicitly identified local artifacts. Human review remained responsible for scope, accuracy, and approval.

## What remained unresolved

The service was a local prototype, not a deployed production API or live Instagram integration.

## Next step

Connect the dashboard to the API and document a repeatable demonstration workflow.
