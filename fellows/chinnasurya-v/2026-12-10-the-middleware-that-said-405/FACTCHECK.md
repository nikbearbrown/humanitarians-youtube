# FACTCHECK — THE MIDDLEWARE THAT SAID 405

Claims and sources are carried in the script's own appendix, reproduced here so
GATE F has them in the reel folder.

## APPENDIX — CLAIMS AND SOURCES

| # | Beat | Claim | Source |
|---|---|---|---|
| 1 | B01 | The launch arrives as a POST and returned 405 | `middleware.ts`, the comment recording the fault; `app/api/lti/login/route.ts` exports a POST handler |
| 2 | B02 | 405 indicates the responding resource does not allow the method | RFC 9110, section 15.5.6 |
| 3 | B04 | A redirect to the sign-in page is not a valid destination for the POST | The sign-in route serves GET |
| 4 | B05 | `/api/lti/*` and `/api/access/verify` bypass the authentication middleware | `middleware.ts`, the path check on those two prefixes |
| 5 | B05 | `/api/access/generate-token` deliberately stays behind authentication | Same file; the route calls `currentUser()` |

**Scope, stated precisely.** This is a configuration and ordering defect, not a
vulnerability. Nothing was exposed by it; the effect was that no launch
completed. The bypass added is narrow by design, and the reel states the one
path deliberately left behind authentication so the change is not read as
disabling it broadly.

**Invented values: none.** The paths and the status code are copied from the
code.

