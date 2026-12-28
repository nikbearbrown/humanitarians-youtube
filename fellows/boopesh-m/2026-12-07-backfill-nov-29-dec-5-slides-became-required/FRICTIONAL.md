# FRICTIONAL — The Week Slides Became Required

_Drafted by Claude (Claude Code) from the build session on 7 Dec 2026, for Boopesh to read, correct and
add his own notes. Nothing here is Boopesh's first-person reflection unless he adds it._

## 2026-12-07 — backfill for the week of 29 Nov – 5 Dec 2026 (progress update)

**Backfill for the week of 29 Nov – 5 Dec 2026, made on 7 Dec 2026.** No video was submitted for that
week at the time (Boopesh had an interview, by his own account in his weekly report). Everything in this
folder was made on 7 Dec 2026.

- **What was being worked on:** the week's fellows-repository record, counted from git
  ([`code/week_stats.py`](code/week_stats.py) → [`code/results.json`](code/results.json)), plus Boopesh's own
  week as he reported it in [`../2026-12-05-weekly-report-backfill/README.md`](../2026-12-05-weekly-report-backfill/README.md).
- **What was tried, and what was expected:** the same counting rules as the 22 Nov progress video
  (first-parent merges, dated folders), extended with squash merges and with slides.html files after the
  1 Dec rule. The expectation was a handful of decks in the first week.
- **Where it resisted, and what was done next:**
  - The shared checkout was shallow, and was found re-shallowed once during the session (another
    process had fetched with a smaller depth). The permitted `git fetch --depth=400 origin main` was run
    again, which brought the full first-parent history; the script refuses to run if the history does
    not reach before the week.
  - One PR (#469) was merged as a two-parent commit with a custom title, so the 22 Nov rule ("Merge pull
    request #N" or a one-parent "(#N)" squash) would have dropped it. The rule now counts any first-parent
    commit whose subject ends "(#N)".
  - "Weekly report folder" has no fixed name in the repository. A name rule ("week" or "report") was
    used and the film calls it a rough count; one match is a feature video, and date-only report folders
    are missed (FACTCHECK.md, Limits).
  - One deck was saved as `presentation-slides.html`, which a strict `slides.html` check misses. The film
    shows it as "not counted" rather than quietly adding it.
  - A draft frame showed a FACTCHECK figure that did not match the chart (Nov 1–28 written as 63; the
    data says 59). It was corrected before rendering.
- **What Claude contributed, and what was accepted, changed or rejected:** Claude wrote the stats script,
  scenes, narration script and paperwork, ran every gate and rendered both films. Boopesh's three items
  for the week are his own account, quoted from his report; Claude did not add to them. The voice
  approval was given by Boopesh himself and recorded by the coordinator. *Boopesh: add what you checked,
  changed or rejected.*
- **What is understood now, and what is still open:**
  - Understood (from the count): most new folders that week were catch-up (102 of 142 dated earlier);
    the first week of the deck rule produced 10 slides.html files from 4 fellows, all on one Friday.
  - Open: Boopesh's own items have no repository file; the weekly-report count is by name only; the
    narration has not yet been listened to by a person; Drive links are not yet added.
- **Render stage (same evening):** GATE T failed the Short's B20 on a teal label's local contrast (made INK),
  and a look at the delivered frames found a box edge under that label that no gate flagged (moved; re-rendered).

## 2026-12-08 — correction at Boopesh's request (no PM meeting that week)

_Drafted by Claude (Claude Code) from the build session on 8 Dec 2026, for Boopesh to read and correct.
Earlier entries above are left as written._

- **What changed:** Boopesh corrected the record on 8 Dec (relayed by the coordinator): there was no meeting
  with his Project Manager in 29 Nov – 5 Dec, so nothing was presented. B60 (16:9) and B30 (Short) no longer
  say he attended and presented at a team meeting; they say there was no PM meeting and nothing was presented.
- **Knock-on fix:** the weekly report had been revised in the meantime, and the line B70 quoted ("From 7 Dec
  each week's deck is saved as slides.html") is no longer in it. B70 now quotes the report's current
  commitment, to log each week in the week itself from the week of 6 Dec.
- **Still open:** the weekly report's "Work this week" list still carries a "Team meeting. Attended and
  presented" item that contradicts its own Slides section ("there was no PM meeting this week"). This build
  does not edit the report; Boopesh to correct it.
- Only B60, B70 and Short B30 were re-voiced and re-rendered; the rest of the film is unchanged.

## 2026-12-13 — still-open item closed

- The "still open" item above is resolved: the weekly report (`2026-12-05-weekly-report-backfill/README.md`) was
  corrected the same evening to say there was no PM meeting in 29 Nov – 5 Dec, so it no longer contradicts this film.
