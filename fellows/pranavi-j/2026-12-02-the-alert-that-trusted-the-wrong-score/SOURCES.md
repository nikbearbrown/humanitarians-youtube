# Sources — The Alert That Trusted the Wrong Score

This is a real Project 29 (`mycroft`) engineering report, not a general topic explainer. Every
on-screen claim traces to this week's real fix in the repo, or to this session's own re-run
verification, not an external source.

1. **`scripts/regulatory-intel/H1-VERIFICATION.md`** — this week's own write-up of the bug (H1):
   the root-cause mechanism (the `High Priority Filter` IF node gating only on `urgency_score > 6`,
   never `impact_level`), the pre-fix condition JSON, the fix diff, and the verification narrative
   (119 rows pass the old gate, 131 pass the new gate, 12 newly included / 0 newly excluded,
   against the real 411-row `mycroft_intelligence` DB). Used verbatim in B02's hook framing and
   B04's diff.
2. **`scripts/regulatory-intel/workflow.dev.json`** (current/post-fix state, read directly from disk
   this session, read-only) — the real `High Priority Filter` node: the `string`/`regex` condition
   on `impact_level`, the unchanged `boolean` condition on `llm_downgrade`, and `combineOperation:
   "all"`; its single downstream connection to `Generate Email`; and the scorer node's `jsCode`
   field, which contains the real `determineImpactLevel()`, `calculateBasicUrgency()`, and
   `keywordCategories` (including the 6-word `fraud` category) — quoted verbatim in B03. This
   keyword-mismatch source code is this video's own addition beyond what `H1-VERIFICATION.md`
   itself quotes (that write-up names the two keyword lists in prose; this session located and
   quoted the actual `jsCode` they live in).
3. **`git show ae470ff:scripts/regulatory-intel/workflow.dev.json`** (the pre-H1 state, i.e. right
   after G1, before H1) — confirms the pre-fix `High Priority Filter` node's `number` condition
   (`urgency_score`, `larger`, `6`), used in B02/B03's "before" framing and cross-checked against
   `H1-VERIFICATION.md`'s own quoted pre-fix JSON.
4. **`git diff ae470ff ea887d4 -- scripts/regulatory-intel/workflow.dev.json`** (read-only, this
   session) — confirms the H1 commit touches exactly the `High Priority Filter` node's
   `parameters.conditions` block (8 lines changed) and nothing else in the workflow file — i.e. the
   scorer node's `jsCode` (keyword lists, `determineImpactLevel`, `calculateBasicUrgency`) is
   byte-identical before and after H1, supporting B06's "scoring itself untouched" honest limit.
5. **This session's own live query against `localhost:5431/mycroft_intelligence`** (read-only,
   `SELECT`-only, no writes) — independently reproduces `H1-VERIFICATION.md`'s reported 119/131/12/0
   comparison directly against the real `regulatory_feeds` table (411 rows), including the same 12
   newly-included row ids (112, 338, 347, 483, 555, 1008 at `High`; 115, 153, 322, 326, 356, 364 at
   `Critical`). Captured in `verification/h1_gate_comparison_output.txt`. Used verbatim in B05.
   Note: `llm_downgrade` is not a persisted column on `regulatory_feeds` (confirmed via `\d
   regulatory_feeds` this session) — it's computed upstream at runtime by an LLM node, not stored —
   so this comparison is taken directly over `urgency_score`/`impact_level`, the two fields the
   gate's severity condition actually differs on; `llm_downgrade` is ANDed identically into both the
   old and new gate and cancels out of the delta.
6. **`feature/regulatory-intelligence-hardening`, commit `ea887d4`** ("H1: gate alert emails on
   impact_level, not urgency_score") — confirmed via `git log --oneline -5` to sit directly on top
   of G1's `ae470ff`, read-only, this session. `git status --short` confirms no uncommitted changes
   and this session ran no `git push` — the commit is local-only, not yet pushed to the fork remote.
   Named in B06/README as the closing (unpushed) commit.

No external (non-`mycroft`) sources used. No real third-party individual is implicated by name —
the two example row titles shown in B05 are already-public regulator-feed headlines (SEC/FINRA
press-release-style titles), shown only as evidence that the newly-included rows are genuine
enforcement items, not fixture noise, matching the same convention `H1-VERIFICATION.md` itself
uses when listing them.
