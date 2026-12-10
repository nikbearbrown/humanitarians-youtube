# FACTCHECK — A SESSION IS NOT AN AUDIT LOG

Claims and sources are carried in the script's own appendix, reproduced here so
GATE F has them in the reel folder.

## APPENDIX — CLAIMS AND SOURCES

| # | Beat | Claim | Source |
|---|---|---|---|
| 1 | B01 | A row is written per launch holding message type, roles, status, error and timestamp | `db-migrations/02_lti_multi_tenant_schema.sql`, the `lti_launch_sessions` table definition |
| 2 | B02 | The row's `expires_at` defaults to one hour after creation | Same table: `expires_at TIMESTAMP WITH TIME ZONE DEFAULT NOW() + (interval '1 hour')` |
| 3 | B02 | A cleanup routine deletes rows past their expiry | Same migration: `cleanup_lti_expired_data()` runs `DELETE FROM lti_launch_sessions WHERE expires_at < NOW()` |
| 4 | B05 | The row is linked to the user record with a cascading delete | Same table: `user_link_id UUID REFERENCES lti_user_links(id) ON DELETE CASCADE` |
| 5 | B05 | Nothing reads the row back during authorization, so it is write-only in practice | `getLaunchSessionById` in `lib/lti-database.ts` has no callers |

**Scope, stated precisely.** This is not a reel about a breach, and no incident
occurred that needed this log. It is about a category error found while
re-reading my own security document: I had described this table as an audit
record, and the schema does not support that description. The reel argues about
what the word should mean, not about an exploit.

**Invented values: none.** Every column name shown is copied from the migration.
No row contents are drawn.

