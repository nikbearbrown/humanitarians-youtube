# FACTCHECK — THREE LISTS, ONE QUESTION

Claims and sources are carried in the script's own appendix, reproduced here so
GATE F has them in the reel folder.

## APPENDIX — CLAIMS AND SOURCES

| # | Beat | Claim | Source |
|---|---|---|---|
| 1 | B01 | The launch carries a roles claim resolved against an allow list | `lib/lti-auth-bridge.ts`, `determineUserRole` |
| 2 | B02 | A second allow list exists for the other protocol path | `lib/lti-v1-oauth.ts`, `parseLTIRole` |
| 3 | B03 | A third exists in the user synchronisation path | `lib/lti-user-sync.ts`, `determineRole` |
| 4 | B04 | `administrator` resolves to instructor in two of them and to admin in the third | The sets in each of the three functions |
| 5 | B04 | `teacher` is accepted in two of them and absent from the third | Same |
| 6 | B06 | No file references the others | None of the three imports from the others; each defines its own set literal |

**Scope, stated precisely.** All three lists match on the exact final segment of
a role URN, so none of them is vulnerable to the substring problem covered in an
earlier reel. This is about duplication and drift, not about matching technique.
No privilege escalation was observed; the inconsistency is between two paths,
and the higher-privilege outcome occurs on the path with stronger authentication.

**Invented values: none.** Both identifiers shown are copied from the code.

