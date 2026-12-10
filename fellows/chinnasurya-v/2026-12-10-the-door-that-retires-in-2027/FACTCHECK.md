# FACTCHECK — THE DOOR THAT RETIRES IN 2027

Claims and sources are carried in the script's own appendix, reproduced here so
GATE F has them in the reel folder.

## APPENDIX — CLAIMS AND SOURCES

| # | Beat | Claim | Source |
|---|---|---|---|
| 1 | B02 | LTI 1.1 authenticates a launch with an OAuth 1.0a signature computed from a shared consumer secret | 1EdTech LTI 1.1 specification; `lib/lti-v1-oauth.ts` validates exactly this |
| 2 | B03 | A shared secret proves possession, not origin, because both parties can compute a valid code | Property of symmetric message authentication; RFC 2104 |
| 3 | B04 | LTI 1.3 signs the `id_token` with the platform's private key and the tool verifies against the published JWKS | 1EdTech LTI 1.3 / LTI Advantage; `lib/lti-validation.ts` verifies against the registered `jwks_url` with the algorithm pinned to RS256 |
| 4 | B06 | 1EdTech deprecated the LTI 1.1 and 2.0 specifications in 2019 | Instructure's LTI migration notice, which cites the 2019 deprecation |
| 5 | B06 | Instructure will block installation of new LTI 1.1 and 2.0 applications ahead of removal, and provide a flag to disable legacy calls | Instructure's LTI migration notice |
| 6 | B06 | Full deprecation of the LTI 1.1 and 2.0 specifications in Canvas occurs December 2027 | Instructure's LTI migration notice |
| 7 | B07 | Our own tool retains a live LTI 1.1 launch endpoint beside the 1.3 path | `app/api/lti/v1/launch/route.ts`, which has no feature flag and provisions users through the same path |

**Scope, stated precisely.** This reel does not claim LTI 1.1 is broken, that an
attack on it was observed, or that any specific institution is at risk. Symmetric
authentication is sound when the secret stays secret. The argument is about what
each scheme can and cannot prove, and about a published retirement date that
makes the choice moot.

**Invented values: none.** No key, secret, token or hostname appears in any
frame. The only literal values shown are the three dates, each taken from the
published source cited above.

