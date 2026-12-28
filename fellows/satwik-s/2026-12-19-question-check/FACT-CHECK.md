# FACT-CHECK — The 16 Questions That Did Not Fit (Week 21)

Audited `beat_sheet.json` beat by beat against `sources/`. Truth file: `question_issues_summary.json`.

| Beat | Claim | Verdict | Evidence / source |
|------|-------|---------|-------------------|
| B00 | 1,568 of 1,584 fit; 16 did not | SUPPORTED | `mapped_exactly` 1568, `questions_total` 1584, `needing_review` 16 |
| B01 | 16 = two problems, 8 (where) + 8 (how) | SUPPORTED | `topic_mismatch.count` 8, `format_problems.count` 8 |
| B02 | 8 Ch2 Q filed under "Defining Cancer: Uncontrolled Growth and Invasion"; renamed "Introduction to Cancer"; reviewer confirmed home | SUPPORTED | `topic_mismatch.old_section_title`, `.current_section`, `.reviewer_confirmed_home` |
| B03 | skip rule = Introduction/Overview/Summary/Conclusion/References; generator also skips introductions; rename made content look like an opener | SUPPORTED | `topic_mismatch.why_missing`; `question_issues_review.md` Problem A |
| B04 | Ch2 intro ≈10,300 chars, largest of 38 skipped introductions; 4 chapters list Ch2 directly; 11 topics depend on Ch2 | SUPPORTED | `section_size_chars_with_subsections` 10308; `skip_rule.largest_introductions` (Ch2 top); `by_kind.Introduction` 38; `topics_in_other_chapters_that_depend_on_ch2` 11; Ch 3,4,11,12 in `question_issues_review.md` |
| B04 | bars: Ch9 9,406 · Ch23 3,810 · Ch13 2,744 · Ch27 2,648 · Ch7 2,427 | SUPPORTED | `skip_rule.largest_introductions` |
| B05 | concept-matching = numbered items + lettered matches + mapping answer; the 8 stored as plain lists, no numbers/letters | SUPPORTED | `format_problems.items` (items_type/matches_type "list"); `question_issues_format_examples.md` expected shape |
| B06 | Ch5 ×3: answer a sentence, matches in same order → score straight across; Ch35 ×5: answer a single letter, no pairing | SUPPORTED | `format_problems.by_chapter` Ch5:3 Ch35:5; `.items[].answer_stored_as` / `.problem`; `question_issues_format_examples.md` |
| B07 | reviewer checked answers with two models (content correct); pipeline checks structure (wrong); both right | SUPPORTED | `format_problems.content_note`; `question_issues_review.md` "What the reviewer found, and why both are right" |
| B08 | fix A: add CH02-S01 as Read this first + place 8 Q; fix B: rebuild 8 pairings; both PLANNED/pending | SUPPORTED | `status.topic_mismatch` ("planned"), `status.format_problems` ("pending the reviewer's choice") |
| B08 | boundary: no question wording; no learning claim; rename inferred from two copies | SUPPORTED | `question_issues_review.md` "Honest limits"; README source-status |
| B09 | verdict: skip rules need a content check; content checks need a structure check | SUPPORTED (framing) | `question_issues_review.md` "What this shows" |

## On-screen text checks

- **No question text, options, answers, or matching pairs** appear on any beat. B05/B06 use placeholders only
  ("item", "match", "1·2·3·4", "A·B·C·D"). ✓
- Reviewer referred to as "a faculty reviewer" / "she" — **not named**. ✓
- Fixes shown as **planned/pending**, never applied. ✓
- No learning-outcome claim. ✓
- Section titles shown are textbook section titles (allowed), not question content. ✓

## Corrections applied

None. All figures trace to `question_issues_summary.json`.

---

VERDICT: PASS
