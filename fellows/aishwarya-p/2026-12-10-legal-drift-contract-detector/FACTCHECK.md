# FACTCHECK — Legal Drift

Scope: a progress video on Legal Drift, a contract change detector. Every number comes from the Legal Drift repository (`examples/sample_output.json`, the README, or `segment()` run on the example files). No outside statistics.
Method: each claim was checked against the project's own code, tests and sample output. One wording error was found and corrected before audio. The claim-by-claim evidence table is in PEDAGOGY.md.

| Beat | Claim | Status |
|---|---|---|
| B00A | Legal Drift takes two contract versions and returns risk-flagged changes | README intro; `cli.py`. VERIFIED |
| B00 | A redline marks every change but not which edits move liability | Cold-open scenario; no product or number named. OK |
| B01 | One JSON entry per change: section, old and new text, added / removed / modified / moved, high / medium / low, category, explanation, affected party, recommendation | `models.py` (`ReportChange`); every entry in `sample_output.json`. VERIFIED. On screen: the real c-007 entry, shortened with "..." |
| B02 | The first half needs no AI; clauses matched by content, not section number | `differ.py` (`difflib` only, no API call). VERIFIED. Simplifies "content first, with a small same-number bonus" |
| B02 | A new section and one moved clause renumber six others | `segment()` on msa_v1/v2: Force Majeure 11 -> 4, new 6 Data Processing; 4 -> 5, 5 -> 7, 6 -> 8, 7 -> 9, 8 -> 10, 9 -> 11. VERIFIED (corrected from "a new section six shifts every number below it") |
| B02 | Exactly ten real changes; renumbering is not reported | `sample_output.json` `total_changes: 10`; `test_insertion_renumbering_is_not_reported`. VERIFIED |
| B02 | Only force majeure is reported as moved, because its order changed | c-004 is the only `moved`; LIS rule in `differ.py`; `test_reordered_clause_is_moved`. VERIFIED |
| B02 | The diff step is free and runs offline | `--diff-only` makes no API call. VERIFIED |
| B03 | Only changed clauses go to Claude, in one request | `analyzer.py`; `analysis.requests: 1`. VERIFIED for this run (larger documents are batched by 20) |
| B03 | Rubric: high = liability caps, indemnities, governing law; medium = payment timing, notice periods; low = wording | `prompts.py` `SYSTEM_PROMPT`. VERIFIED (examples from a longer list) |
| B03 | The reply must match a fixed schema and is checked before use | `messages.parse(output_format=AnalysisResult)`; missing ids retried. VERIFIED |
| B04 | About 4,000 tokens in, 2,000 out | `analysis`: 4,084 input, 2,032 output. VERIFIED (exact on screen) |
| B04 | 5 high, 2 medium, 3 low, matching the planted levels | `summary.by_risk`; README planted-levels table (payment row is "medium/high", shown as such). VERIFIED |
| B04 | Payment rated high because the dispute right was removed, not for 30 -> 15 days | c-003 explanation. VERIFIED (framed as the main reason, not the only one) |
| B04 | Smaller cap + narrower confidentiality + new data-use clause -> less recourse after a data breach | c-007 explanation. VERIFIED |
| B05 | One fictional contract, changes planted by the author; ratings not shown to be reliable | `msa_v1.txt` header; README. VERIFIED |
| B05 | Plain text only; (a), (b) sub-items stay in the parent; rewrite + renumber = one removal + one addition; text goes to an outside API; not legal advice | README "Limitations" and disclaimer; `loader.py`, `segmenter.py`. VERIFIED |
| B06 | Viewer prompt for comparing two policy versions | The viewer's exercise in Claude, not a Legal Drift feature. OK |
| B07 | Outro | OK |

Corrections applied: B02 "a new section six shifts every number below it" -> "a new section and one moved clause renumber six others". B03 visual changed from "9 of 19 clauses" to "10 change chips" (the removed clause exists only in v1).
Limit: this is an author self-check against the project's own records, not an independent review.
