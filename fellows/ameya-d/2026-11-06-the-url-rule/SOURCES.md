# SOURCES — The Rule That Dropped 84% of Real Sites (Donor-Assistant Ep. 2)

Primary (repo: donor-assistant):
- PANEL_NOTES.md — Cleaning row: naive URL rule dropped 84%, fixed keeps 98%; 0 quarantined; 19,466 searchable.
- DECISIONS.md — D3 (raw never edited), D7 (search corpus = full usable slice, 19,466 of 20,253, 0 quarantined), D8 (facts table vs search index), D9 (mission rules, 787 excluded, 68.5% ALL CAPS).
- reports/step0_profile.md — mission coverage 97.5% / 93.4% (line 34), boilerplate list incl. SEE SCHEDULE O / LOW INCOME HOUSING (line 42), near-duplicate missions 19.3% / 13.1% (line 125).
- contracts/cn_org.py — Pydantic data contract (validate + type + quarantine reason).

External:
- Charity Navigator Data API (Essentials plan) — the only data source (D4).

All figures are counts measured in the repo. No external numbers introduced.
