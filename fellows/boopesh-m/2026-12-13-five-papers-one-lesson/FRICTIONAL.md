# FRICTIONAL — Five Papers, One Lesson

## 2026-12-13 — Finishing the renders (week covered: 6–12 Dec 2026)

**Record provenance:** Drafted on 2026-12-13 by Claude (Claude Code) from the build session that
finished this film, for Boopesh to read, correct and add his own notes.

- **What was being worked on:** the 7 Dec build had code, paperwork, scenes and narration, and was
  paused before rendering. On 13 Dec the folder was renamed from `2026-12-07-five-papers-one-lesson/`
  to `2026-12-13-five-papers-one-lesson/` (build date kept separate from the week covered, as Nik Bear
  Brown asked), the paths inside the scene files were updated, and both films were rendered.
- **Where it resisted, and what was done next:**
  - *The clone had become shallow.* `series_summary.py` could no longer find the #446 merge on
    `origin/main` (history now stops 177 commits back). No fetch was run (the checkout is not to be
    changed); the script now looks in all local refs and reports, rather than asserts, the ancestry
    check when the clone is shallow. GitHub's own PR record was checked instead. The outputs stayed
    byte-identical to the 7 Dec run.
  - *Gate A had never been run.* The first `./art run` stopped at Gate A: four width `assert`s in the
    scenes failed under the checker's stand-in text measurement. They became shrink-to-fit calls,
    which change nothing at render time (the real widths were already inside the limits).
  - *The series grew.* Two backfill explainers were made on 7 Dec, so "five" is no longer the whole
    series. The narration was not re-scripted; one muted on-screen line in B20 says they are not in
    this review.
  - *One sentence stopped being true.* The film covers 6–12 Dec. B60 said the 1/N paper was "being
    built this week, so there are no results yet", but the 1/N code had produced results on the
    evening of 7 Dec. Only that sentence changed ("…so its results are not shown here"), with the
    matching on-screen chip; only B60 was re-voiced (19.70 s → 19.97 s) and re-rendered.
  - The Short's opening Remotion beat had been interrupted on 7 Dec and was rendered again.
- **What is understood now, and what is still open:** before the B60 change, the narration audio was
  re-generated in a scratch copy and matched the existing files byte for byte, so every other beat's
  voice track is the one written on 7 Dec. Still open: no person has listened to the narration in
  either build session.

## 2026-12-07 — Week of Dec 6–12: "Five Papers, One Lesson" (progress update)

**Record provenance:** Drafted on 2026-12-07 by Claude (Claude Code) from the build session, for
Boopesh to read, correct and add his own notes. Nothing here is his first-person reflection unless
he adds it below.

- **What was being worked on:** this week's progress video, a short literature review of the five
  AI-in-finance explainers (Oct 24 – Nov 22), in 16:9 4K and a native 9:16 4K Short. Code:
  [`code/series_summary.py`](code/series_summary.py) → [`code/results.json`](code/results.json),
  [`code/run.log`](code/run.log); beat sheets: [16:9](beat_sheet.json), [9:16](short/beat_sheet.json).
- **What was tried, and what was expected:** read one headline number per paper straight from each
  earlier folder's own `results.json`, rather than re-typing numbers from the old scripts. The
  expectation was a mechanical summary.
- **Where it resisted, and what was done next:**
  - *Read status had to be carried, not remembered.* Three of the five main sources (Buehler et al.,
    Dal Pozzolo et al., Bailey et al.) and both companion papers were never opened from the build
    machine. To stop this summary quietly upgrading them, `series_summary.py` refuses to run unless
    a marker sentence for each status is found in that folder's FACTCHECK.md. The first run stopped
    on one of these: a FACTCHECK sentence was wrapped across two lines, so the check now collapses
    whitespace before matching.
  - *main's history was rewired.* Looking up "Merge pull request #446" on `origin/main`'s
    first-parent line found nothing: since commit `1819d2ec` (2026-12-04) that line no longer runs
    through late November. The script now searches the full ancestry and asserts that the merge
    commit is an ancestor of `origin/main`.
  - *One number each.* Several results are naturally pairs (1.11 → 0.65, 65 → 54). To keep one
    number per paper, two were turned into percentages computed by the script (42 % less in fees,
    18 % lower bad-day cost), and the backtest is shown only by its held-out Sharpe (−0.37). The
    caveats that the pairs carried (wider spread; higher average cost) are kept as words on screen.
  - *Layout:* the first five-column card idea did not fit (measured: sans 26 pt ≈ 0.155 units per
    character), so the numbers went into a 3×2 grid whose sixth card states what all five share.
    The first draft stills showed claim text spilling out of the B30 rows, crowded B40 cards and an
    overflowing PR line in B60; all were re-laid out before the 4K render.
  - The Short was first voiced at 57.6 s; one beat was shortened (56.0 s) for margin under 0:60.
  - Another build shared the 4 CPUs, so renders ran one at a time.
- **What Claude contributed, and what was accepted, changed or rejected:** Claude wrote the summary
  script, the beat-sheet generator, both scene files, the narration script and this paperwork, and
  ran every gate. Boopesh approved the narrator voice (`am_onyx`) himself on 2026-12-07; the
  coordinator recorded it, and this build did not write or edit that record.
  *Boopesh: add what you checked, changed or rejected.*
- **What is understood now, and what is still open:**
  - Understood: in each film one convenient number hid what mattered (accuracy hid zero frauds
    caught; an in-sample Sharpe hid luck; an average cost hid the bad days; equal skill at ranking
    risk hid different reasons). The habits that exposed it were held-out data, counted trials,
    cost-and-risk scoring and explanations.
  - Open: three main sources remain unread; every experiment used synthetic data; the narration has
    not been listened to by a person in this build; the Drive links are not yet in the README.

## 2026-12-18 — date note (New York time)

- Dates written as "13 Dec" in this folder are UTC dates. In New York time the renders and the commit were on
  Saturday 12 Dec (commits d303bb61 at 21:31 EST and 6b12acaf at 21:33 EST), inside the week of 6–12 Dec. The folder
  name keeps its UTC date. The work reached main on Thu 17 Dec, 15:47 EST (pull request #605).
