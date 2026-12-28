# THE DOOR THAT RETIRES IN 2027
### A secret both sides hold, against a signature only one side can make

Single-topic explainer. Research reel. Sources: the 1EdTech LTI specifications,
Instructure's published LTI migration notice, and the LTI 1.1 code path in
`medhavi-hub`.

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
- No key material, no secret, no hostname ever appears, real or invented.
- Dates appear in mono, exactly as the published sources state them.

---

## SCENES

### B00 — INTRO · title card

> Hi, I am Surya, and this video is about two ways a university can prove who a
> student is, and why one of them has an end date.

**Shot** — TITLE. "THE DOOR THAT RETIRES IN 2027" flush left; signal rule above;
mono subtitle `LTI 1.1 AND LTI 1.3`.

---

### B01 — THE PROBLEM BOTH VERSIONS SOLVE

> A student clicks a link inside their university's learning system and lands in
> our textbook. Our side has to answer one question before showing anything: is
> this really the university speaking, and is this really who they say it is.
> Both versions of the standard answer that question. They answer it very
> differently.

**Shot** — Three stacked mono rows: `UNIVERSITY`, `CLAIM`, `TOOL`. The middle
row in signal.

---

### B02 — THE OLD ANSWER

> The old version, LTI one point one, uses a shared secret. The university and
> the tool both hold the same value. The university builds a message, computes a
> code over it using the secret, and sends both. The tool recomputes the code and
> compares. If they match, the message is accepted.

**Shot** — Two rows in paper, mono: `UNIVERSITY HOLDS THE SECRET` and
`TOOL HOLDS THE SAME SECRET`. Hard cut. A single full-width signal row:
`THE SAME VALUE, TWICE`.

---

### B03 — WHAT A SHARED SECRET CANNOT DO

> That works, and it is simple, and it has one property worth sitting with. If
> both sides can compute the code, then both sides can produce a valid message.
> The tool cannot prove to anyone, including itself, that the university wrote
> what it just received. It can only prove that somebody holding the secret
> wrote it. And the number of parties holding the secret is never one.

**Shot** — One mute row: `WHO COULD HAVE WRITTEN THIS`. Hard cut. Two rows in
paper: `THE UNIVERSITY` and `ANYONE WITH THE SECRET`. The second hard cuts to
signal.

---

### B04 — THE NEW ANSWER

> The new version, one point three, splits the secret in half. The university
> keeps a private key and publishes the matching public key. It signs the
> message with the private half. We verify with the public half. We can check
> the signature and we can never produce one. That asymmetry is the whole point.

**Shot** — Two rows, mono. `PRIVATE KEY - SIGNS` in signal.
`PUBLIC KEY - VERIFIES` in paper. Hard cut to a single mute row:
`WE CAN CHECK. WE CAN NEVER WRITE.`

---

### B05 — WHY THAT CHANGES WHAT YOU CAN SAY

> This is not a small upgrade. Under the old scheme, a tool that is breached
> hands the attacker a credential that works in the other direction too. Under
> the new one, everything the tool holds is already public. There is nothing on
> our side worth stealing to impersonate the university.

**Shot** — Two full-width rows. `BREACH THE TOOL, FORGE THE PLATFORM` in signal.
Hard cut. `NOTHING ON OUR SIDE TO STEAL` in paper.

---

### B06 — THE DATES

> This is not an opinion about which is nicer. The old specification was
> deprecated by the standards body in 2019. Instructure, who make Canvas, have
> published the end of it: new one point one applications stop being installable
> ahead of removal, and full deprecation of the one point one and two point zero
> specifications happens in December 2027.

**Shot** — Three mono rows on hard cuts, each alone before the next appears:
`2019 - SPEC DEPRECATED` in mute.
`NEW INSTALLS BLOCKED` in mute.
`DECEMBER 2027 - REMOVED` in signal, held longest.

---

### B07 — THE DOOR NOBODY CLOSED

> Here is the part that applies to almost every tool built in that era, ours
> included. When a tool moved to one point three, it usually did not remove one
> point one. The old endpoint stayed, because something somewhere might still
> use it. So there are two doors. One has been hardened, tested and reviewed.
> The other has not been opened in years, and has not been looked at either.

**Shot** — Two full-width rows. `DOOR ONE - HARDENED, TESTED` in paper.
Hard cut. `DOOR TWO - STILL OPEN` in signal, alone in frame.

---

### B08 — OUTRO

> A retirement date is a gift, because it turns a judgement call into a
> deadline. The question is not whether the old door should close. It is whether
> you close it deliberately, now, while you can test what breaks, or whether it
> closes under you in December 2027. Go and look at what your own tool still
> accepts.

**Shot** — Two rows: `CLOSE IT DELIBERATELY` in paper, `OR HAVE IT CLOSED FOR
YOU` in signal. Hard cut to the title restated.

---

## APPENDIX — CLAIMS AND SOURCES

| # | Beat | Claim | Source |
|---|---|---|---|
| 1 | B02 | LTI 1.1 authenticates a launch with an OAuth 1.0a signature computed from a shared consumer secret | 1EdTech LTI 1.1 specification; `lib/lti-v1-oauth.ts` validates exactly this |
| 2 | B03 | A shared secret proves possession, not origin, because both parties can compute a valid code | Property of symmetric message authentication; RFC 2104 |
| 3 | B04 | LTI 1.3 signs the `id_token` with the platform's private key and the tool verifies against the published JWKS | 1EdTech LTI 1.3 / LTI Advantage; `lib/lti-validation.ts` verifies against the registered `jwks_url` with the algorithm pinned to RS256 |
| 4 | B06 | 1EdTech deprecated the LTI 1.1 and 2.0 specifications in 2019 | Instructure's LTI migration notice, which cites the 2019 deprecation |
| 5 | B06 | Instructure will block installation of new LTI 1.1 and 2.0 applications ahead of removal, and provide a flag to disable legacy calls | Instructure's LTI migration notice |
| 6 | B06 | Full deprecation of the LTI 1.1 and 2.0 specifications in Canvas occurs December 2027 | Instructure's LTI migration notice |
| 7 | B07 | Our own tool retains a live LTI 1.1 launch endpoint beside the 1.3 path | `app/api/lti/v1/launch/route.ts`, which has no feature flag and provisions users through the same path |

**Scope, stated precisely.** This reel does not claim LTI 1.1 is broken, that an
attack on it was observed, or that any specific institution is at risk. Symmetric
authentication is sound when the secret stays secret. The argument is about what
each scheme can and cannot prove, and about a published retirement date that
makes the choice moot.

**Invented values: none.** No key, secret, token or hostname appears in any
frame. The only literal values shown are the three dates, each taken from the
published source cited above.
