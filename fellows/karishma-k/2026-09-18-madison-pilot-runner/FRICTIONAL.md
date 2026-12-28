# Friction Log — 2026-09-18

> **Backfill:** Covers work completed during **September 12–18, 2026**.

- **Project:** Madison — Persona-Aware LLM Visibility
- **Fellow:** Karishma Suresh Kumar

## Focus of the week

Prepared a reproducible pilot runner and a 117-attempt schedule for the 39-prompt dataset.

## What was tried and expected

- Scheduled every prompt three times, producing 117 planned attempts.
- Built offline request-preview and response-recording structures.
- Added checks for prompt coverage, attempt counts, wording preservation, offline behavior, and error-safe record preservation.
- Recorded that all five local runner checks passed.
- Prepared weekly project-update and dry-run explainer videos.

## Point of resistance

The experiment needed to distinguish planned run slots from actual observations and avoid losing partial records after an error.

## Response

Added offline checks, unique attempt scheduling, metadata fields, and stop-and-preserve behavior before enabling network requests.

## Evidence and verification

- No public code or research-data link was available for this period. This is explicitly recorded as an evidence gap.

## AI contribution

AI-assisted tools were used for planning, drafting, coding support, and/or video production where applicable. Claims in this report are bounded by the linked commits and the explicitly identified local artifacts. Human review remained responsible for scope, accuracy, and approval.

## What remained unresolved

API access was not configured. No requests were sent to a model and no real answers were collected.

## Next step

Confirm the model and API configuration, then test a small number of fresh independent requests.
