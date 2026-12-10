# FACTCHECK — NOBODY TESTS THE RESTORE

Claims and sources are carried in the script's own appendix, reproduced here so
GATE F has them in the reel folder.

## APPENDIX — CLAIMS AND SOURCES

| # | Beat | Claim | Source |
|---|---|---|---|
| 1 | B01 | Write-ahead log archiving is enabled, with a 120 second archive timeout and no recent archiver failures | Verified directly against the development database during the security review |
| 2 | B03 | Archiving and recovery are distinct; a healthy archiver does not demonstrate a working restore | PostgreSQL documentation on continuous archiving and point-in-time recovery |
| 3 | B04 | A point-in-time restore requires a base backup plus an unbroken WAL chain | Same |
| 4 | B05 | The project runs on the hosted provider's free plan, which includes no point-in-time recovery and no self-serve restore | The provider's published plan comparison |
| 5 | B06 | Recovery point and recovery time objectives are measured by performing a restore, not derived from settings | Standard practice; neither figure is implied by archiver configuration |

**Scope, stated precisely.** Nothing was lost, no outage occurred, and the
archiving described is genuinely running. The finding is that a claim in my own
security document was stronger than the evidence behind it. The reel criticises
a sentence I wrote, not the hosting provider, whose free plan does not promise
what I had assumed.

**Invented values: none.** The two settings shown are copied from the live
configuration. No plan price, hostname or credential appears.

