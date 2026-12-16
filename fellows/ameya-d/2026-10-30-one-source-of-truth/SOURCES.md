# SOURCES — One Source of Truth (Donor-Assistant Ep. 1)

Primary (repo: donor-assistant):
- DECISIONS.md — D0 (superseded), D1 (slice), D3 (raw layer), D4 (single source of truth), D8 (facts vs search split).
- reports/step0_profile.md — row counts, EIN checks, mission coverage, lookalikes, skew.
- ARCHITECTURE.md — system framing; "every answer is cited, every number is checked."
- PLAN.md A5 — in-house alternative to CN "Horizon AI Search."
- contracts/cn_org.py — Pydantic contract; EIN key + provenance fields.
- ingest/cn_client.py, ingest/pull_cn.py — the GraphQL pull.

External:
- Charity Navigator Data API (Essentials plan), https://api.charitynavigator.org/graphql — the only data source.

All figures are CN fields or counts measured in the repo. No external numbers introduced.
