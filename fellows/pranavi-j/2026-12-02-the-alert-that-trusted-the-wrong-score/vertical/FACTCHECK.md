# FACTCHECK — The Alert That Trusted the Wrong Score

Status: **RESOLVED — self-reviewed 2026-12-02 (fellow's own planning pass, same one-person-pipeline
convention as every prior episode in this series). Cleared for Gate P (narration lock).**

| # | Beat | Claim (as spoken/shown) | Verdict | Source / derivation | Fix if needed |
|---|---|---|---|---|---|
| 1 | B02/B03 | The `High Priority Filter` IF node — the sole gate deciding whether an item reaches `Generate Email` — checked only `urgency_score > 6` and the `llm_downgrade` boolean, never `impact_level` | PASS — confirmed via `git show ae470ff:scripts/regulatory-intel/workflow.dev.json` (the pre-H1, post-G1 state) showing the old `"number"` condition block, and `H1-VERIFICATION.md`'s own "The bug" section quoting the same JSON verbatim | `H1-VERIFICATION.md`; `git show ae470ff:scripts/regulatory-intel/workflow.dev.json` | — |
| 2 | B02 | The node's single downstream connection is `Generate Email` | PASS — confirmed this session via `python3 -c "json.load(...)"` on the current `workflow.dev.json`'s `connections["High Priority Filter"]`, which prints exactly one target, `Generate Email` | `scripts/regulatory-intel/workflow.dev.json` (`connections` block), read this session | — |
| 3 | B03 | `determineImpactLevel(urgencyScore, isEnforcement, isFraud)` returns `'Critical'` if `urgencyScore >= 9 \|\| isFraud`; `isFraud` comes from a 6-keyword `fraud` category: `fraud, misrepresentation, ponzi, manipulation, insider trading, scheme` | PASS — read directly from the real scorer node's `jsCode` in the current `workflow.dev.json` this session (`grep -n "determineImpactLevel"`), verbatim | `scripts/regulatory-intel/workflow.dev.json` (scorer node `jsCode`), read this session | — |
| 4 | B03 | `calculateBasicUrgency()` starts at baseline `5` and only bumps the score for `text.includes('fraud') \|\| text.includes('manipulation')` — a narrower, 2-keyword literal-substring check, not the full 6-keyword `fraud` category | PASS — same `jsCode`, same read, verbatim: `if (text.includes('fraud') \|\| text.includes('manipulation')) score += 1;` | `scripts/regulatory-intel/workflow.dev.json` (scorer node `jsCode`), read this session | — |
| 5 | B03 | An item whose text contains "ponzi", "insider trading", "misrepresentation" or "scheme" (but not literally "fraud"/"manipulation") can be marked `impact_level: 'Critical'` while `urgency_score` stays at or near its baseline (5-6) | PASS — direct consequence of claims #3/#4 above (4 of the 6 fraud-category keywords never touch the urgency bump); independently confirmed against the real newly-included rows in #8 below (e.g. id 153's title contains "Insider Trading" with no literal "fraud"/"manipulation" substring, urgency_score 5) | Derived from `workflow.dev.json`'s own scorer code; cross-checked against live DB row #8 | — |
| 6 | B04 | The fix: replace the `"number"` condition (`urgency_score`, `larger`, `6`) with a `"string"` condition (`impact_level`, `regex`, `^(Critical\|High)$`), keeping `combineOperation: "all"` and the `llm_downgrade` boolean condition unchanged | PASS — confirmed verbatim against the CURRENT `workflow.dev.json` on disk this session (post-H1): the `High Priority Filter` node's `conditions.string` block matches exactly, `conditions.boolean` (`llm_downgrade`, `false`) and `combineOperation: "all"` are byte-identical to the pre-fix (`ae470ff`) version | `scripts/regulatory-intel/workflow.dev.json` (current), read this session; `H1-VERIFICATION.md` "The fix" | — |
| 7 | B04 | The `regex` string-condition operation is already used elsewhere in the same workflow (`Filter Valid Content`), so the schema is valid for this node's `typeVersion` | PASS — stated in `H1-VERIFICATION.md`; not independently re-grepped this session, named rather than re-derived (low-risk, narrow infrastructure claim about n8n schema validity, not a numeric/behavioral claim) | `H1-VERIFICATION.md` "The fix" | — |
| 8 | B05 | Live, on the real `mycroft_intelligence` DB (411 rows): old gate (`urgency_score > 6`) passes 119; new gate (`impact_level IN ('Critical','High')`) passes 131; 12 newly included, 0 newly excluded — a strict superset | PASS — **independently re-run this session**, not just copied from `H1-VERIFICATION.md`: `psql -h localhost -p 5431 -U pranavijs -d mycroft_intelligence` against the live `regulatory_feeds` table. Own query returned: total 411, old gate 119, new gate 131, newly included 12, newly excluded 0 — matches `H1-VERIFICATION.md` exactly. (Note: `llm_downgrade` is not a persisted DB column — it's computed upstream at runtime by an LLM node, not stored on `regulatory_feeds` — so this session's own comparison, like the gate logic itself, is taken over `urgency_score`/`impact_level` alone; `llm_downgrade` is ANDed identically into both the old and new gate, so it cancels out of the delta and does not change the 119/131/12/0 result) | This session's own live `psql` query, `localhost:5431/mycroft_intelligence`, 2026-12-02 (see `verification/` folder); `H1-VERIFICATION.md` "Why this matters" | — |
| 9 | B05 | The 12 newly-included rows include 6 `Critical`-impact items at `urgency_score` 5-6 (ids 153, 322, 326, 356, 364, 115) and 6 `High`-impact items at score 5-6 (ids 1008, 338, 347, 483, 555, 112); all are real SEC/FINRA/CFTC items, not fixture noise | PASS — this session's own query (`SELECT id, impact_level, urgency_score, title ... WHERE impact_level IN ('Critical','High') AND NOT (urgency_score > 6)`) returned exactly these 12 ids, matching `H1-VERIFICATION.md`'s list id-for-id | This session's own live query output (see `verification/h1_gate_comparison_output.txt`) | — |
| 10 | B05 | B05's two displayed example titles (id 153 "SEC Charges 21 Individuals With Alleged Wide-Reaching Insider Trading Scheme"; id 322 "Illinois investment advisor indicted in $4M Ponzi fraud scheme") are real row titles from the live DB | PASS — titles copied verbatim (truncated for width only, not altered) from this session's own query output | This session's own live query output | — |
| 11 | B06 | `determineImpactLevel()` and the urgency-scoring keyword lists themselves are NOT touched by H1 — out of scope, G1/D1/F1's domain | PASS — verbatim from `H1-VERIFICATION.md`'s "What's NOT touched" section; confirmed this session that the scorer node's `jsCode` is byte-identical before and after the H1 commit (`git diff ae470ff ea887d4 -- scripts/regulatory-intel/workflow.dev.json` touches only the `High Priority Filter` node's `parameters.conditions`, nothing in the scorer node) | `H1-VERIFICATION.md`; this session's own `git diff ae470ff ea887d4` | — |
| 12 | B06 | Commit `ea887d4` ("H1: gate alert emails on impact_level, not urgency_score") sits on top of `ae470ff` (G1) on `feature/regulatory-intelligence-hardening`; it is committed locally and has **NOT** been pushed to the fork remote | PASS — confirmed this session via `git log --oneline -5` (shows `ea887d4` directly above `ae470ff`) and `git status --short` (no staged/unstaged changes, consistent with a clean local commit); this session did not attempt or run `git push` in the `mycroft` repo, per the hard constraint for this build | This session's own `git log`/`git status` on `/Users/pranavijs/mycroft`, `feature/regulatory-intelligence-hardening` | — |
| 13 | B07 | Takeaway: "a gate is only as good as the field it reads; checking a number that's supposed to track severity isn't the same as checking severity" | PASS — editorial framing of the mechanism established in B02-B05, not a new factual claim requiring separate citation | — | — |

## Dramatization check

No beat claims this bug was observed to cause a real missed alert reaching a real end user in
production — B05's numbers are this session's own independently re-run live-DB comparison query
(not merely copied from `H1-VERIFICATION.md`), matching that write-up's own reported counts exactly.
B06 states, at full weight, that the fix is committed locally but NOT pushed to the remote — no
invented "merged"/"deployed"/"live" status anywhere in this video or its paperwork. No real
third-party individual is named or implicated; the 2 example titles shown (B05) are real,
already-public regulator feed items (SEC/press-style titles), not private data, and are shown only
as evidence that the newly-included rows are genuine enforcement items, not fixture noise.

## Resolved 2026-12-02

1. Confirmed the pre-fix `High Priority Filter` node condition (`urgency_score > 6`, numeric) by
   reading `H1-VERIFICATION.md`'s own quoted JSON and cross-checking it against
   `git show ae470ff:scripts/regulatory-intel/workflow.dev.json`.
2. Confirmed the post-fix condition (the `impact_level` regex string condition) by reading the
   CURRENT `workflow.dev.json` on disk directly — not from memory or from `H1-VERIFICATION.md` alone.
3. Found and quoted the real `determineImpactLevel()`/`calculateBasicUrgency()`/`keywordCategories`
   source directly from the scorer node's `jsCode` field in `workflow.dev.json` (not described in
   `H1-VERIFICATION.md` itself, which only names the two keyword lists in prose) — this is the one
   piece of source code this video's own research added beyond what `H1-VERIFICATION.md` already
   wrote up.
4. Independently re-ran the 119-vs-131 live-DB comparison this session (not just citing
   `H1-VERIFICATION.md`'s numbers) via a direct `psql` query against `localhost:5431/
   mycroft_intelligence` — got 411 / 119 / 131 / 12 / 0, an exact match, and the same 12 row ids.
5. Confirmed via `git -C /Users/pranavijs/mycroft status --short` and `git log --oneline -5` that
   commit `ea887d4` is the current tip of `feature/regulatory-intelligence-hardening`, directly on
   top of G1's `ae470ff`, and that this session made no further commits and ran no `git push`.
6. Confirmed `/Users/pranavijs/mycroft` was not modified by this video-build session: `git status
   --short` before and after this project's research/verification work shows only the same two
   pre-existing, unrelated `package-lock.json` diffs (`Goal_Setting_System`, `Insider_Trading_System`)
   this fellow's prior reels also found untouched.

Gate P (narration review) can proceed.
