# THE MIDDLEWARE THAT SAID 405
### The launch that never reached the code written to handle it

Single-topic explainer. Source: `medhavi-hub/middleware.ts`,
`app/api/lti/login/route.ts`, `app/api/lti/callback/route.ts`.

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
without a second layout.

**Hard rules**

- Hard cuts only. No easing, no fades between states.
- `border-radius: 0`. Boxes drawn as four filled rectangles.
- No screenshots, no logos, no photography. Drawn frames only.
- Paths and status codes appear in mono, spelled exactly as the code spells them.
- No real hostname, token or identifier ever appears.

---

## SCENES

### B00 — INTRO · title card

> Hi, I am Surya. The integration was finished, every piece was correct, and no
> launch worked. This is what was in the way.

**Shot** — TITLE. "THE MIDDLEWARE THAT SAID 405" flush left; signal rule above;
mono subtitle `A REQUEST THAT NEVER ARRIVED`.

---

### B01 — THE SYMPTOM

> Canvas sends a POST to start a launch. What came back was 405, method not
> allowed. Which is a confusing answer, because the endpoint it was posting to
> was written to accept a POST and nothing else.

**Shot** — Two mono rows: `POST /api/lti/login` in paper. Hard cut.
`405 METHOD NOT ALLOWED` in signal.

---

### B02 — WHAT 405 ACTUALLY MEANS

> 405 does not mean something went wrong inside the handler. It means the thing
> that answered does not accept this method on this path. So the useful question
> was never why did my handler reject it. It was which code answered, because it
> clearly was not mine.

**Shot** — One mute row: `NOT A BUG IN THE HANDLER`. Hard cut. One signal row,
alone: `A DIFFERENT HANDLER ANSWERED`.

---

### B03 — WHAT SITS IN FRONT

> Every request to this application passes through middleware first. Ours
> enforces authentication. It runs before any route, it looks at who is asking,
> and if there is no session it sends them to sign in.

**Shot** — Three stacked rows: `REQUEST` in mute, `MIDDLEWARE` in signal,
`ROUTE` in mute. The middle row twice the height of the others.

---

### B04 — WHY THAT IS EXACTLY WRONG HERE

> Now put the launch through it. Canvas is not a signed-in user of our
> application. It is a university's server making a cross-origin POST on behalf
> of someone who has no account with us yet, because creating that account is
> what the launch is for. The middleware saw an unauthenticated request and
> redirected it. A redirect to a sign-in page is a GET-only destination. Canvas
> had sent a POST. 405.

**Shot** — Four rows appearing on hard cuts, each replacing the last:
`UNAUTHENTICATED`, `REDIRECT TO SIGN IN`, `GET ONLY`, `405` in signal.

---

### B05 — THE FIX, AND THE PART THAT NEEDED CARE

> The fix is to let the LTI paths through before the authentication check. The
> part that needed care was deciding exactly which paths. Not all of them. The
> launch routes, yes, because the whole point is that the caller has no session
> yet. The access verification endpoint too, because that is another server
> calling us. But the endpoint that issues a token must stay behind
> authentication, because it needs to know who the current user is.

**Shot** — Three mono rows, the first two in paper, the third in signal:
`/api/lti/* - THROUGH`, `/api/access/verify - THROUGH`,
`/api/access/generate-token - STAYS BEHIND`.

---

### B06 — WHAT MADE IT HARD TO SEE

> Every individual piece was right. The middleware correctly protected the
> application. The route correctly accepted a POST. The failure lived in the
> relationship between them, and nothing in either file mentions the other. The
> stack trace points at a handler that never ran.

**Shot** — Two rows in mute: `MIDDLEWARE - CORRECT` and `ROUTE - CORRECT`. Hard
cut to one signal row: `THE ORDER - WRONG`.

---

### B07 — OUTRO

> If something is answering before your code does, your code is not where the
> bug is. Authentication middleware is the usual culprit, because the one thing
> it is built to do is stop requests from strangers, and a launch is a stranger
> arriving on purpose. Go and look at what your middleware matches before you
> debug the handler.

**Shot** — Two rows: `THE HANDLER NEVER RAN` in mute, `LOOK FURTHER UP` in
signal. Hard cut to the title restated.

---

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
