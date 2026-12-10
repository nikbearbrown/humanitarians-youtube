# WHO SIGNS FOR THE SCHOOL
### Why a student cannot give you permission to hold their records

Single-topic explainer. Research reel. Sources: the Family Educational Rights
and Privacy Act and its implementing regulations, and the review of the Canvas
LTI integration.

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
- Citations appear in mono, exactly as the regulation numbers them.
- No student name, institution name or hostname ever appears.

---

## SCENES

### B00 — INTRO · title card

> Hi, I am Surya. I built a tool that university students use, asked them to
> agree to terms, and learned that their agreement was not the one that mattered.

**Shot** — TITLE. "WHO SIGNS FOR THE SCHOOL" flush left; signal rule above;
mono subtitle `CONSENT THAT IS NOT YOURS TO GIVE`.

---

### B01 — THE ASSUMPTION

> Consumer software runs on a simple arrangement. You show terms, the user
> accepts, and the agreement is between you and them. It is so normal that you
> stop seeing it as a choice.

**Shot** — Three stacked mute rows: `YOU`, `THE USER`, `AN AGREEMENT`.

---

### B02 — WHERE IT STOPS WORKING

> Education records are different. The record of which course a student is in,
> what they were graded, what they studied, belongs to a relationship between
> the student and the institution. There is a federal rule in the United States
> about who the school may share that with, and the student clicking accept is
> not one of the ways.

**Shot** — Two rows: `THE STUDENT AGREED` in mute. Hard cut.
`NOT THE AGREEMENT THAT COUNTS` in signal.

---

### B03 — WHY NOT

> Because the obligation is the school's, not the student's. The law constrains
> what the institution may disclose. A student cannot release the institution
> from a duty the institution owes. You are not being handed data by the person
> it describes. You are being handed it by the school.

**Shot** — One mono row alone, paper: `THE DUTY IS THE SCHOOL'S`. Hard cut.
Below in signal: `ONLY THE SCHOOL CAN DISCHARGE IT`.

---

### B04 — THE DOOR THAT DOES EXIST

> There is a provision for exactly this situation. A school may share records
> with an outside party performing a service it would otherwise do itself, if
> that party is under the school's direct control over the use and maintenance
> of the records, and uses them only for the purpose they were shared for.

**Shot** — One mono citation in signal: `34 CFR 99.31(a)(1)`. Below, three mute
rows: `A SERVICE THE SCHOOL WOULD DO`, `UNDER THE SCHOOL'S CONTROL`,
`ONLY FOR THAT PURPOSE`.

---

### B05 — WHAT DIRECT CONTROL MEANS IN PRACTICE

> Direct control is not a feeling. It is a document. Something that states what
> you hold, how long, who else touches it, what happens when the school asks you
> to delete it, and what you will do if it leaks. That document is the
> agreement, and the signature on it is the institution's and yours, not the
> student's.

**Shot** — Five short mono rows in paper: `WHAT YOU HOLD`, `HOW LONG`,
`WHO ELSE`, `DELETION`, `BREACH`. Hard cut to one signal row:
`THAT IS THE AGREEMENT`.

---

### B06 — WHAT THIS MEANS FOR A SMALL TEAM

> Two consequences that genuinely change how you build. Every third party you
> add is a party the school has to be told about, so an integration is now a
> disclosure, not just a dependency. And the person who signs cannot be an
> engineer. It is whoever can bind the organisation, which on a small project is
> usually not the person who understands the system best.

**Shot** — Two rows in mute: `EVERY VENDOR IS A DISCLOSURE` and
`THE SIGNER IS NOT THE BUILDER`. The second hard cuts to signal.

---

### B07 — OUTRO

> If you are building anything a school will use, the work is not finished when
> it runs. It is finished when somebody who can sign for the institution has a
> document in front of them that is true. Write that document while you still
> remember what the system does.

**Shot** — Two rows: `IT RUNS` in mute, `THAT IS NOT DONE` in signal. Hard cut
to the title restated.

---

## APPENDIX — CLAIMS AND SOURCES

| # | Beat | Claim | Source |
|---|---|---|---|
| 1 | B02 | Education records are governed by FERPA, which constrains disclosure by the institution | 20 U.S.C. 1232g; 34 CFR Part 99 |
| 2 | B03 | The obligation rests on the institution, so student consent does not substitute | 34 CFR 99.30 sets out when consent applies; the school official provision is a separate route |
| 3 | B04 | A school may disclose to a contractor performing an institutional service under its direct control, for that purpose only | 34 CFR 99.31(a)(1) |
| 4 | B05 | The arrangement is evidenced by a written agreement covering use, retention, subprocessors, deletion and breach | Standard practice for the school official exception; the content list is what institutional reviews ask for |

**Scope, stated precisely.** This reel describes United States federal law and
is not legal advice. Other jurisdictions have different instruments, and an
institution may impose requirements stricter than the regulation. It also does
not claim any student data was improperly disclosed; the gap identified was a
missing written agreement, not a misuse.

**Invented values: none.** No institution, student or system is named. The only
literal value shown is the regulation citation.
