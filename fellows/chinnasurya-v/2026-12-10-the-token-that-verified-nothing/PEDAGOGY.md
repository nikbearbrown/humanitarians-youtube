# PEDAGOGY — The Token That Verified Nothing

## The one idea

A fallback that runs when a security check fails is not a fallback. It is the
check being optional.

Everything else in the reel exists to make that sentence land with a concrete
example the viewer can picture: a `catch` block around a signature verification
that decoded the token anyway.

## Beat by beat — what the viewer can say afterwards

| Beat | After watching, the viewer can say |
|---|---|
| B00 | This is about a check that ran, failed, and let the request through |
| B01 | The textbook does not decide access; it asks the Hub, and the token is the evidence |
| B02 | Verification asks who wrote this, not what it says |
| B03 | The verify call was correct; the catch block was the defect |
| B04 | The fallback was reached by exactly the tokens the check existed to stop |
| B05 | A JWT payload is readable and writable, so a forged one named any user |
| B06 | It was written as a migration kindness for pre-secret tokens, and outlived its reason |
| B07 | The fix was deletion: 503 without a secret, rejection on failure, no third path |
| B08 | If there is a catch around a verification call, read what is inside it |

## Register check

Engineer to engineer. No alarm, no breach language, no "hackers". The reel says
plainly that nothing was exploited and that the path was found by reading code.
The villain is a reasonable decision that outlived its reason, which is the
honest shape of this class of defect and the reason it generalises.

The one place register could slip is B04 and B05, where the sequence is
deliberately stark. It stays factual: the frames state what the code did, not
what an attacker did.

## Honesty check — every on-camera claim

| Claim shown | Source |
|---|---|
| The textbook asks the Hub, carrying a token | `app/api/access/verify/route.ts` |
| The token is signed with a secret only the Hub holds | `app/api/access/generate-token/route.ts` |
| Verification failure was caught and the payload decoded | The removed fallback, recorded in the comment now in its place |
| The fallback was reached only on verification failure | It sat in the `catch` of the `jwt.verify` call |
| A JWT payload is encoded, not encrypted | RFC 7519 §3 |
| Missing secret now returns 503 | `verify/route.ts`, the `!JWT_SECRET` branch |
| Verification failure now rejects with no alternative | Same file, `catch` returns `Invalid token` |
| The issuing endpoint no longer mints unsigned tokens | `generate-token/route.ts` |

No token, payload or secret value appears in any frame. Every value is drawn as
a generic placeholder in angle brackets.

## The weakest beat

**B06.** It asks the viewer to accept a motive for code written in the past,
and motive is the one thing the repository cannot evidence. The narration is
hedged accordingly: it says the fallback existed for tokens minted before the
secret was configured, which the code supports, and does not claim to know what
anyone was thinking. If a beat gets cut for the vertical, this is the candidate.

The second weakest is B01, which spends 22 seconds on setup before the reel has
shown anything wrong. It earns its place because the defect is meaningless
without knowing what the token is for, but it is the slowest stretch.

## Verdict

VERDICT: PENDING — human signature required
