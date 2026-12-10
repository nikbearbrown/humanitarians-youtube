# A SESSION IS NOT AN AUDIT LOG
### What a record has to survive before it counts as evidence

Single-topic explainer. Research reel. Sources: `medhavi-hub/db-migrations/02_lti_multi_tenant_schema.sql`,
`lib/lti-database.ts`, and the security and data handling review of the Canvas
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
- Column and table names appear in mono, spelled exactly as the schema spells them.
- No student name, identifier or hostname ever appears, real or invented.

---

## SCENES

### B00 — INTRO · title card

> Hi, I am Surya, and this video is about a table I called an audit log for two
> months, which was not one.

**Shot** — TITLE. "A SESSION IS NOT AN AUDIT LOG" flush left; signal rule above;
mono subtitle `WHAT A RECORD HAS TO SURVIVE`.

---

### B01 — THE TABLE

> Every time a university launches our tool, we write a row. It holds what kind
> of launch it was, which roles came with it, whether it succeeded, and if it
> failed, why. That is a genuinely useful record. The question is what kind of
> record it is.

**Shot** — Five mono rows stacked, in mute:
`lti_message_type`, `lti_roles`, `launch_status`, `error_message`, `created_at`.

---

### B02 — THE COLUMN THAT DECIDES IT

> There is one more column. Expires at. It is set to one hour after the row is
> written, and a cleanup routine deletes everything past its expiry. So the row
> exists for an hour. Not because anybody decided an hour was the right
> retention period, but because that is how long a launch session needs to live.

**Shot** — One mono row alone in frame, in signal: `expires_at`. Hard cut.
Below it in paper: `NOW() + 1 HOUR`.

---

### B03 — WHAT A SESSION IS FOR

> That is the correct lifetime for a session. A session is scaffolding. It
> exists while something is in progress and it is supposed to disappear
> afterwards. Keeping sessions forever is its own kind of mistake.

**Shot** — Two rows in mute: `A SESSION STARTS` and `A SESSION ENDS`. Hard cut
to a single paper row: `THAT IS CORRECT BEHAVIOUR`.

---

### B04 — WHAT AN AUDIT RECORD IS FOR

> An audit record is the opposite thing. You write it precisely because you
> expect to need it later, when something has gone wrong and nobody remembers
> what happened. Which means it has to outlive the event, and it has to still be
> there on the day you finally go looking.

**Shot** — Three full-width rows, hard cuts: `SOMETHING GOES WRONG` in mute,
`MONTHS LATER` in mute, `YOU GO LOOKING` in signal.

---

### B05 — THE TEST

> So here is a test you can apply to any table you have called an audit log.
> Does it outlive what it records. Can it be changed after it is written. And
> does it survive the deletion of the thing it is about. A session record fails
> the first. Ours also fails the third, because the row is linked to the user
> with a cascading delete, so removing an account erases that account's history
> along with it.

**Shot** — Three mono rows appearing on hard cuts, each with a signal mark
after it: `OUTLIVES THE EVENT`, `CANNOT BE REWRITTEN`,
`SURVIVES ITS SUBJECT`.

---

### B06 — WHY THAT LAST ONE MATTERS MOST

> Think about when you actually read an audit log. It is after an incident. And
> a very ordinary response to an incident is that the account involved gets
> removed. If removing the account removes the record, then the log is reliably
> empty at exactly the moment it was built for.

**Shot** — Two rows: `DELETE THE ACCOUNT` in paper, hard cut,
`DELETE THE EVIDENCE` in signal, alone in frame.

---

### B07 — THE HONEST FIX

> The fix is not a longer expiry. It is admitting these are two different
> records with two different jobs. The session row stays short-lived, because
> that is right. The audit record is written separately, holds less, keeps no
> identifying payload, does not cascade, and has a retention period somebody
> actually chose and can defend.

**Shot** — Two full-width rows, stacked, both held:
`SESSION - SHORT, LINKED, DISPOSABLE` in mute.
`AUDIT - LONG, UNLINKED, DELIBERATE` in signal.

---

### B08 — OUTRO

> Naming a table is a design decision disguised as a label. Calling something an
> audit log does not make it evidence. Go and look at the one in your own
> system, and ask what deletes it, and what happens to it when you delete the
> user it is about.

**Shot** — Two rows: `WHAT DELETES IT` in paper, `AND WHEN` in signal. Hard cut
to the title restated.

---

## APPENDIX — CLAIMS AND SOURCES

| # | Beat | Claim | Source |
|---|---|---|---|
| 1 | B01 | A row is written per launch holding message type, roles, status, error and timestamp | `db-migrations/02_lti_multi_tenant_schema.sql`, the `lti_launch_sessions` table definition |
| 2 | B02 | The row's `expires_at` defaults to one hour after creation | Same table: `expires_at TIMESTAMP WITH TIME ZONE DEFAULT NOW() + (interval '1 hour')` |
| 3 | B02 | A cleanup routine deletes rows past their expiry | Same migration: `cleanup_lti_expired_data()` runs `DELETE FROM lti_launch_sessions WHERE expires_at < NOW()` |
| 4 | B05 | The row is linked to the user record with a cascading delete | Same table: `user_link_id UUID REFERENCES lti_user_links(id) ON DELETE CASCADE` |
| 5 | B05 | Nothing reads the row back during authorization, so it is write-only in practice | `getLaunchSessionById` in `lib/lti-database.ts` has no callers |

**Scope, stated precisely.** This is not a reel about a breach, and no incident
occurred that needed this log. It is about a category error found while
re-reading my own security document: I had described this table as an audit
record, and the schema does not support that description. The reel argues about
what the word should mean, not about an exploit.

**Invented values: none.** Every column name shown is copied from the migration.
No row contents are drawn.
