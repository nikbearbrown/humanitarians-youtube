# THIRTY DAYS
### The copy of a student's question that you cannot delete

Single-topic explainer. Research reel. Sources: OpenAI's published API data
usage and retention policy, the FERPA school official provision, and the tutor
call path in the Medhavy textbook application.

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
- No student question, name or identifier ever appears, real or invented.
- No vendor logo. Third parties are named in mono text only.

---

## SCENES

### B00 — INTRO · title card

> Hi, I am Surya. A student asks our tutor a question. This video is about where
> that question goes, and the one copy of it you cannot delete.

**Shot** — TITLE. "THIRTY DAYS" flush left; signal rule above; mono subtitle
`WHERE A QUESTION ACTUALLY GOES`.

---

### B01 — WHAT PEOPLE THINK HAPPENS

> The reasonable assumption is that the question goes to our server, our server
> answers it, and the question lives in our database until somebody deletes it.
> Two of those three are true.

**Shot** — Three stacked mono rows in mute: `STUDENT`, `OUR SERVER`,
`OUR DATABASE`.

---

### B02 — WHAT ACTUALLY HAPPENS

> Our server does not write the answer. It packages the question up, together
> with the passages it retrieved from the textbook and the conversation so far,
> and sends all of it to a model provider over the internet. The answer comes
> back and we stream it to the reader. The question left our infrastructure
> before anything was answered.

**Shot** — Four rows, the fourth appearing on a hard cut in signal:
`STUDENT`, `OUR SERVER`, `OUR DATABASE`, `AND A THIRD PARTY`.

---

### B03 — THE TWO POLICIES PEOPLE CONFUSE

> There are two separate promises here and almost everyone merges them. The
> first is about training: data sent through the API is not used to train the
> models. That one is true and it is the one everybody knows. The second is
> about retention, and it is a different sentence.

**Shot** — Two mono rows in paper: `NOT USED FOR TRAINING` and
`NOT THE SAME AS NOT KEPT`. The second hard cuts to signal.

---

### B04 — THE RETENTION SENTENCE

> Inputs and outputs are retained for up to thirty days for abuse monitoring,
> then deleted. That is the default. It is not a loophole, it is published
> policy, and it exists for a defensible reason, which is catching misuse.

**Shot** — One mono figure alone in frame, signal: `30`. Hard cut. Below, in
paper: `DAYS. INPUTS AND OUTPUTS. THEN DELETED.`

---

### B05 — WHY THAT IS THE INTERESTING NUMBER

> Now put a deletion request against it. A student asks us to remove their data.
> We can clear our database. We can delete their analytics record. We cannot
> reach that copy, and there is no API to ask for it early. For up to thirty
> days, the honest answer to have you deleted everything is almost.

**Shot** — Three rows on hard cuts: `OUR DATABASE - DELETED` in mute,
`ANALYTICS - DELETED` in mute, `THE THIRD PARTY - WAIT` in signal.

---

### B06 — WHY A UNIVERSITY CARES

> Under the rule that lets a university share student records with a contractor
> at all, that contractor is acting for the school and stays under its control.
> Which means the school is entitled to know every party holding the records and
> for how long. A copy you cannot describe is a copy you cannot be approved for.

**Shot** — Two rows in mute: `WHO HOLDS IT` and `FOR HOW LONG`. Hard cut to one
signal row: `BOTH, OR NO APPROVAL`.

---

### B07 — WHAT CAN ACTUALLY BE DONE

> Three things, in order of honesty. Send less, so the thing retained is a
> question and retrieved textbook text and not an identity. Write the thirty
> days down in your own documentation instead of leaving it to be discovered.
> And request a zero retention arrangement from the provider, which removes the
> copy entirely for eligible endpoints, and which has to be asked for by
> whoever owns the account.

**Shot** — Three mono rows, stacked, all held: `SEND LESS` in paper,
`WRITE IT DOWN` in paper, `ASK FOR ZERO RETENTION` in signal.

---

### B08 — OUTRO

> Every AI feature you add is a new party holding your users' words. Not a
> reason to avoid them. A reason to be able to name them, say how long, and know
> which of those numbers you can change. Go and find out what your provider's
> default actually is.

**Shot** — Two rows: `NOT USED FOR TRAINING` in mute, `IS NOT NOT KEPT` in
signal. Hard cut to the title restated.

---

## APPENDIX — CLAIMS AND SOURCES

| # | Beat | Claim | Source |
|---|---|---|---|
| 1 | B02 | The question, retrieved passages and prior turns are sent to a third-party model provider | The tutor orchestrator in the textbook application builds the message list and calls the provider's chat completions endpoint |
| 2 | B03 | API data is not used to train the models by default | OpenAI's published API data usage policy |
| 3 | B04 | API inputs and outputs are retained up to 30 days for abuse monitoring, then deleted | OpenAI's published enterprise privacy and retention policy |
| 4 | B05 | There is no self-serve mechanism to delete that copy early | Same policy; deletion of the abuse-monitoring copy is not exposed to API callers |
| 5 | B06 | A school may share records with a contractor acting as a school official under its direct control | FERPA, 34 CFR 99.31(a)(1) |
| 6 | B07 | Zero data retention is available on request for eligible endpoints | OpenAI's published retention controls |
| 7 | B07 | Our own calls do not attach an end-user identifier to the request | The orchestrator sets no `user` field on the call |

**Scope, stated precisely.** This is not a claim that the provider mishandles
data, and the thirty-day window is published, bounded and purposeful. It is also
not unique to one vendor; most major providers retain for abuse monitoring by
default. The point is that a retention window you did not choose is still a
retention window you must disclose.

**Invented values: none.** No question, answer or identifier is drawn. The only
literal figure shown is the thirty days, taken from the published policy.
