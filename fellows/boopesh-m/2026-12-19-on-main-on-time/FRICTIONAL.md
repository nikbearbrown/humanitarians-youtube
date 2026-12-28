# FRICTIONAL — On Main, On Time

## 2026-12-18 — Week of 13–19 Dec: "On Main, On Time" (week 10 progress update)

**Record provenance:** Drafted on 2026-12-18/19 (evening of 18 Dec, New York time) by Claude (Claude Code) from
the build session, for Boopesh to read, correct and add his own notes. Nothing here is his first-person
reflection unless he adds it below.

- **What was being worked on:** this week's progress video, in 16:9 4K and a native 9:16 4K Short, built during
  the week it covers. Code: [`code/week_stats.py`](code/week_stats.py) → [`code/results.json`](code/results.json),
  [`code/run.log`](code/run.log); beat sheets: [16:9](beat_sheet.json), [9:16](short/beat_sheet.json).
- **What was tried, and what was expected:** count the week the same way as the earlier progress videos: walk
  main's first-parent line and take the newest commit before Sunday as the start snapshot.
- **Where it resisted, and what was done next:**
  - *main's first-parent line skipped a week.* The newest first-parent commit before 13 Dec turned out to be a
    7 Dec commit: a local "Merge branch 'main'" on 16 Dec had rewired the line, so a first-parent walk counted
    99 "merged PRs", most of them from 7–12 Dec. GitHub's own record of every update to main (the repository
    activity API) was saved instead, and the start snapshot is the commit main pointed to at Sat 12 Dec 22:46 EST.
  - *Pull requests merged without a merge commit.* Six pull requests (#492–#496 and #566) were marked merged by
    GitHub at the same second, with no "Merge pull request" commit. The count of merged PRs therefore uses
    GitHub's pull-request record (47), cross-checked against 41 `pr_merge` updates to main.
  - *The week is not over.* Every repository number is "so far, as of Fri 18 Dec, 9:23 pm New York time", and
    the film says so.
  - *A name rule.* The new PM's first name matches a fellow folder (`tanmay-k`), so under the "no other fellow
    named" rule the film says "my new project manager" without a name.
  - *A date that reads differently in two clocks.* The 6–12 Dec report says it was written on 13 Dec; its first
    commit is 13 Dec 01:51 UTC, which is 12 Dec 20:51 in New York. The film does not use the open date; this is
    left for Boopesh to correct in the report if he wants.
- **What is understood now, and what is still open:** a report is visible to the weekly check only once its
  pull request is merged into main; #650 put this week's report there on Fri 18 Dec, 9:22 pm. Still open: the
  report's later updates (links to this week's two videos, slides) also need to reach main before Sat 19 Dec
  ends; no person has listened to the narration.

## 2026-12-28 — Correction: the first render said "I presented my work this week"

**Record provenance:** Drafted on 28 Dec 2026 (New York time) by Claude (Claude Code) from the correction build,
for Boopesh to read, correct and add his own notes.

- **What was being worked on:** a corrected render of this week 10 video (16:9 and Short).
- **Where it resisted:** the first render's B60 (Short B30) said "I presented my work this week" — in the narration
  and on a card. It came from an early version of the weekly report; the report was corrected on the evening of
  18 Dec, but by then the narration was voiced and the film was rendered, so only a README note flagged it. A note
  does not fix a film: anyone watching still heard the false line. Boopesh did not present in week 10 and has not
  presented yet. The first build's render outputs were also lost in a machine reset, so every beat had to be
  re-voiced and re-rendered from the committed sources; `make_sheet.py` also no longer ran, because it asserted
  the old, wrong phrase against the corrected report.
- **What was done:** narration now "My week ten slides are ready, but I have not presented them yet."; card
  "Slides ready / not presented yet"; nothing else changed. All gates passed first time. New lengths: 16:9 126.80 s
  (was 125.50 s), Short 44.80 s (was 43.00 s); both deliveries −14.2 LUFS, true peak −1.0 dBTP. Delivery hashes:
  16:9 `970fba03…cd5ed`, Short `8294f9b6…a03` (full hashes in BUILD-LOG.md and README.md).
- **What is understood now:** when a source fact is corrected after voicing, the film must be re-voiced and
  re-rendered, not annotated. Still open: Boopesh uploads the corrected files over the first render in Drive.

