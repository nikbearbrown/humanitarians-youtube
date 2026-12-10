# NOBODY TESTS THE RESTORE
### A backup you have never restored is a belief, not a backup

Single-topic explainer. Research reel. Sources: PostgreSQL write-ahead log
archiving and point-in-time recovery, the hosted database plan the project runs
on, and the review of the Canvas LTI integration.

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
- Settings and durations appear in mono, exactly as the source states them.
- No vendor plan price, hostname or credential ever appears.

---

## SCENES

### B00 — INTRO · title card

> Hi, I am Surya. I wrote in a security document that we had backups. This video
> is about why that sentence was not true, even though nothing in it was false.

**Shot** — TITLE. "NOBODY TESTS THE RESTORE" flush left; signal rule above;
mono subtitle `ARCHIVING IS NOT RECOVERY`.

---

### B01 — WHAT I CHECKED

> I went and looked at the database rather than assuming. Archiving is on. The
> tool doing it is named and running. A segment of the log ships at least every
> two minutes. No archiver failure in months. Every one of those is a real,
> verified fact.

**Shot** — Four mono rows in mute, stacked:
`archive_mode = on`, `ARCHIVER RUNNING`, `archive_timeout = 120s`,
`NO FAILURES`.

---

### B02 — WHAT I CONCLUDED, WRONGLY

> From that I wrote that data loss is bounded to about two minutes. Which sounds
> rigorous, and is the kind of sentence that passes a review. It is also a
> conclusion about a process I had never once run.

**Shot** — One paper row: `LOSS BOUNDED TO TWO MINUTES`. Hard cut. Below, in
signal: `NEVER ONCE TESTED`.

---

### B03 — THE TWO HALVES PEOPLE MERGE

> Archiving is the writing half. It copies the changes somewhere else, and you
> can watch it work. Recovery is the reading half: taking those copies and
> rebuilding a working database from them. The first does not demonstrate the
> second. It only makes it possible.

**Shot** — Two rows, mono: `WRITING - OBSERVABLE` in paper,
`READING - UNTESTED` in signal.

---

### B04 — WHAT A RESTORE ACTUALLY NEEDS

> Doing it needs a base backup to start from, the full unbroken chain of log
> segments after it, somewhere to rebuild into, and the access to begin. Any one
> of those missing and you have an archive you cannot use. You find out which
> one is missing on the worst day, unless you went looking earlier.

**Shot** — Four mute rows: `A BASE BACKUP`, `AN UNBROKEN CHAIN`,
`SOMEWHERE TO REBUILD`, `ACCESS TO START`. Hard cut, all four turn signal.

---

### B05 — THE ANSWER I DID NOT WANT

> So I checked what the plan we run on actually provides. It is the free tier.
> It includes no point-in-time recovery and no restore anyone on the team can
> perform. The archiving I verified is the platform's own infrastructure. It is
> real, and it is not a thing we can invoke.

**Shot** — One signal row alone in frame: `NO RESTORE PATH`. Hard cut. Below in
mute: `THE ARCHIVING IS THEIRS, NOT OURS`.

---

### B06 — THE TWO NUMBERS NOBODY HAD

> Two figures belong in any honest answer here. How much data may you lose,
> measured in time. And how long may you be down. Neither can be stated from
> configuration. Both come out of actually performing a restore and timing it.
> Without a restore you do not have estimates, you have hopes.

**Shot** — Two mono rows in paper: `HOW MUCH MAY YOU LOSE` and
`HOW LONG MAY YOU BE DOWN`. Hard cut to one signal row: `BOTH MEASURED, NOT
CONFIGURED`.

---

### B07 — WHAT TO DO ON NO BUDGET

> You do not need the paid plan to stop being in this position. A scheduled dump
> to storage you control, restored once into a scratch database, timed, and the
> result written down, gives you a real recovery point and a real recovery time.
> Worse than continuous recovery and infinitely better than a sentence you have
> never tested.

**Shot** — Three rows on hard cuts: `DUMP ON A SCHEDULE` in paper,
`RESTORE IT ONCE` in paper, `WRITE DOWN THE NUMBER` in signal.

---

### B08 — OUTRO

> The question is never do you have backups. It is when did you last restore
> one. If the answer is never, then what you have is an archive and a belief.
> Go and find out which one you have.

**Shot** — Two rows: `DO YOU HAVE BACKUPS` in mute, `WHEN DID YOU LAST RESTORE`
in signal. Hard cut to the title restated.

---

## APPENDIX — CLAIMS AND SOURCES

| # | Beat | Claim | Source |
|---|---|---|---|
| 1 | B01 | Write-ahead log archiving is enabled, with a 120 second archive timeout and no recent archiver failures | Verified directly against the development database during the security review |
| 2 | B03 | Archiving and recovery are distinct; a healthy archiver does not demonstrate a working restore | PostgreSQL documentation on continuous archiving and point-in-time recovery |
| 3 | B04 | A point-in-time restore requires a base backup plus an unbroken WAL chain | Same |
| 4 | B05 | The project runs on the hosted provider's free plan, which includes no point-in-time recovery and no self-serve restore | The provider's published plan comparison |
| 5 | B06 | Recovery point and recovery time objectives are measured by performing a restore, not derived from settings | Standard practice; neither figure is implied by archiver configuration |

**Scope, stated precisely.** Nothing was lost, no outage occurred, and the
archiving described is genuinely running. The finding is that a claim in my own
security document was stronger than the evidence behind it. The reel criticises
a sentence I wrote, not the hosting provider, whose free plan does not promise
what I had assumed.

**Invented values: none.** The two settings shown are copied from the live
configuration. No plan price, hostname or credential appears.
