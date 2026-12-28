# FACTCHECK — The Tier That Couldn't Exist

Status: **RESOLVED — self-reviewed 2026-12-23 (fellow's own planning pass, same one-person-pipeline
convention as every prior episode in this series). Gate P (narration lock) cleared on the
script/claims; narration generated 2026-12-23. See BEAT-SHEET.md "Production status" and
BUILD-LOG.md.**

| # | Beat | Claim (as spoken/shown) | Verdict | Source / derivation | Fix if needed |
|---|---|---|---|---|---|
| 1 | B02 | Live, on the real `mycroft_intelligence` DB (411 rows), the `impact_level` distribution is Critical 33 / High 98 / Medium 280 / Low 0 — zero, not rare, structurally impossible | PASS — **independently re-run this session**, not just copied from `K1-VERIFICATION.md`: `psql -h localhost -p 5431 -U pranavijs -d mycroft_intelligence` against the live `regulatory_feeds` table returned exactly `33 \| 98 \| 280 \| 0 \| 411` | This session's own live `psql` query, `localhost:5431/mycroft_intelligence`, 2026-12-23 (see `verification/k1_verification_output.txt`); `scripts/regulatory-intel/K1-VERIFICATION.md` "The bug" | — |
| 2 | B03 | `calculateBasicUrgency()` starts every item at a baseline score of 5 and only ever adds points, never subtracts, so 5 is the minimum possible `urgency_score` for any item | PASS — confirmed by reading the real, current `workflow.dev.json`'s `Keyword Analysis & Urgency Scoring` node's `jsCode` directly this session: `let score = 5; // baseline` followed only by `score +=` lines, no `score -=` anywhere in the function | `scripts/regulatory-intel/workflow.dev.json` (current, `68f7c2f`), read this session; `K1-VERIFICATION.md` "The bug" | — |
| 3 | B03 | `determineImpactLevel()` buckets `Medium` as `urgencyScore >= 5` (pre-fix) — the same number as the baseline, so a zero-signal item already qualifies for `Medium` the instant it's scored | PASS — confirmed via `git show 4bd9a74:scripts/regulatory-intel/workflow.dev.json` (the pre-K1 state): `if (urgencyScore >= 5) return 'Medium';` | `git show 4bd9a74:scripts/regulatory-intel/workflow.dev.json`, this session (read-only); `K1-VERIFICATION.md` "The bug" | — |
| 4 | B04 | The fix: raise the `Medium` threshold from `>= 5` to `>= 6`; the `High`/`Critical` thresholds and their `isEnforcement`/`isFraud` OR-conditions are untouched | PASS — confirmed verbatim against the CURRENT `workflow.dev.json` on disk this session (commit `68f7c2f`): `git diff 4bd9a74 68f7c2f -- scripts/regulatory-intel/workflow.dev.json` touches exactly this one line; `git show 68f7c2f --stat` confirms the only other file changed is the new `K1-VERIFICATION.md` doc itself | `scripts/regulatory-intel/workflow.dev.json` (current, `68f7c2f`), read this session; `git diff 4bd9a74 68f7c2f`, this session; `git show 68f7c2f --stat`, this session | — |
| 5 | B05 | Live, on the real `mycroft_intelligence` DB (411 rows): 234 rows would move from `Medium` to `Low`, 6 rows stay correctly elevated via the `isEnforcement`/`isFraud` OR-conditions (unaffected by this change), and 171 rows (already scoring 6+) are completely untouched — summing to all 411 rows | PASS — **independently re-run this session**, not just copied from `K1-VERIFICATION.md`: this session's own partition query against the live `regulatory_feeds` table returned `234 \| 6 \| 171`, summing to 411 — an exact match | This session's own live `psql` query, `localhost:5431/mycroft_intelligence`, 2026-12-23 (see `verification/k1_verification_output.txt`); `K1-VERIFICATION.md` "Verification" | — |
| 6 | B06/README | Commit `68f7c2f` ("K1: fix Medium/Low threshold overlap so Low impact_level is reachable") sits directly on top of J1's `4bd9a74` on `feature/regulatory-intelligence-hardening`, and IS committed AND pushed to the fork remote (`github.com/SaiPranaviJeedigunta/mycroft`) | PASS — confirmed this session via `git log fork/feature/regulatory-intelligence-hardening --oneline -5` (shows `68f7c2f` as the tip, directly above `4bd9a74`, `57f260c`, `ea887d4`) after `git fetch fork feature/regulatory-intelligence-hardening`; local branch reported "up to date with 'fork/feature/regulatory-intelligence-hardening'". This session did not push; the commit was already pushed before this video build started | This session's own `git fetch fork` / `git log fork/...`, 2026-12-23 | — |
| 7 | B06 | `calculateBasicUrgency()`'s own scoring logic, the `High`/`Critical` thresholds, the `isEnforcement`/`isFraud` OR-conditions, `extractKeywords()`, and every downstream consumer (`High Priority Filter` (H1), `Layer 2 - LLM Re-Score` (I1), `Generate Email`, `Generate HTML Report` (J1), `Regulatory_QA/backend/app/crud.py`'s `get_stats()`) are untouched by this commit | PASS — `git diff 4bd9a74 68f7c2f --stat` shows only `workflow.dev.json` (one line) and the new `K1-VERIFICATION.md` file changed; none of the named downstream files appear in the diff at all; `K1-VERIFICATION.md`'s own "What's NOT touched" section lists these explicitly | `git diff 4bd9a74 68f7c2f --stat`, this session; `scripts/regulatory-intel/K1-VERIFICATION.md` "What's NOT touched" | — |
| 8 | B06 | A separate, smaller inconsistency exists and is explicitly not fixed here: `calculateBasicUrgency`'s own keyword lists (narrower) differ from `extractKeywords`'s broader category lists used for `isEnforcement`/`isFraud` | PASS — confirmed by reading the real `jsCode` this session: `keywordCategories.enforcement` includes `violation`/`sanctioned`/`charged`/`settled` (broader) while `calculateBasicUrgency`'s own enforcement check only tests `enforcement`/`penalty`/`fine` (narrower); same asymmetry for `fraud`/`manipulation` vs. the broader `fraud` category list | `scripts/regulatory-intel/workflow.dev.json` (current, `68f7c2f`), read this session; `K1-VERIFICATION.md` "Verification" | — |
| 9 | B06 | No claim that an operator was observed to actually see a wrong/misleading severity tier in production because of this bug | PASS — this video only claims a confirmed, reproducible structural defect (a tier that could never be assigned), verified via live-DB replication, not an observed incident; no such incident is asserted anywhere in this video or its paperwork | Editorial framing, consistent with `K1-VERIFICATION.md`'s own framing | — |
| 10 | B07 | Takeaway: a tier that's defined but can never be assigned is as broken as one that's wrong outright; a floor and threshold sharing one number by coincidence is still a bug | PASS — editorial framing of the mechanism established in B02-B05 and the real commit (`68f7c2f`), not a new factual claim requiring separate citation | — | — |

## Dramatization check

No beat claims this defect was observed to mislead a real operator in production — B02/B05's
numbers are this session's own independently re-run live-DB queries (not merely copied from
`K1-VERIFICATION.md`), matching that write-up's own reported counts exactly. B04/README state, at
full weight, that the fix IS committed AND pushed to the fork remote — confirmed via `git fetch`
against the real remote this session, not asserted from memory. No real third-party individual is
named or implicated; no row titles are shown in this video (only aggregate counts).

## Resolved 2026-12-23

1. Confirmed the pre-fix `Keyword Analysis & Urgency Scoring` node's `determineImpactLevel()`
   (`urgencyScore >= 5` for `Medium`) by reading `K1-VERIFICATION.md`'s own quoted `jsCode` and
   cross-checking it against `git show 4bd9a74:scripts/regulatory-intel/workflow.dev.json`.
2. Confirmed the post-fix condition (`urgencyScore >= 6`) by reading the CURRENT `workflow.dev.json`
   on disk directly.
3. Confirmed via `git diff 4bd9a74 68f7c2f -- scripts/regulatory-intel/workflow.dev.json` that the
   commit touches exactly this one threshold line, and via `git show 68f7c2f --stat` that the only
   other file touched is the new `K1-VERIFICATION.md` doc.
4. Independently re-ran the 33/98/280/0 live-DB distribution this session via a direct `psql` query
   against `localhost:5431/mycroft_intelligence` — got an exact match.
5. Independently re-ran the 234/6/171 partition query this session against the same live DB — got
   an exact match, summing to all 411 rows.
6. Confirmed via `git -C /Users/pranavijs/mycroft log fork/feature/regulatory-intelligence-hardening
   --oneline -5` (after `git fetch fork feature/regulatory-intelligence-hardening`) that `68f7c2f`
   is already live on the fork remote, directly on top of `4bd9a74`, `57f260c`, `ea887d4`.
7. Confirmed via `git -C /Users/pranavijs/mycroft status --short` that this session made no changes
   to the `mycroft` repo and ran no `git add`/`commit`/`push` there, beyond read-only
   `log`/`diff`/`status`/`show`/`fetch`: only the same two pre-existing, unrelated
   `package-lock.json` diffs (`Goal_Setting_System`, `Insider_Trading_System`) found untouched.

Gate P (narration review) on the SCRIPT/claims passed, and narration generated 2026-12-23 — see
`BEAT-SHEET.md`/`BUILD-LOG.md` for the render history.
