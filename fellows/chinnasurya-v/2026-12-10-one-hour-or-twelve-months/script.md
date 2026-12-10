# ONE HOUR OR TWELVE MONTHS
### A retention period with three different answers, and none of them running

Single-topic explainer. Source: `medhavi-hub/db-migrations/02_lti_multi_tenant_schema.sql`,
`app/privacy/page.tsx`, and the security and data handling review of the Canvas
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
without a second layout, so nothing is placed side by side and nothing is placed
by a fraction of the frame width.

**Hard rules**

- Hard cuts only. No easing, no fades between states.
- `border-radius: 0`. Boxes drawn as four filled rectangles.
- No screenshots, no logos, no photography. Drawn frames only.
- Durations appear in mono, exactly as the source states them.
- No student name, identifier or hostname ever appears, real or invented.

---

## SCENES

### B00 — INTRO · title card

> Hi, I am Surya. I asked my own system one question, how long do we keep launch
> records, and got three different answers.

**Shot** — TITLE. "ONE HOUR OR TWELVE MONTHS" flush left; signal rule above;
mono subtitle `ONE QUESTION, THREE ANSWERS`.

---

### B01 — THE QUESTION

> This is the first question a university asks about any record you hold on
> their students. Not how it is encrypted, not who can read it. How long do you
> keep it. It should have exactly one answer, and you should be able to point at
> the thing that enforces it.

**Shot** — One full-width line in paper, mono:
`HOW LONG DO YOU KEEP IT`. Held alone.

---

### B02 — THE FIRST ANSWER

> The schema says one hour. The launch row carries an expires at column set to
> one hour after it is written.

**Shot** — Mono row in signal: `SCHEMA - 1 HOUR`. Below, in mute:
`expires_at DEFAULT NOW() + 1 HOUR`.

---

### B03 — THE SECOND ANSWER

> The published privacy page says twelve months. It is a public commitment, in
> the open, where a university can read it. It lists LTI launch audit records
> and gives a figure.

**Shot** — Mono row in signal: `PRIVACY PAGE - 12 MONTHS`. Below, in mute:
`PUBLISHED. PUBLIC. A PROMISE.`

---

### B04 — THE THIRD ANSWER

> Then I looked for the thing that actually does the deleting. There is a
> cleanup routine written for it. The line that schedules it to run is commented
> out. So the third answer is that nothing enforces either number.

**Shot** — Mono row in signal: `ENFORCEMENT - NONE`. Hard cut. Below, in mute:
`THE SCHEDULE LINE IS A COMMENT`.

---

### B05 — WHY THREE IS WORSE THAN A BAD ONE

> One wrong number is a mistake you can fix. Three numbers is a different
> problem, because it means nobody has a single place to look. The engineer
> trusts the schema. The reviewer reads the privacy page. The database does
> neither. Each of them is being accurate about a different thing.

**Shot** — Three stacked mono rows, all visible together for the first time:
`1 HOUR` in mute, `12 MONTHS` in mute, `NEITHER` in signal.

---

### B06 — WHICH ONE IS THE DANGEROUS ONE

> The privacy page is the one that matters most, and it is the one nobody checks,
> because it does not break a build and no test covers it. It is also the only
> one that is a promise to someone else. The schema is an implementation detail.
> That sentence is a commitment.

**Shot** — Two rows: `AN IMPLEMENTATION DETAIL` in mute, hard cut,
`A COMMITMENT` in signal.

---

### B07 — WHAT FIXING IT ACTUALLY MEANS

> Fixing it is not picking a number. It is deciding what this record is for,
> which decides the number, then making one place enforce it and the other
> places describe it. The published figure stops being a separate claim and
> becomes a description of what the system already does.

**Shot** — Three rows on hard cuts: `DECIDE WHAT IT IS FOR` in paper,
`ENFORCE IT IN ONE PLACE` in paper, `DESCRIBE IT EVERYWHERE ELSE` in signal.

---

### B08 — OUTRO

> Go and find a retention figure on your own privacy page. Then go and find the
> code that enforces it. The gap between those two is not a documentation
> problem. It is the only part of your data handling that anybody outside your
> team can actually read.

**Shot** — Two rows: `THE PAGE SAYS` in mute, `THE CODE DOES` in signal. Hard
cut to the title restated.

---

## APPENDIX — CLAIMS AND SOURCES

| # | Beat | Claim | Source |
|---|---|---|---|
| 1 | B02 | The launch row expires one hour after it is written | `db-migrations/02_lti_multi_tenant_schema.sql`: `expires_at TIMESTAMP WITH TIME ZONE DEFAULT NOW() + (interval '1 hour')` |
| 2 | B03 | The published privacy page states twelve months for LTI launch audit records | `app/privacy/page.tsx`, the data retention list |
| 3 | B04 | A cleanup function exists for expired launch rows | Same migration: `cleanup_lti_expired_data()` |
| 4 | B04 | The line scheduling that function to run is commented out | Same migration: the `cron.schedule('cleanup-lti-data', ...)` call is commented, noted as requiring pg_cron in production |
| 5 | B06 | The privacy page figure is the only one of the three visible outside the team | It is served publicly at `/privacy` |

**Scope, stated precisely.** No student data was exposed by this and no
retention period was breached, because without enforcement the practical outcome
is that rows persist rather than disappear early. The finding is a consistency
failure, caught by re-reading my own security document against the code rather
than by an incident. The reel does not claim the privacy page was knowingly
inaccurate.

**Invented values: none.** The two durations are copied from the schema and the
privacy page. No row contents are drawn.
