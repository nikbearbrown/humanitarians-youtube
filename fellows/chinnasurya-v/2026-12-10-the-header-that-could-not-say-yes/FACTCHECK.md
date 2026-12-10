# FACTCHECK — THE HEADER THAT COULD NOT SAY YES

Claims and sources are carried in the script's own appendix, reproduced here so
GATE F has them in the reel folder.

## APPENDIX — CLAIMS AND SOURCES

| # | Beat | Claim | Source |
|---|---|---|---|
| 1 | B02 | X-Frame-Options supports DENY and SAMEORIGIN and cannot express a list of permitted parents | RFC 7034; the ALLOW-FROM variant was never interoperably supported and is obsolete |
| 2 | B03 | A learning system frames an embedded tool cross-origin | LTI 1.3 launch presentation, `document_target: iframe` |
| 3 | B05 | CSP `frame-ancestors` accepts a source list | CSP Level 3, section on frame-ancestors |
| 4 | B06 | Where both are present, a browser supporting `frame-ancestors` ignores X-Frame-Options | CSP Level 3, the X-Frame-Options compatibility note |
| 5 | B06 | The permitted origins are configured per environment in our own tool | `next.config.js` builds the directive from `LTI_FRAME_ANCESTORS`, falling back to `'self'` |

**Scope, stated precisely.** This reel is not a claim that X-Frame-Options was
badly designed for its time. It solved the problem of its era. The argument is
that embedding changed the requirement, and a control with a fixed two-value
vocabulary cannot follow a requirement that grew a list.

**Invented values: none.** No real origin or hostname appears in any frame.

