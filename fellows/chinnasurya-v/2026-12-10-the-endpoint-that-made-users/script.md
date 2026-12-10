# THE ENDPOINT THAT MADE USERS
### A test route that shipped, and what it would do for anyone who found it

Single-topic explainer. Source: `medhavi-hub/app/api/test-canvas-auth/route.ts`
and the security and data handling review of the Canvas LTI integration.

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
- The route path appears in mono, spelled exactly as the code spells it.
- No token, identifier or hostname ever appears, real or invented.

---

## SCENES

### B00 — INTRO · title card

> Hi, I am Surya, and this video is about the most dangerous kind of code there
> is, which is code written to help you test something.

**Shot** — TITLE. "THE ENDPOINT THAT MADE USERS" flush left; signal rule above;
mono subtitle `WHY IT EXISTED, AND WHY THAT IS THE PROBLEM`.

---

### B01 — THE PROBLEM IT SOLVED

> Testing a launch is slow. You need a running learning system, a registered
> tool, a course, an enrolled student, and a signed token. When you are
> debugging what happens after a launch, setting all that up every time is
> miserable. So you write a shortcut that pretends a launch happened.

**Shot** — Five mono rows in mute, stacked tight: `LMS`, `REGISTRATION`,
`COURSE`, `STUDENT`, `SIGNED TOKEN`. Hard cut, all replaced by one paper row:
`OR JUST PRETEND`.

---

### B02 — WHAT THE SHORTCUT DID

> It took no authentication. It made up launch data. It ran that made-up data
> through the real provisioning path, which created a real account in our
> identity provider. Then it issued a real access token and handed it back.

**Shot** — Four rows, each on a hard cut, the last in signal:
`NO AUTH`, `FAKE LAUNCH DATA`, `REAL ACCOUNT CREATED`, `REAL TOKEN RETURNED`.

---

### B03 — THE PART THAT MAKES IT WORSE

> The token came back in the address, as a query parameter. Which means it is
> not only in the response. It is in browser history, in any proxy log, in
> server access logs, and in the referrer sent to the next site the browser
> visits.

**Shot** — One mono row in paper: `?token=<...>`. Hard cut. Four mute rows
beneath it, appearing together: `HISTORY`, `PROXY LOGS`, `ACCESS LOGS`,
`REFERRER`.

---

### B04 — WHAT IT WOULD DO IN PRODUCTION

> Put that on a reachable server and it is not a test endpoint. It is an
> unauthenticated account factory. Anyone who finds the path can mint themselves
> an identity and a working token, without a university, without a launch,
> without being anybody.

**Shot** — One full-frame signal word: `ANYONE`. Hard cut to one paper row:
`NO LAUNCH. NO UNIVERSITY. NO ACCOUNT NEEDED.`

---

### B05 — WHY IT SURVIVED

> Nobody shipped it deliberately. It was written on a day when the launch did
> not work, it did its job, and then it stopped being noticed. It is not in any
> navigation. No test covers it. Nothing fails if it exists. Test code does not
> rot visibly; it just stays.

**Shot** — Three mute rows: `NOT LINKED`, `NOT TESTED`, `NOTHING FAILS`. Hard
cut to one signal row: `SO IT STAYED`.

---

### B06 — THE FIX, AND THE BETTER FIX

> The immediate fix is that the route returns a flat not found in production, so
> it exists only where it is meant to. The better fix, which is the one worth
> taking from this, is that an endpoint capable of creating an identity should
> never be reachable by its path alone, in any environment. If it needs to
> exist, it should require something only a developer on that machine has.

**Shot** — Two rows: `PRODUCTION - 404` in paper. Hard cut.
`BETTER - NEVER BY PATH ALONE` in signal.

---

### B07 — OUTRO

> Go and grep your own codebase for the word test in a route path. Not the test
> directory, the routes. Anything that was written to skip a slow step is, by
> construction, a way to skip that step.

**Shot** — Two rows: `WRITTEN TO SKIP A SLOW STEP` in mute, `IS A WAY TO SKIP
IT` in signal. Hard cut to the title restated.

---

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
