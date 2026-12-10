# FACTCHECK — The Token That Verified Nothing

Every claim that appears on camera or is spoken, one row each.

| # | Beat | Claim | Verdict | Source |
|---|---|---|---|---|
| 1 | B01 | The textbook is a separate application and asks the Hub whether a reader has access | TRUE | `medhavi-hub/app/api/access/verify/route.ts`; the textbook's access helper calls it |
| 2 | B01 | A token accompanies that question and is the Hub's evidence the caller is genuine | TRUE | Same route reads the token before any access decision |
| 3 | B02 | The token is signed with a secret held only by the Hub | TRUE | `app/api/access/generate-token/route.ts` signs with `JWT_SECRET` |
| 4 | B02 | Anyone can read a token's contents; only the holder of the secret can produce a valid signature | TRUE | Property of HMAC-signed JWTs; RFC 7519 §3, RFC 7515 |
| 5 | B02 | The fields shown (`userId`, `textbookId`, `exp`) are the real field names | TRUE | The payload constructed in `generate-token/route.ts` |
| 6 | B03 | `jwt.verify` was called inside a `try` block | TRUE | `verify/route.ts`, current structure retains the try/catch |
| 7 | B03 | On failure the `catch` decoded the token payload from base64 and continued | TRUE | The removed fallback, recorded verbatim in the comment now standing in its place |
| 8 | B04 | The fallback was reached only when signature verification failed | TRUE | It sat in the `catch` of that call; a valid signature never entered it |
| 9 | B05 | A JWT payload is base64url-encoded, not encrypted, so it is readable and writable | TRUE | RFC 7519 §3 |
| 10 | B05 | A hand-crafted token naming any user would have been accepted on that path | TRUE | The fallback read `userId` out of the decoded payload with no integrity check |
| 11 | B06 | The fallback existed for tokens minted before the signing secret was configured | PARTLY EVIDENCED | The code comment states this purpose; the motive itself is not independently verifiable and the narration is hedged accordingly |
| 12 | B07 | A missing `JWT_SECRET` now returns 503 rather than falling back | TRUE | `verify/route.ts`, the `!JWT_SECRET` branch returns status 503 |
| 13 | B07 | Verification failure now returns a rejection with no alternative path | TRUE | Same file; the `catch` returns `Invalid token` |
| 14 | B07 | The issuing endpoint no longer mints unsigned tokens | TRUE | `generate-token/route.ts`; the base64 token type was removed and it 503s without a secret |

## Not claimed

- No claim that this path was discovered or exploited by anyone.
- No claim about production impact. The production Hub does not currently serve
  the LTI code at all.
- No claim that forging an HMAC signature is feasible. The weakness was that
  failing to produce one routed into a branch that did not check.

## Invented values

None. No token, payload, secret or identifier in any frame is real. Values are
drawn as generic placeholders in angle brackets (`<any user>`, `<any book>`).
