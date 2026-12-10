# THE HEADER THAT COULD NOT SAY YES
### A rule that can say nobody, or only me, and never these two

Single-topic explainer. Research reel. Sources: the X-Frame-Options and Content
Security Policy specifications, and `medhavi-hub/next.config.js`.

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
- Header names and directives appear in mono, spelled exactly as specified.
- No real hostname ever appears. Origins are drawn as generic placeholders.

---

## SCENES

### B00 — INTRO · title card

> Hi, I am Surya, and this video is about a security header that did its job
> perfectly and broke the product anyway.

**Shot** — TITLE. "THE HEADER THAT COULD NOT SAY YES" flush left; signal rule
above; mono subtitle `X-FRAME-OPTIONS AND WHAT REPLACED IT`.

---

### B01 — THE ATTACK IT WAS BUILT FOR

> Put someone's banking page in an invisible frame, lay your own page over it,
> and let them click what they think is your button. They are really clicking
> theirs. That is clickjacking, and the defence was a header that let a site say
> do not put me in a frame.

**Shot** — Two rectangles in mute, exactly overlapping, offset by two pixels.
Hard cut. One signal row: `THE CLICK LANDS SOMEWHERE ELSE`.

---

### B02 — WHAT IT CAN SAY

> The header has two useful settings, and that is the whole vocabulary. Deny
> means nobody may frame this page. Same origin means only pages from this same
> site may. There is no third option that means these specific other sites may.

**Shot** — Two mono rows in paper: `DENY` and `SAMEORIGIN`. Hard cut. A third
row in signal, struck through: `ALLOW THESE TWO`.

---

### B03 — WHY THAT BECAME A PROBLEM

> Then a whole category of software stopped being a destination and became
> something you embed. A learning system puts a textbook tool inside a course
> page. That tool is on a different origin by definition. The university must be
> allowed to frame it, and nobody else should be.

**Shot** — Three stacked rows: `UNIVERSITY PAGE` in mute, `OUR TOOL INSIDE IT`
in paper, `DIFFERENT ORIGINS` in signal.

---

### B04 — THE EXACT SHAPE OF THE FAILURE

> Deny blocks the university too. Same origin blocks them as well, because they
> are not the same origin. The header has no setting that expresses what you
> actually want. Sending it at all makes embedding impossible, and sending
> nothing makes you vulnerable to the original attack.

**Shot** — Two mono rows, each with a signal mark: `DENY - BLOCKS THEM TOO` and
`SAMEORIGIN - BLOCKS THEM TOO`. Hard cut to a single paper row:
`THE RIGHT ANSWER IS NOT IN THE VOCABULARY`.

---

### B05 — WHAT REPLACED IT

> Content Security Policy has a directive called frame ancestors, and it takes a
> list. Which is the whole difference. You name the origins permitted to frame
> you and everything else is refused. The question changed from may I be framed
> to who may frame me.

**Shot** — One mono line in paper: `frame-ancestors 'self' <origin> <origin>`.
Hard cut. Below, in signal: `A LIST. THAT IS THE WHOLE FIX.`

---

### B06 — THE PART THAT CATCHES PEOPLE

> Two things to know if you do this. Browsers that understand frame ancestors
> ignore the old header entirely, so leaving both set does not give you belt and
> braces, it gives you confusion. And the list has to be configurable per
> environment, because the origins that may frame your development instance are
> not the ones that may frame production.

**Shot** — Two rows in mute: `BOTH SET - THE OLD ONE IS IGNORED` and
`ONE LIST PER ENVIRONMENT`. The second hard cuts to signal.

---

### B07 — OUTRO

> A header that cannot express your requirement is not protecting you, it is
> choosing for you. If a security control only has settings that are wrong for
> your situation, the problem is the control, and there is usually a newer one
> that learned from it. Go and check whether yours is still sending both.

**Shot** — Two rows: `MAY I BE FRAMED` in mute, `WHO MAY FRAME ME` in signal.
Hard cut to the title restated.

---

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
