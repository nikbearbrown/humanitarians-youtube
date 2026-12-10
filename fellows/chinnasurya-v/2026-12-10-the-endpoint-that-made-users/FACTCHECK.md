# FACTCHECK — THE ENDPOINT THAT MADE USERS

Claims and sources are carried in the script's own appendix, reproduced here so
GATE F has them in the reel folder.

## APPENDIX — CLAIMS AND SOURCES

| # | Beat | Claim | Source |
|---|---|---|---|
| 1 | B02 | The route required no authentication | `app/api/test-canvas-auth/route.ts`, which performs no auth check before acting |
| 2 | B02 | It constructed LTI data and ran it through the real user sync | Same file; it calls the shared provisioning helper used by a genuine launch |
| 3 | B02 | A real identity-provider account results | Same path creates the user in Clerk |
| 4 | B03 | The issued token was returned in a URL query parameter | Same file, the redirect it builds |
| 5 | B06 | The route now returns 404 when running in production | Same file; both handlers return a 404 response when `NODE_ENV` is production |

**Scope, stated precisely.** No evidence suggests this route was discovered or
used by anyone outside the team, and the production Hub does not currently serve
the LTI code at all. The finding came from reading the route list during a
security review. The reel describes what the endpoint was capable of, not an
incident that occurred.

**Invented values: none.** No token, user identifier or hostname is drawn. The
query parameter in B03 is shown as a placeholder in angle brackets.

