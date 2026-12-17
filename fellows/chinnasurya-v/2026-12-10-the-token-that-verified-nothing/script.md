# THE TOKEN THAT VERIFIED NOTHING
### Why a fallback on a failed security check is the check being optional

Single-topic explainer. Source: `medhavi-hub/app/api/access/verify/route.ts`,
`app/api/access/generate-token/route.ts`, and the security and data handling
review of the Canvas LTI integration.

---

## ART DIRECTION

**Script-native brutalism.** Same system as the other reels in this series.

| Role | Value |
|---|---|
| ground | `#0A0A0A` |
| paper | `#F2F0EB` |
| signal | `#E8452C` |
| mute | `#6B6B6B` |

Four colours. Never a fifth.

**Type** — two families only. Display: one grotesk, weight 700+, tracking -2%.
Data/labels: one mono, 400/700.

**Layout** — single column, stacked. Every beat must read at 16:9 and at 9:16
without a second layout, so nothing is placed side by side and nothing is placed
by a fraction of the frame width.

**Hard rules**

- Hard cuts only. No easing, no fades between states.
- `border-radius: 0`. Boxes drawn as four filled rectangles.
- No screenshots, no logos, no photography. Drawn frames only.
- No real token, key or secret value ever appears. Token payloads are drawn as
  field names with generic values.
- Nothing key-shaped, credential-shaped or hostname-shaped ever appears.

---

## SCENES

### B00 — INTRO · title card

> Hi, I am Surya, and this video is about a security check that ran, failed, and
> then let the request through anyway.

**Shot** — TITLE. "THE TOKEN THAT VERIFIED NOTHING" flush left; signal rule
above; mono subtitle `A FALLBACK ON A FAILED CHECK`.

---

### B01 — WHAT THE TOKEN IS FOR

> A textbook is a separate application from the Hub. When a reader opens a
> chapter, the textbook does not decide whether they are allowed to see it. It
> asks the Hub. The thing it sends with that question is a token, and the token
> is the only reason the Hub believes the question is coming from someone real.

**Shot** — Three stacked mono rows: `TEXTBOOK`, `TOKEN`, `HUB`. The middle row
in signal. A single rule under each.

---

### B02 — WHAT A SIGNATURE IS FOR

> The token is signed. Signing means the Hub attaches a value that only the Hub
> can compute, because only the Hub holds the secret. Anyone can read the
> contents of the token. Only the Hub can produce a valid signature over them.
> So verification is not asking what the token says. It is asking who wrote it.

**Shot** — One mono block, paper on ground, field names only:
`userId`, `textbookId`, `exp`. Below it, a separate full-width row in signal:
`SIGNATURE`. The fields sit in mute; the signature row is the only coloured
element.

---

### B03 — THE LINE THAT UNDID IT

> The code called verify inside a try block. That is correct. What was wrong was
> the catch. When verification threw, the code caught the error, took the middle
> section of the token, decoded it from base64, and carried on using whatever it
> found there.

**Shot** — Two stacked rows. Top, in mute: `VERIFY`. Hard cut. Below it, in
signal: `FAILED`. Hard cut. Below that, in paper: `DECODE IT ANYWAY`.

---

### B04 — WHEN THE FALLBACK RUNS

> Read the order of events, because the order is the whole problem. The fallback
> does not run when the signature is missing. It runs when the signature is
> wrong. It is reached by exactly the tokens the check was written to stop.

**Shot** — Three full-width rows, each appearing on a hard cut.
`VALID SIGNATURE - VERIFIED` in mute.
`NO TOKEN - REJECTED` in mute.
`BAD SIGNATURE - DECODED AND ACCEPTED` in signal.

---

### B05 — WHAT THAT MEANS IN PRACTICE

> The middle section of a token is not protected. It is readable, and it is
> writable. Anyone could write a token naming any user and any textbook, sign it
> with nothing at all, and the Hub would read the name out of it and grant
> access. There was no exploit to find. The door opened if you knocked wrongly.

**Shot** — One mono block in paper, field names with generic values:
`userId: <any user>`, `textbookId: <any book>`. A single signal row beneath:
`SIGNATURE: NONE`. Hard cut to a full-frame signal word: `ACCEPTED`.

---

### B06 — WHY IT WAS THERE

> It was not written as a backdoor. It was written as a kindness. There was a
> period before the signing secret was configured, when tokens went out
> unsigned, and the fallback existed so those older tokens would keep working.
> A temporary accommodation that nobody removed becomes the way the system
> works.

**Shot** — Two rows in mute: `WRITTEN FOR OLD TOKENS` and
`KEPT FOR EVERY TOKEN`. The second row hard cuts to signal.

---

### B07 — THE FIX

> The fix was deletion. There are now two outcomes and no third one. If the
> signing secret is not configured, the endpoint refuses to answer at all and
> returns a five oh three, because a service that cannot verify should not be
> guessing. If verification fails, the request is rejected. The issuing side was
> changed the same way, so there is no longer any path that mints an unsigned
> token.

**Shot** — Three full-width rows, hard cuts between.
`NO SECRET - 503` in paper.
`BAD SIGNATURE - REJECTED` in paper.
`NO THIRD PATH` in signal, alone in frame.

---

### B08 — OUTRO

> The lesson generalises past this one endpoint. A fallback that triggers when a
> security check fails is not a fallback. It is the check being optional. If you
> have a catch block around a verification call, read what is inside it, because
> that is the code that runs for exactly the inputs you were worried about.

**Shot** — Two full-width rows: `A FALLBACK ON A FAILED CHECK` in mute, and
`IS THE CHECK BEING OPTIONAL` in signal. Hard cut to the title restated.

---

## APPENDIX — CLAIMS AND SOURCES

| # | Beat | Claim | Source |
|---|---|---|---|
| 1 | B01 | The textbook application asks the Hub whether a reader has access, carrying a token | `app/api/access/verify/route.ts`; the textbook's access helper |
| 2 | B02 | The token is signed with a secret held only by the Hub | `app/api/access/generate-token/route.ts` signs with `JWT_SECRET` |
| 3 | B03 | Verification failure was caught and the payload base64-decoded instead | The removed fallback, recorded in the comment now standing in its place in `app/api/access/verify/route.ts` |
| 4 | B04 | The fallback was reached only when signature verification failed | Same. It sat in the `catch` of the `jwt.verify` call |
| 5 | B05 | A JWT payload is base64-encoded, not encrypted, so it is readable and writable | RFC 7519, section 3 |
| 6 | B07 | A missing secret now returns 503 rather than falling back | `app/api/access/verify/route.ts`, the `!JWT_SECRET` branch |
| 7 | B07 | Verification failure now returns a rejection with no alternative path | Same file, the `catch` branch returns `Invalid token` |
| 8 | B07 | The issuing endpoint no longer mints unsigned tokens | `app/api/access/generate-token/route.ts`; the base64 token type was removed |

**Threat model, stated precisely.** This is not a reel about forging a signature,
which is computationally hard and was never the weakness. The weakness was that
producing an invalid signature, including producing none at all, routed the
request into a branch that did not check signatures. The reel does not claim the
path was exploited in production. It was found by reading the code during a
security review and removed before any institutional launch.

**Invented values: none.** No token, payload or secret shown in any frame is
real. Field names are the real field names; every value is drawn as a generic
placeholder in angle brackets.
