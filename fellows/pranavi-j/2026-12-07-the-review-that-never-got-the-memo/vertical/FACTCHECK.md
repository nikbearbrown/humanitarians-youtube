# FACTCHECK — The Review That Never Got the Memo

Status: **RESOLVED — self-reviewed 2026-12-07 (fellow's own planning pass, same one-person-pipeline
convention as every prior episode in this series). Cleared for Gate P (narration lock).**

| # | Beat | Claim (as spoken/shown) | Verdict | Source / derivation | Fix if needed |
|---|---|---|---|---|---|
| 1 | B02 | H1 (2026-12-02, commit `ea887d4`) changed `High Priority Filter` to gate alerting on `impact_level IN ('Critical','High')` instead of `urgency_score > 6` | PASS — confirmed via `git diff ae470ff ea887d4 -- scripts/regulatory-intel/workflow.dev.json` (read this session) and `H1-VERIFICATION.md`'s own write-up | `scripts/regulatory-intel/H1-VERIFICATION.md`; `git diff ae470ff ea887d4`, this session | — |
| 2 | B02 | `Layer 2 - LLM Re-Score` is a separate, sibling node that decides which items get an Ollama-based false-positive safety check, and it still gated on `urgency_score > 6` (the pre-H1 condition) as of this morning | PASS — confirmed this session via `git show ea887d4:scripts/regulatory-intel/workflow.dev.json` (grep `"Layer 2 - LLM Re-Score"` -> `jsCode` contains `if (json.urgency_score > 6)`, byte-identical to the pre-H1 state) | `scripts/regulatory-intel/workflow.dev.json` at commit `ea887d4`, read this session; `I1-VERIFICATION.md` "The bug" | — |
| 3 | B03 | The 12 items H1 unlocked (score 5-6, impact Critical/High) fail Layer 2's old `urgency_score > 6` check and fall into the unconditional `llm_reviewed: false, llm_downgrade: false` branch | PASS — direct reading of the real `jsCode`'s `if/else` shape at `ea887d4` (read this session): the `else` branch sets exactly those two fields with no further condition; the 12 rows' own `urgency_score` (5 or 6, confirmed live in #8 below) never satisfies `> 6` | `scripts/regulatory-intel/workflow.dev.json` (`Layer 2 - LLM Re-Score` jsCode) at `ea887d4`, read this session; live DB row data (#8) | — |
| 4 | B03 | Because `High Priority Filter`'s `llm_downgrade` exclusion can only ever fire for an item that was reviewed, these 12 items are structurally guaranteed to always alert, with zero chance of being caught as a false positive | PASS — logical consequence of claims #1-#3: `llm_downgrade` defaults to `false` for an unreviewed item, so `High Priority Filter`'s AND-ed exclusion (`llm_downgrade === false` passes) can never exclude them; confirmed directly from the real `High Priority Filter` node's unchanged boolean condition, read this session | `scripts/regulatory-intel/workflow.dev.json` (`High Priority Filter` node, `conditions.boolean`), read this session; `I1-VERIFICATION.md` "The bug" | — |
| 5 | B04 | The fix: `Layer 2 - LLM Re-Score`'s `jsCode` — replace `if (json.urgency_score > 6)` with `if (json.impact_level === 'Critical' \|\| json.impact_level === 'High')`; everything downstream (the Ollama call, fail-open handling, `llm_reviewed`/`llm_verdict`/`llm_downgrade` fields) untouched | PASS — confirmed verbatim against the CURRENT `workflow.dev.json` on disk this session (commit `57f260c`): `git diff ea887d4 57f260c -- scripts/regulatory-intel/workflow.dev.json` touches only this one `if` condition inside `Layer 2 - LLM Re-Score`'s `jsCode`; the Ollama call, `detectTriggers()`, the `PROMPT_TEMPLATE`, fail-open `catch` block, and all 5 output fields are byte-identical before and after | `scripts/regulatory-intel/workflow.dev.json` (current, `57f260c`), read this session; `git diff ea887d4 57f260c`, this session; `I1-VERIFICATION.md` "The fix" | — |
| 6 | B04 | `High Priority Filter` itself and `determineImpactLevel()`/`calculateBasicUrgency()` (the scorer functions) are not touched by this commit | PASS — same `git diff ea887d4 57f260c -- scripts/regulatory-intel/workflow.dev.json` shows exactly one node's `jsCode` changed (`Layer 2 - LLM Re-Score`); `High Priority Filter`'s node and the scorer node's `jsCode` are outside the diff entirely | `git diff ea887d4 57f260c`, this session | — |
| 7 | B05 | Live, on the real `mycroft_intelligence` DB (411 rows): old re-score gate (`urgency_score > 6`) selects 119 rows; new re-score gate (`impact_level IN ('Critical','High')`) selects 131 rows — exact parity with the 131 rows that actually alert post-H1; 12 newly covered, 0 regressions (nothing reviewed before stops being reviewed) | PASS — **independently re-run this session**, not just copied from `I1-VERIFICATION.md`: `psql -h localhost -p 5431 -U pranavijs -d mycroft_intelligence` against the live `regulatory_feeds` table. This session's own query returned: total 411, old gate 119, new gate 131, newly included 12, newly excluded 0 — matches `I1-VERIFICATION.md` exactly, and 131 matches H1's own reported alert-gate count (`impact_level IN ('Critical','High')`) exactly, confirming the "exact parity" claim directly, not by citation alone | This session's own live `psql` query, `localhost:5431/mycroft_intelligence`, 2026-12-07 (see `verification/i1_gate_comparison_output.txt`); `scripts/regulatory-intel/I1-VERIFICATION.md` "Verification" | — |
| 8 | B05 | The 12 newly-covered rows are the same 12 rows H1 itself reported unlocking (ids 112, 115, 153, 322, 326, 338, 347, 356, 364, 483, 555, 1008) | PASS — this session's own query (`SELECT id, impact_level, urgency_score FROM regulatory_feeds WHERE impact_level IN ('Critical','High') AND NOT (urgency_score > 6) ORDER BY id`) returned exactly these 12 ids, matching `H1-VERIFICATION.md`'s and `I1-VERIFICATION.md`'s lists id-for-id | This session's own live query output (see `verification/i1_gate_comparison_output.txt`) | — |
| 9 | B06 | The Ollama prompt template, `detectTriggers()`, the fail-open error handling, and the `llm_reviewed`/`llm_verdict`/`llm_downgrade` output fields are untouched; `High Priority Filter` and `determineImpactLevel()`/`calculateBasicUrgency()` (G1/D1's domain) are untouched | PASS — verbatim from `I1-VERIFICATION.md`'s "What's NOT touched" section; independently confirmed this session via `git diff ea887d4 57f260c -- scripts/regulatory-intel/workflow.dev.json` (#5/#6 above) | `I1-VERIFICATION.md`; this session's own `git diff ea887d4 57f260c` | — |
| 10 | B06 | No claim that this bug was observed to cause a real false positive to actually slip through and alert, uncaught, in production | PASS — this video only claims a confirmed, reproducible structural gap (an item that can never be reviewed), verified via live-DB gate-comparison replication, not an observed incident report; no such incident is asserted anywhere in this video or its paperwork | Editorial framing, consistent with `I1-VERIFICATION.md`'s own framing ("Why this matters") | — |
| 11 | README/B04 | Commit `57f260c` ("I1: match Layer 2 LLM re-score gate to H1's new alert gate") sits directly on top of H1's `ea887d4` on `feature/regulatory-intelligence-hardening`, and IS committed AND pushed to the fork remote (`github.com/SaiPranaviJeedigunta/mycroft`) | PASS — confirmed this session via `git log --oneline -3` (shows `57f260c` directly above `ea887d4` above `ae470ff`), `git status --short` (clean except 2 pre-existing, unrelated `package-lock.json` diffs), and `git fetch fork feature/regulatory-intelligence-hardening` + `git log fork/feature/regulatory-intelligence-hardening --oneline -3` (shows `57f260c` as the tip on the remote too) + `git diff fork/feature/regulatory-intelligence-hardening feature/regulatory-intelligence-hardening --stat` (empty — local and remote are identical). This session did not push; the commit was already pushed by the main engineering session before this video build started | This session's own `git log`/`git status`/`git fetch`/`git diff` on `/Users/pranavijs/mycroft`, `feature/regulatory-intelligence-hardening`, 2026-12-07 | — |
| 12 | B07 | Takeaway: "when one gate's rule changes, every sibling gate reading a different field is still checking something that quietly stopped being true" | PASS — editorial framing of the mechanism established in B02-B05, not a new factual claim requiring separate citation | — | — |

## Dramatization check

No beat claims this bug was observed to cause a real false positive to actually slip through and
alert, uncaught, in a real production run — B05's numbers are this session's own independently
re-run live-DB comparison query (not merely copied from `I1-VERIFICATION.md`), matching that
write-up's own reported counts exactly. B04/README state, at full weight, that the fix IS committed
AND pushed to the fork remote — confirmed via `git fetch` against the real remote this session, not
asserted from memory or carried over from last week's "not yet pushed" status. No real third-party
individual is named or implicated; no example row titles are shown in this video (B05 shows only
aggregate counts and ids, already covered in last week's video) — this video's new content is the
Layer 2 mechanism and the parity claim, not a restatement of H1's own enforcement-item examples.

## Resolved 2026-12-07

1. Confirmed the pre-fix `Layer 2 - LLM Re-Score` node's condition (`urgency_score > 6`) by reading
   `I1-VERIFICATION.md`'s own quoted `jsCode` and cross-checking it against
   `git show ea887d4:scripts/regulatory-intel/workflow.dev.json`.
2. Confirmed the post-fix condition (`impact_level === 'Critical' || impact_level === 'High'`) by
   reading the CURRENT `workflow.dev.json` on disk directly — not from memory or from
   `I1-VERIFICATION.md` alone.
3. Confirmed via `git diff ea887d4 57f260c -- scripts/regulatory-intel/workflow.dev.json` that the
   commit touches exactly this one `if` condition inside `Layer 2 - LLM Re-Score`'s `jsCode` and
   nothing else in the file — the Ollama call, `detectTriggers()`, the prompt template, fail-open
   handling, and all 5 output fields are byte-identical before and after.
4. Independently re-ran the 119-vs-131 live-DB comparison this session (not just citing
   `I1-VERIFICATION.md`'s numbers) via a direct `psql` query against `localhost:5431/
   mycroft_intelligence` — got 411 / 119 / 131 / 12 / 0, an exact match, and the same 12 row ids
   (112, 115, 153, 322, 326, 338, 347, 356, 364, 483, 555, 1008).
5. Confirmed via `git -C /Users/pranavijs/mycroft log --oneline -3` that `57f260c` is the current
   tip of `feature/regulatory-intelligence-hardening`, directly on top of H1's `ea887d4`.
6. Confirmed via `git -C /Users/pranavijs/mycroft fetch fork feature/regulatory-intelligence-hardening`
   and `git log fork/feature/regulatory-intelligence-hardening --oneline -3` that `57f260c` is
   already live on the fork remote, and via `git diff fork/... feature/regulatory-intelligence-hardening
   --stat` (empty output) that local and remote are identical — this video correctly states the fix
   as pushed, with no caveat.
7. Confirmed via `git -C /Users/pranavijs/mycroft status --short` that this session made no changes
   to the `mycroft` repo and ran no `git add`/`commit`/`push` there: only the same two pre-existing,
   unrelated `package-lock.json` diffs (`Goal_Setting_System`, `Insider_Trading_System`) this
   fellow's prior reels also found untouched.

Gate P (narration review) can proceed.
