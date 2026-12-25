# Sources — The Tier That Couldn't Exist

This is a real Project 29 (`mycroft`) engineering report, not a general topic explainer. Every
on-screen claim traces to this week's real fix in the repo, or to this session's own re-run
verification, not an external source.

1. **`scripts/regulatory-intel/K1-VERIFICATION.md`** — this week's own write-up of the bug (K1):
   the root-cause mechanism (`calculateBasicUrgency()`'s baseline score of 5 is the minimum any
   item can ever get, since the function only ever adds points and never subtracts, and
   `determineImpactLevel()` buckets `Medium` as `urgencyScore >= 5` — the floor and the threshold
   are the same number, making `Low` mathematically unreachable), the pre-fix/post-fix `jsCode`
   excerpt, the fix diff, and the verification narrative (live, 411 rows, 33 Critical / 98 High /
   280 Medium / 0 Low pre-fix; 234 rows move Medium->Low, 6 rows correctly stay elevated via the
   `isEnforcement`/`isFraud` OR-conditions, 171 rows unaffected, summing to all 411 rows). Used
   verbatim in B02's distribution card, B03's mechanism, B04's diff, and B05's partition table.
2. **`scripts/regulatory-intel/workflow.dev.json`** (current/post-K1 state, commit `68f7c2f`, read
   directly from disk this session, read-only) — the real `Keyword Analysis & Urgency Scoring`
   node's `jsCode`: `calculateBasicUrgency()`'s `let score = 5; // baseline` line (only ever adds,
   never subtracts), and `determineImpactLevel()`'s corrected `if (urgencyScore >= 6) return
   'Medium';` line — quoted verbatim in B03/B04.
3. **`git show 4bd9a74:scripts/regulatory-intel/workflow.dev.json`** (the pre-K1, post-J1 state,
   read-only, this session) — confirms the pre-fix `determineImpactLevel()` still contained
   `if (urgencyScore >= 5) return 'Medium';`, used in B03/B04's "before" framing.
4. **`git diff 4bd9a74 68f7c2f -- scripts/regulatory-intel/workflow.dev.json`** (read-only, this
   session) — confirms the K1 commit touches exactly this one line inside `Keyword Analysis &
   Urgency Scoring`'s `jsCode` and nothing else in the workflow file. **`git show 68f7c2f --stat`**
   (read-only) confirms the only other file in the commit is the new `K1-VERIFICATION.md` doc —
   supporting B06's "everything downstream untouched" honest limit.
5. **This session's own live queries against `localhost:5431/mycroft_intelligence`** (read-only,
   `SELECT`-only, no writes) — independently reproduce `K1-VERIFICATION.md`'s reported numbers
   directly against the real `regulatory_feeds` table (411 rows):
   - the raw `impact_level` distribution: `33 | 98 | 280 | 0 | 411` (Critical/High/Medium/Low/total)
     — exact match to the pre-fix state `K1-VERIFICATION.md` documents.
   - the partition query (`urgency_score = 5 AND is_enforcement = false AND keyword_matches->>
     'fraud' != 'true'` / `urgency_score = 5 AND (is_enforcement = true OR keyword_matches->>
     'fraud' = 'true')` / `urgency_score >= 6`): `234 | 6 | 171` — exact match, sums to 411.
   Captured in `verification/k1_verification_output.txt`. Used verbatim in B02/B05.
6. **`feature/regulatory-intelligence-hardening`, commit `68f7c2f`** ("K1: fix Medium/Low threshold
   overlap so Low impact_level is reachable") — confirmed via `git log --oneline -5` to sit directly
   on top of J1's `4bd9a74`, I1's `57f260c`, and H1's `ea887d4`, read-only, this session. Confirmed
   PUSHED to the fork remote via `git fetch fork feature/regulatory-intelligence-hardening` +
   `git log fork/feature/regulatory-intelligence-hardening --oneline -5` (shows `68f7c2f` as the
   remote tip, and the local branch reported "up to date with 'fork/...'"). Named in B04/README as
   the closing, already-pushed commit — no "not yet pushed" caveat.
7. **`K1-VERIFICATION.md`'s "What's NOT touched"** — `calculateBasicUrgency()`'s own scoring logic,
   the `High`/`Critical` thresholds, the `isEnforcement`/`isFraud` OR-conditions, `extractKeywords()`,
   and every downstream consumer (`High Priority Filter` (H1), `Layer 2 - LLM Re-Score` (I1),
   `Generate Email`, `Generate HTML Report` (J1), `Regulatory_QA/backend/app/crud.py`'s
   `get_stats()`) — all explicitly named as untouched, used in B06. The doc's own noted asymmetry
   (narrower score-boost keyword lists vs. broader category keyword lists used for
   `isEnforcement`/`isFraud`) is named as a separate, smaller, explicitly-not-fixed-here
   inconsistency — used in B06's second honest limit.

No external (non-`mycroft`) sources used. No real third-party individual is implicated by name —
this video shows only aggregate counts and code, no row titles.
