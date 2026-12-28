# Weekly Hours: The Migration That Lost Its Index Names

**Project:** MEDAS 2.0 — live service database incident (index names lost in migration)
**Report Week:** Aug 31, 2026 - Sep 4, 2026
**Total Hours:** 22.5 hrs

---

## Weekly Hours Breakdown Aug 31, 2026 - Sep 4, 2026

| Category | Activity / Task Description | Hours |
|---|---|---:|
| **Meetings** | Monday General Meeting | 2.0 |
| **Meetings** | Thursday Aggregation & Audit Meeting | 2.0 |
| **Incident Investigation** | A fresh live-service instance failing to boot: tracing the `IndexOptionsConflict` (code 85) on `idx_users_username_lc` versus the existing `username_lc_1` | 3.0 |
| **Root Cause Analysis** | Finding that the migration script recreated indexes from `index_information()` without passing their names, so MongoDB assigned default names | 3.0 |
| **Index Comparison** | Comparing the target database's index names and keys with the names the app creates at startup | 2.0 |
| **Recovery Options** | Evaluating a redo with `mongodump`/`mongorestore` (not possible: the old database had been deactivated) | 1.5 |
| **Fix Implementation** | Writing the idempotent `safe_create_index` helper with a teammate, treating codes 85, 86, 13 and 67 as no-ops | 3.5 |
| **Fix Rollout** | Routing every collection's index setup through the helper | 2.0 |
| **Testing** | Verifying the service boots cleanly on fresh instances and on repeated startups | 2.0 |
| **Incident Write-up** | Writing up the incident and the migration lessons (dump/restore, compare index names, keep the source until verified) | 1.5 |
| **Total** | | **22.5** |
