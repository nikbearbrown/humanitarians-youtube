# FACTCHECK — rate-limiting-ux

Status: **GATE F — PASS.** This reel makes a real, substantive claim
about why rate limiting exists and how it should be communicated — this
gets a genuine accuracy pass, not just a "no real product named" check.

| # | Beat | Claim (as spoken) | Verdict | Source / derivation | Fix if needed |
|---|---|---|---|---|---|
| 1 | B01 | "Rate limiting is really just a cost-control measure. It caps how many requests can go through in a given stretch of time, to keep compute costs and server load from spiraling out of control." | ✓ PASS — accurate, standard industry practice | Accurate: rate limiting is a standard, widely-documented mechanism across API products (AI and otherwise) used to cap request throughput over a time window, primarily to bound compute cost and protect shared infrastructure from overload. Correctly scoped as a general mechanism, not tied to any specific product's actual published limit | — |
| 2 | B02 | "Done badly, that shows up as a vague error or a sudden, unexplained stall — users just assume the product is broken. Done well, it shows a clear reason and a real wait time, turning a limit into something people can actually understand." | ✓ PASS — a fair, well-supported UX contrast | Both halves are accurate characterizations of real, observable product behavior: an unexplained stall or generic error is a widely-recognized anti-pattern that erodes user trust (users can't distinguish "throttled" from "broken"), while surfacing a clear reason plus a concrete retry/wait time is a recognized, well-established UX pattern (e.g. HTTP 429 responses commonly carry a `Retry-After` value precisely so clients/users can communicate a real wait time) for making a rate limit legible rather than opaque | — |
| 3 | B03 | "A limit users understand feels like a rule. A limit they don't understand feels like a bug." | ✓ PASS — the reel's thesis, directly supported by rows 1-2 | A fair, accurate summary of the core design tradeoff described above — framing comprehensibility (not the existence of the limit itself) as what determines whether a cap reads as legitimate or broken | — |
| 4 | B04 | "Why Your AI Product Has a 'Please Wait, You're Being Throttled' Problem." | N/A — title restate | No new factual content | — |

## Open items blocking Gate F sign-off

None. The core claim (rate limiting exists to control cost/load, and its
legibility to the end user is a real, separate UX decision) is standard,
well-established practice, not an obscure or speculative claim. No
specific product, vendor, or real measured limit is cited anywhere in the
script or visuals — the "100 / min" and "try again in 0:30" figures shown
in B01/B02 are generic, illustrative, schematic numbers, never claimed as
a real benchmark.

## Terminology note (not a correction, for reference)

The script avoids technical infrastructure terms like "token bucket,"
"leaky bucket," or "429 status code," using plain-language glosses
("cap," "held back, queued," "a clear reason and a real wait time")
instead. This keeps the explanation accurate at the conceptual level a
general, AI-curious audience needs, without requiring familiarity with
HTTP semantics or rate-limiting algorithm internals.
