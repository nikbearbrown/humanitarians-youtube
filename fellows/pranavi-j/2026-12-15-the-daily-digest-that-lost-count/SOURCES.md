# Sources — The Daily Digest That Lost Count

This is a real Project 29 (`mycroft`) engineering report, not a general topic explainer. Every
on-screen claim traces to this week's real fix in the repo, or to this session's own re-run
verification, not an external source.

1. **`scripts/regulatory-intel/J1-VERIFICATION.md`** — this week's own write-up of the bug (J1):
   the root-cause mechanism (the `Generate HTML Report` node's own `highPriority` filter was never
   updated when H1/I1 moved the alert and re-score gates to `impact_level`), the pre-fix `jsCode`
   excerpt, the fix diff, and the verification narrative (119 rows pass the old gate, 131 pass the
   new one, 12 newly covered / 0 regressions, against the real 411-row `mycroft_intelligence` DB,
   identical row ids to H1/I1). Used verbatim in B02's timeline framing, B03's mechanism, and B04's
   diff.
2. **`scripts/regulatory-intel/H1-VERIFICATION.md`** / **`I1-VERIFICATION.md`** — the prior two
   weeks' write-ups: H1 (2026-12-02, commit `ea887d4`, the `High Priority Filter` alert-email gate)
   and I1 (2026-12-07, commit `57f260c`, the `Layer 2 - LLM Re-Score` sibling node). Used in B02's
   three-card timeline and B05's "identical to H1/I1's own reported rows" claim.
3. **`scripts/regulatory-intel/workflow.dev.json`** (current/post-J1 state, commit `4bd9a74`, read
   directly from disk this session, read-only) — the real `Generate HTML Report` node's `jsCode`:
   the new `const highPriority = items.filter(i => i.json.impact_level === 'Critical' ||
   i.json.impact_level === 'High');` line, and the unchanged HTML/CSS templating, `critical`,
   `enforcement`, `crypto`, `withDeadlines`, `categoryCount`/`topCategories`, `sourceStats` —
   quoted/paraphrased verbatim in B03/B04/B06.
4. **`git show 57f260c:scripts/regulatory-intel/workflow.dev.json`** (the pre-J1, post-I1 state,
   read-only, this session) — confirms the pre-fix `Generate HTML Report` node's `jsCode` still
   contained `const highPriority = items.filter(i => i.json.urgency_score > 6);`, used in B02/B03's
   "before" framing.
5. **`git diff 57f260c 4bd9a74 -- scripts/regulatory-intel/workflow.dev.json`** (read-only, this
   session) — confirms the J1 commit touches exactly this one filter line inside `Generate HTML
   Report`'s `jsCode` and nothing else in the workflow file. **`git show 4bd9a74 --stat`**
   (read-only) confirms the only other file in the commit is the new `J1-VERIFICATION.md` doc —
   supporting B06's "everything else untouched" honest limit, including that
   `Regulatory_QA/backend/app/crud.py` (D1's file) is not part of this diff at all.
6. **This session's own live query against `localhost:5431/mycroft_intelligence`** (read-only,
   `SELECT`-only, no writes) — independently reproduces `J1-VERIFICATION.md`'s reported 119/131/
   12/0 comparison directly against the real `regulatory_feeds` table (411 rows), including the
   same 12 newly-covered row ids (112, 115, 153, 322, 326, 338, 347, 356, 364, 483, 555, 1008).
   Captured in `verification/j1_gate_comparison_output.txt`. Used verbatim in B05.
7. **`feature/regulatory-intelligence-hardening`, commit `4bd9a74`** ("J1: match daily HTML
   digest's High Priority stat to H1's impact_level gate") — confirmed via `git log --oneline -3` to
   sit directly on top of I1's `57f260c`, read-only, this session. Confirmed PUSHED to the fork
   remote via `git fetch fork feature/regulatory-intelligence-hardening` + `git log fork/feature/
   regulatory-intelligence-hardening --oneline -3` (shows `4bd9a74` as the remote tip). Named in
   B04/README as the closing, already-pushed commit — no "not yet pushed" caveat.
8. **`scripts/regulatory-intel/D1` fix context** (mentioned, not a build source for this video's
   claims) — D1 (2026-11-03) fixed `Regulatory_QA/backend/app/crud.py`'s `get_stats()` dashboard
   API, a completely different file and surface from `workflow.dev.json`'s `Generate HTML Report`
   node. Named in B06 only as the same root-cause pattern's fourth independent occurrence — never
   described as touched, re-verified, or re-fixed by this video's own work.

No external (non-`mycroft`) sources used. No real third-party individual is implicated by name —
this video shows only aggregate counts, row ids, and code, no row titles (those were already shown
in H1's companion video for the same 12 rows).
