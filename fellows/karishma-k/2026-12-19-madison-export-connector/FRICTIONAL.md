# Friction Log — Madison Export Connector

**Project:** Madison — VeriScope  
**Week:** December 12–19, 2026

## Focus of the week

Create a reproducible bridge between an authorized Madison scraper export and the input schema used by VeriScope’s scoring API.

## What was tried and expected

- Read post data from CSV or Excel.
- Read account metadata from a separate JSON record.
- Accept common aliases for account fields.
- Derive username, biography, post-count, and engagement values.
- Write one normalized JSON record for the downstream scoring workflow.
- Verify the central transformation with a focused unit test.

## Points of resistance and response

### The post export does not contain all VeriScope fields

- **What happened:** Likes and comments were available in the post export, but followers, following, biography, privacy, and profile-picture fields were not.
- **Response:** Required account metadata as a separate explicit input instead of inventing those values from the post spreadsheet.
- **Evidence:** [`integrations/README.md`](https://github.com/SKKarishma20/instagram-authenticity-tool/blob/main/integrations/README.md) and [`madison_adapter.py`](https://github.com/SKKarishma20/instagram-authenticity-tool/blob/main/integrations/madison_adapter.py).

### Source systems may use different field names

- **What happened:** Equivalent values can appear under names such as `followers`, `follower_count`, or `userFollowerCount`.
- **Response:** Added controlled alias lookup and normalized the output to VeriScope’s expected names and types.
- **Evidence:** [Commit `fa0566e`](https://github.com/SKKarishma20/instagram-authenticity-tool/commit/fa0566e).

### The full repository test collection is not isolated from legacy scraper dependencies

- **What happened:** Repository-wide collection stopped because older optional scraper modules import unavailable `praw` and `pymongo` packages.
- **Response:** Ran the new connector’s focused test separately, recorded its passing result, and documented that this does not verify the entire repository.
- **Result:** `1 passed in 0.49s` for `tests/test_madison_adapter.py`.

## AI contribution

AI-assisted coding support helped structure the adapter, tests, documentation, and reporting language. Human review verified the committed diff, reran the focused test, identified the repository-wide dependency limitation, and constrained the claims to the available evidence.

## What I understand now

- A connector is a schema boundary, not merely file-copying code.
- Missing source fields must remain explicit rather than being presented as observed values.
- A focused unit test can verify transformation logic without proving end-to-end integration.
- Test-environment failures and implementation failures should be reported separately.

## What remains unresolved

- Strong validation for missing and invalid account metadata.
- Representative input fixtures and end-to-end API verification.
- Clear test configuration separating core tests from optional legacy scraper tests.
- Approved production data governance and live-platform integration.
