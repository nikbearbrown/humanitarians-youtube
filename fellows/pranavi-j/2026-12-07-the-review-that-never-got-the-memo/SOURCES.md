# Sources — The Review That Never Got the Memo

This is a real Project 29 (`mycroft`) engineering report, not a general topic explainer. Every
on-screen claim traces to this week's real fix in the repo, or to this session's own re-run
verification, not an external source.

1. **`scripts/regulatory-intel/I1-VERIFICATION.md`** — this week's own write-up of the bug (I1):
   the root-cause mechanism (H1's `High Priority Filter` update left the sibling `Layer 2 - LLM
   Re-Score` node reading the old `urgency_score > 6` condition), the pre-fix `jsCode` excerpt, the
   fix diff, and the verification narrative (119 rows pass the old re-score gate, 131 pass the new
   one, exact parity with the 131 rows that alert, 12 newly covered / 0 regressions, against the
   real 411-row `mycroft_intelligence` DB). Used verbatim in B02's hook framing, B03's mechanism,
   and B04's diff.
2. **`scripts/regulatory-intel/H1-VERIFICATION.md`** — last week's write-up of H1 (2026-12-02,
   commit `ea887d4`): the `High Priority Filter` node's fix (gate alerting on `impact_level IN
   ('Critical','High')` instead of `urgency_score > 6`) and the 12 specific row ids it unlocked.
   Used in B02's "last week's fix" framing and to confirm the 12-row identity match in B05.
3. **`scripts/regulatory-intel/workflow.dev.json`** (current/post-I1 state, commit `57f260c`, read
   directly from disk this session, read-only) — the real `Layer 2 - LLM Re-Score` node's `jsCode`:
   the new `if (json.impact_level === 'Critical' || json.impact_level === 'High')` condition, and
   the unchanged Ollama call, `detectTriggers()`, prompt template, fail-open `catch` handling, and
   `llm_reviewed`/`llm_verdict`/`llm_downgrade` output fields — quoted/paraphrased verbatim in
   B03/B04/B06. Also the unchanged `High Priority Filter` node (its `llm_downgrade` boolean
   condition), used in B03's "can only fire for a reviewed item" framing.
4. **`git show ea887d4:scripts/regulatory-intel/workflow.dev.json`** (the pre-I1, post-H1 state,
   read-only, this session) — confirms the pre-fix `Layer 2 - LLM Re-Score` node's `jsCode` still
   contained `if (json.urgency_score > 6)`, byte-identical to the state before H1 ever touched
   `High Priority Filter` — used in B02/B03's "before" framing.
5. **`git diff ea887d4 57f260c -- scripts/regulatory-intel/workflow.dev.json`** (read-only, this
   session) — confirms the I1 commit touches exactly the `Layer 2 - LLM Re-Score` node's `jsCode`
   `if` condition and nothing else in the workflow file — i.e. `High Priority Filter` and the
   scorer node's `jsCode` (`determineImpactLevel`, `calculateBasicUrgency`) are byte-identical
   before and after I1, supporting B06's "everything else untouched" honest limit.
6. **This session's own live query against `localhost:5431/mycroft_intelligence`** (read-only,
   `SELECT`-only, no writes) — independently reproduces `I1-VERIFICATION.md`'s reported 119/131/
   12/0 comparison directly against the real `regulatory_feeds` table (411 rows), including the
   same 12 newly-covered row ids (112, 115, 153, 322, 326, 338, 347, 356, 364, 483, 555, 1008) and
   confirming 131 matches H1's own reported alert-gate count exactly (the "exact parity" claim).
   Captured in `verification/i1_gate_comparison_output.txt`. Used verbatim in B05.
7. **`feature/regulatory-intelligence-hardening`, commit `57f260c`** ("I1: match Layer 2 LLM
   re-score gate to H1's new alert gate") — confirmed via `git log --oneline -3` to sit directly on
   top of H1's `ea887d4`, read-only, this session. Confirmed PUSHED to the fork remote via
   `git fetch fork feature/regulatory-intelligence-hardening` + `git log fork/feature/regulatory-
   intelligence-hardening --oneline -3` (shows `57f260c` as the remote tip) and `git diff fork/...
   feature/regulatory-intelligence-hardening --stat` (empty — local and remote identical). Named in
   B04/README as the closing, already-pushed commit — no "not yet pushed" caveat, unlike last
   week's H1 video.

No external (non-`mycroft`) sources used. No real third-party individual is implicated by name —
this video shows only aggregate counts, row ids, and code, no row titles (those were already shown
in last week's companion video for the same 12 rows).
