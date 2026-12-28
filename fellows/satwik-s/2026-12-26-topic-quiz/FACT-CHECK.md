# FACT-CHECK — A Quiz That Shortens the Reading Plan (Week 22)

Audited `beat_sheet.json` beat by beat against `sources/`. Truth: `simulation_summary.json` + `example_lnp_sirna_*`.

| Beat | Claim | Verdict | Evidence / source |
|------|-------|---------|-------------------|
| B00 | LNP plan ~97 topics; student knows some; build a quiz that shortens it | SUPPORTED | `plan_topics` 97; `weekly_report` §1 |
| B01 | three tiers: Read this first (essential) / Better to know (helps) / Curious extra (not quizzed) | SUPPORTED | `topic_quiz.md` §1 |
| B02 | must read ×2, good to read ×1; share = weight÷total; ≈2% per must-read topic (LNP) | SUPPORTED | `topic_quiz.md` §2; `example_lnp_sirna_allocation.json` (2.08%) |
| B03 | one question can't tell knowledge from a lucky guess; floor ≥3 per must-read topic | SUPPORTED | `topic_quiz.md` §3 |
| B04 | bands 100 No gaps / 67–99 Minor / 34–66 Some / <34 Large; 2 of 3 = 67% = Minor gaps | SUPPORTED | `topic_quiz.md` §4 |
| B05 | only a "No gaps" topic is left out; gaps stay; untested stays | SUPPORTED | `topic_quiz.md` §5 |
| B06 | one-gap student: 10 checked, 9 No gaps, 1 Large gap (Cellular Organelles); plan 97→88; gap kept | SUPPORTED | `example_lnp_sirna_pre_topic_results.csv` (CH01-S02 Large gaps 0%); `example_lnp_sirna_pre_shorter_plan.md` (97→88, 9 left out); `simulation_summary.json` `one_gap_plan_after` 88, `one_gap_topic_kept` true |
| B07 | topics checked 10/15/30 at 3/2/1 per topic | SUPPORTED | `simulation_summary.json` `topics_tested` (lnp rows) |
| B07 | guesser topics left out by luck 0.1/0.6/7.5 (rounded 0.073/0.633/7.543) | SUPPORTED | `guesser_mean_topics_left_out` (lnp rows) |
| B07 | photothermal shows the same pattern | SUPPORTED | `simulation_summary.json` photothermal rows (10/15/30; 0.075/0.765/7.586) |
| B08 | simulated only; sample plans predate the review; 24 of 1,584 held (8 Ch2 + 8 Ch9 + 8 matching); setting is reviewer's call (3/topic, longer quiz, chapter-level) | SUPPORTED | `weekly_report` §4; `topic_quiz.md` pool; `simulation_summary.json` `questions_left_out` 24, `gradable_questions` 1560 |
| B09 | leave out only what was proven; keep untested; measure luck first | SUPPORTED (framing) | `topic_quiz.md` "What this shows"; README reusable framework |

## On-screen text checks

- **No question text, options, answers, or question IDs** on any beat. Topic titles only (e.g. "Cellular Organelles
  and Their Functions" on B06) — allowed. ✓
- Reviewer referred to as "a faculty reviewer" / "her" — **not named**. ✓
- **Simulated students** stated; no claim a real trainee took the quiz. ✓
- Questions-per-topic setting shown as **open / the reviewer's decision**, never decided. ✓
- No learning-outcome claim. ✓

## Corrections applied

None. All figures trace to `simulation_summary.json` or the `example_lnp_sirna_*` files.

---

VERDICT: PASS
