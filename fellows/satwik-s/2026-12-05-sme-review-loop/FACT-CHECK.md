# FACT-CHECK — Week 19: Closing the Faculty Review Loop

**Audited:** beat_sheet.json beat-by-beat against `sources/` (faculty_review_summary.json / .png, faculty_review_loop.md, weekly_report_2026-12-05.md, evin_review_applied.md).
**Signed:** 2026-12-05 · **VERDICT: PASS** (no corrections).

## Claim table

| Beat | Claim | Verdict | Evidence (faculty_review_summary.json unless noted) |
|------|-------|---------|------|
| B01 | 41 notes: 27 importance / 8 remove / 4 add / 2 nesting | SUPPORTED | notes_total 41; notes_by_kind {importance 27, remove 8, add 4, nesting question 2} (27+8+4+2=41) |
| B01 | one general rule: no already-nested chapters | SUPPORTED | faculty_review_loop.md "her general comment: she expected already nested chapters not to be shown" |
| B02 | reviewed 317 rows; current 141; different row numbers | SUPPORTED | reviewed_file_rows 317; weekly_report + loop.md "current reading order had 141 rows … row numbers did not line up" |
| B02 | notes keyed by chapter pair (stable) | SUPPORTED | loop.md "Every note was applied by chapter pair instead … stable across versions" |
| B03 | reading order derived from section links; edit source, re-derive | SUPPORTED | loop.md "derived from section-to-section links … translated into section-level changes … chapter file is derived again" |
| B04 | no-nesting rule everywhere; 183 hidden | SUPPORTED | status_counts["Not shown: nested"] 183; loop.md tier-aware nesting rule "re-run across the whole file" |
| B05 | 4 links kept-and-flagged, each nested via another chapter | SUPPORTED | please_confirm[]: Ch14←Ch11 (via Ch13), Ch30←Ch22 (via Ch28), Ch31←Ch23 (via Ch24), Ch32←Ch23 (via Ch25) |
| B06 | 317 → 130 shown | SUPPORTED | reviewed_file_rows 317; updated_file_rows 130 (= 111 No change + 13 Changed + 2 Added + 4 Please confirm) |
| B06 | status 111/13/8/2/183/4; 0 side effects | SUPPORTED | status_counts; loop.md "Importance changed as a side effect … 0" |
| B06 | Ch38 13→2, Ch37 12→2, Ch31 19→9 | SUPPORTED | largest_reductions (38:13→2, 37:12→2, 31:19→9); per_chapter_rows |
| B07 | 41/41 honoured; only the 4 flagged still nested; graph valid; tests green | SUPPORTED | verification field; loop.md "41 of 41 notes are honoured … graph validates … test suite is green" |
| B08 | returned as her own file, colour-coded; applied not approved; one reviewer one round; roadmaps not rebuilt; no learning claim | SUPPORTED | loop.md "Reporting back" + "Honest limits"; weekly_report §5 |

## Reconciliation notes
- **"4 additions" (note kind) vs "2 added" (status).** notes_by_kind add = 4, but status "Added (your note)" = 2; the other 2 adds (Ch31←Ch23, Ch32←Ch23) are counted under "Please confirm", per loop.md "Added as she asked: 2 (plus 2 more among the flagged)". B01 shows the note-kind split (4); B06 shows the status split (2 added + 4 confirm). Both correct, not contradictory.
- **Status total 321 vs 317 reviewed.** 111+13+8+183+2(of the confirms) = 317 reviewed rows; the +4 added rows (2 "Added", 2 "added-and-flagged") bring the status total to 321. Reconciles: 317 reviewed + 4 new rows.
- **130 shown** = 71 Read this first + 39 Better to know + 20 Curious extra (updated_importance) = No change 111 + Changed 13 + Added 2 + Please confirm 4.

## Guardrails honored
- Every on-screen number traces to `faculty_review_summary.json`.
- The reviewer is "a faculty reviewer" / "she" — never named on screen or in narration (name present in sources is withheld).
- Reading order described as applied, NOT approved (B05, B08). No learning-outcome claim anywhere. No email/next-steps handoff in any beat.
