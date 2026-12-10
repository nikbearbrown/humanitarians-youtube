# FACTCHECK — ONE HOUR OR TWELVE MONTHS

Claims and sources are carried in the script's own appendix, reproduced here so
GATE F has them in the reel folder.

## APPENDIX — CLAIMS AND SOURCES

| # | Beat | Claim | Source |
|---|---|---|---|
| 1 | B02 | The launch row expires one hour after it is written | `db-migrations/02_lti_multi_tenant_schema.sql`: `expires_at TIMESTAMP WITH TIME ZONE DEFAULT NOW() + (interval '1 hour')` |
| 2 | B03 | The published privacy page states twelve months for LTI launch audit records | `app/privacy/page.tsx`, the data retention list |
| 3 | B04 | A cleanup function exists for expired launch rows | Same migration: `cleanup_lti_expired_data()` |
| 4 | B04 | The line scheduling that function to run is commented out | Same migration: the `cron.schedule('cleanup-lti-data', ...)` call is commented, noted as requiring pg_cron in production |
| 5 | B06 | The privacy page figure is the only one of the three visible outside the team | It is served publicly at `/privacy` |

**Scope, stated precisely.** No student data was exposed by this and no
retention period was breached, because without enforcement the practical outcome
is that rows persist rather than disappear early. The finding is a consistency
failure, caught by re-reading my own security document against the code rather
than by an incident. The reel does not claim the privacy page was knowingly
inaccurate.

**Invented values: none.** The two durations are copied from the schema and the
privacy page. No row contents are drawn.

