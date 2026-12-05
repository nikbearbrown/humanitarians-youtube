# FACTCHECK — One Source of Truth (Donor-Assistant Ep. 1)

Every on-screen / narrated claim traces to a repo source. Served/final figures only.

| Claim (as shown/said) | Source (file) | Verbatim basis |
|---|---|---|
| In-house rebuild of Charity Navigator's outsourced search | ARCHITECTURE.md, PLAN.md A5 | measured in-house alternative to CN "Horizon AI Search" |
| CN Data API is the only source + single source of truth | DECISIONS.md D4 | "the CN Data API ... is the only data source and the truth for this project" |
| Rejected IRS BMF / 990 XML / ProPublica as extra sources | DECISIONS.md D4 (supersedes D0) | "Rejected: IRS BMF, IRS 990 XML and ProPublica as extra sources" |
| Slice = Hunger + Housing and Homelessness, nationwide | DECISIONS.md D1 | "Hunger + Housing and Homelessness, nationwide" |
| Whole slice in 5 requests, 11 used of 10,000 | DECISIONS.md D4 | "the whole slice came in 5 requests (11 used in total, of 10,000)" |
| 20,253 organizations | reports/step0_profile.md:30; D1 | "Rows: 20,253" |
| Keyed by EIN, never by name | DECISIONS.md D4/D1; contracts/cn_org.py | EIN primary key; names collide (D1) |
| Raw stored once, never edited, fetched_at per field | DECISIONS.md D3; ingest/cn_client.py | raw layer never edited, provenance per field |
| Mission present 97.5% | DECISIONS.md D4; step0_profile.md | "Mission present 97.5%" |
| 0 bad EIN formats, 0 duplicate EINs | reports/step0_profile.md:30 | "Bad EIN format: 0. Duplicate EINs: 0. PASS" |
| Stars/scores 100% consistent with CN published bands | DECISIONS.md D4 | "scores and stars 100% consistent with CN's published bands" |
| 958 names contain "Habitat for Humanity" | DECISIONS.md D1; step0_profile.md | "958 names contain Habitat for Humanity" |
| 121 EINs share exact name "Habitat for Humanity International" | DECISIONS.md D1 | "121 EINs share the exact name Habitat for Humanity International" |
| Affordable housing = 63% of slice (12,707 orgs) | DECISIONS.md D1 | "affordable housing is 63% of the slice (12,707 orgs)" |
| Essentials has no dollar figures; money refused w/ CN link | DECISIONS.md D4 | "no dollar figures (Essentials has none) ... 'CN Essentials has no financial figures' plus the CN page link" |
| Facts table 20,253 / search index 19,466 / 0 quarantined | DECISIONS.md D8 | "facts table 20,253 orgs; search index 19,466", "0 quarantined" |

## Honesty guards applied
- No "trained model" claim (shipped path has none).
- No financial-figure claim (project refuses those by design).
- Quoted the served/final ingestion figures (D1, D4, D8, step0_profile.md), not superseded D0.
