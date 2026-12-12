# PEDAGOGY — Legal Drift (hai cli-explainer, project progress video)

A progress video on Legal Drift, a tool that compares two versions of a contract, finds every clause that changed, and flags which changes carry legal risk. It opens on the gap a redline leaves: every change is marked, but nothing says which edits move liability. It then walks the two halves of the pipeline. The first is a deterministic, model-free diff that matches clauses by content, so renumbering doesn't register as change. The second sends only the changed clauses to Claude, with a rubric and a schema-checked reply. It reports the first real run on the sample contract, then says plainly what that run does and doesn't prove.

## Act structure

- B00A presenter intro: what Legal Drift is ✓
- B00 cold open: a redline marks every comma but not which edits move liability ✓
- B01: what goes in (two versions) and what comes out (one JSON entry per change, with its fields) ✓
- B02: the model-free diff. Content matching, six clauses renumbered by one insertion and one move, ten real changes, only force majeure "moved", free and offline ✓
- B03: only changed clauses go to Claude in one request, with the high/medium/low rubric and a schema-checked reply ✓
- B04: the first real run. About 4k tokens in and 2k out, 5 high / 2 medium / 3 low matching the planted levels, the payment finding and the three linked edits ✓
- B05: HONEST GAP. The pipeline works end to end; the ratings aren't shown to be reliable; the four limits; not legal advice ✓
- B06: HANDOFF. A policy-comparison prompt read aloud, then "check one answer yourself" ✓
- B07: OUTRO ✓

## Evidence discipline

| Claim | Source | Verdict |
|---|---|---|
| Compares two versions, finds every changed clause, flags legal risk | `README.md` (intro); `cli.py` | OK |
| A redline marks every change but doesn't rank them | Framing for the cold open; no number or product named | OK, a scenario, not a factual claim |
| Report fields: section, old and new text, added / removed / modified / moved, high / medium / low, category, explanation, affected party, recommendation | `models.py` (`ReportChange`, `ChangeType`, `RiskLevel`); every entry in `examples/sample_output.json` | OK, see Friction on "which party it hurts" and "what to push back on" |
| The first half needs no AI; clauses matched by content, not section number | `differ.py` (identical content first, then word-level similarity with a same-key bonus; `difflib` only, no API) | OK. "By content, not by section number" simplifies "content first, with a small bonus for the same number" |
| A new section and one moved clause renumber six others | `segment()` on `examples/msa_v1.txt` and `msa_v2.txt`: Force Majeure 11→4, new 6 Data Processing; Term 4→5, Confidentiality 5→7, IP 6→8, Warranties 7→9, Liability 8→10, Indemnification 9→11; 12 and 13 unchanged | OK, corrected from "a new section six shifts every number below it" before audio |
| Exactly ten real changes; renumbering not reported | `sample_output.json` (`total_changes: 10`); `tests/test_differ.py::test_changes_are_in_document_order_with_sequential_ids`, `::test_insertion_renumbering_is_not_reported` | OK |
| Only force majeure is "moved", because its order changed | `sample_output.json` c-004 (the only `moved`); `differ.py` longest-increasing-subsequence rule; `test_reordered_clause_is_moved` | OK |
| The diff step is free and offline | `--diff-only` runs make no API call (`cli.py`); run this session with no credentials present | OK |
| Only changed clauses go to Claude, in one request | `analyzer.py` (sends `ClauseChange`s only); `sample_output.json` `analysis.requests: 1` | OK for this sample, see Friction on batching |
| Rubric: high = liability caps, indemnities, governing law; medium = payment timing, notice periods; low = wording | `prompts.py` `SYSTEM_PROMPT` (exact terms present) | OK, examples quoted from a longer list |
| The reply must match a fixed schema and is checked before use | `analyzer.py`: `client.beta.messages.parse(output_format=AnalysisResult)`; `parsed_output` validated, missing ids retried, unparseable replies raise | OK |
| About four thousand tokens in, two thousand out, one request | `sample_output.json` `analysis`: 4,084 input, 2,032 output, 1 request | OK, rounded in speech; exact on screen |
| 5 high, 2 medium, 3 low, matching the planted levels | `sample_output.json` `summary.by_risk`; README "Example" table of planted levels | OK, see Friction on the payment row |
| Payment change rated high because the dispute right disappeared, not because of 15 vs 30 days | `sample_output.json` c-003 explanation ("The larger issue is that the 'undisputed' qualifier and Customer's right to dispute invoices in good faith are removed … beyond a routine payment-timing change") | OK, see Friction |
| Three edits connected: smaller cap, narrower confidentiality definition, new data-use clause → less recourse after a data breach | `sample_output.json` c-007 explanation ("Combined with the narrower Confidential Information definition and the new data-use clause, Customer's remedies for a data or confidentiality breach are sharply limited") | OK |
| One fictional contract, changes planted by the author, answers known | `examples/msa_v1.txt` ("a fictional sample contract"); README "Example" table | OK |
| Plain text only; lettered sub-items stay in the parent clause; heavy rewrite + renumber = one removal plus one addition | `README.md` "Limitations"; `loader.py` (`.txt`/`.md` only); `segmenter.py` docstring | OK |
| Sends contract text to an outside API | `README.md` "Limitations"; `analyzer.py` | OK |
| A risk level is a model's judgement, not legal advice | `README.md` disclaimer | OK |
| The B06 prompt | A suggestion for the viewer to run in Claude, not a Legal Drift feature | OK, presented as the viewer's exercise |

## Friction protected

- Kept: B05 says the run "doesn't prove the ratings are reliable". A 10-for-10 match on changes the author planted shows the pipeline runs end to end. It is not an accuracy measurement, and the video never calls it one.
- Kept: "matches the levels I planted" is true because the planted level for the payment change was "medium/high" (README table), and Claude said high. On screen, that row's tick must show the range, not a bare "medium" or "high".
- Kept: the payment finding is framed as Claude's stated *main* reason. Its explanation also mentions the shorter term and the interest charge, so the visual strikes "30 → 15 days" as *not the main reason*, not as irrelevant.
- Kept: "in one request" describes this run. With the default batch size of 20, larger documents are split into several requests. The narration doesn't claim one request in general.
- Kept: "says which party it hurts" covers the field honestly. Three low-risk entries say "neither" and two say "both". On screen, B01 uses c-007, which names Customer.
- Kept: "suggests what to push back on" fits 7 of 10 recommendations. The three low-risk entries suggest a check instead (no action, cross-references, confirm the address). B01's on-screen example is c-007, a push-back.
- Kept: no model version, price or test count is spoken, so nothing dates the video. Token counts appear because they're facts of this run.
- Kept: every on-screen number comes from `examples/sample_output.json`, the README or `segment()` on the example files. No invented contract, party or figure.

VERDICT: PASS
(recorded on the author's approval, 2026-12-10)
