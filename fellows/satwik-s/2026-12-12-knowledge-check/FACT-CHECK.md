# FACT-CHECK — Week 20: Wiring the Question Bank into the Knowledge Check

Audited `beat_sheet.json` beat by beat against `sources/` (truth = `knowledge_check_summary.json`). Verdicts: SUPPORTED / QUALIFY / UNSUPPORTED / OUTDATED.

| Beat | Claim | Verdict | Evidence |
|---|---|---|---|
| B00 | 1,568 of 1,584 mapped; 196/196 covered; 3→86, gap in 6; caught a dropped section + easy pass | SUPPORTED | summary.json `mapped_exact`, `topics_*`, `gate_test`, `skipped_section_found`, D1 |
| B01 | test → pass:skip beneath / fail:descend; only Read-this-first blocks | SUPPORTED | mapping.md §"How questions become the check"; gate_trace PASS/PRUNE/DESCEND |
| B02 | bank July, textbook renumbered October; Ch# + section title, no chapter title | SUPPORTED | mapping.md §"Is the question bank still aligned" |
| B03 | 1,568 / 1,584 exact; 0 cross-chapter; 16 = 8 old Ch2 title + 8 unreadable | SUPPORTED | `mapped_exact`=1568, `questions_total`=1584, `unmapped_breakdown` 8+8; mapping.md "none match only in a different chapter" |
| B04 | 196/196 topics have questions; 108 gating with 7–8 each; 108 foundational | SUPPORTED | `topics_in_reading_order`=196, `topics_with_questions`=196, `read_first_prerequisite_topics`=108, `pool_size` 7–8, `gate_topics_with_foundational_question`=108 |
| B05 | Theranostics, 89 behind; A 3 asked / 86 skipped / advance; B 6 asked / 83 skipped / held on Nanoparticles for Drug Delivery | SUPPORTED | `gate_test[0]` items=3 pruned=86 advance; `gate_test[1]` items=6 pruned=83 remediate_to; `closure_size`=89 |
| B06 | Ch9 "Overview of the Cell Cycle and Its Regulation", 8 questions, dropped by Overview/Introduction/Summary rule | SUPPORTED | `skipped_section_found`; `questions_outside_reading_order`=8; mapping.md finding 1 |
| B07 | 1 correct = 1 in 4; recommend 2 = 1 in 16; enough questions; pending | SUPPORTED (QUALIFY: recommendation only) | D1 "now 1; recommend 2"; mapping.md §"too lenient"; shown as pending the reviewer |
| B08 | sent 6 decisions, 16 questions, Ch9 section; simulated; pending; wording held; no learning claim | SUPPORTED | `open_decisions_for_reviewer` (6), 8+8 questions, `skipped_section_found`; report §4 honest limits |
| B09 | coverage + pass rule framing (takeaway) | SUPPORTED | synthesis of mapping.md §"The reusable framework" |

## Guardrail checks
- **No question wording** on any beat: confirmed — beats show counts, odds, topic names and section titles only, never item text/options/answers. ✓
- **Reviewer unnamed**: "a faculty reviewer" / "the reviewer" throughout; B08 title "SENT TO A FACULTY REVIEWER". ✓
- **Pass rule as recommendation**: B07 badge + narration "the reviewer's call, not mine"; never stated as decided. ✓
- **No learning-outcome claim**: the 86/89 is framed as check efficiency with simulated students; stamp says "NO LEARNING CLAIM". ✓
- **Email/next-steps handoff not in video**: B08 shows *what was sent to the reviewer* (research status: the validation workbook contents), not the explainer email; acceptable as research progress.

## Reconciliations carried from SOURCES.md
- Theranostics is "Topic only" in coverage.csv but is the test *target*; "89 topics behind it" = `closure_size`. On screen phrased as target, not gating topic. ✓
- The 8 Ch9-Overview questions (`questions_outside_reading_order`) are shown on B06 and are **separate** from the 16 (B03). No double-count. ✓

**VERDICT: PASS** — no corrections required. Cleared to build/render.
