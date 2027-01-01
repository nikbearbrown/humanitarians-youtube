# FACTCHECK — The Score That Didn't Get the Memo

Status: **RESOLVED — self-reviewed 2027-01-01 (fellow's own planning pass, same one-person-pipeline
convention as every prior episode in this series). Gate P (narration lock) cleared on the
script/claims; narration generated 2027-01-01. See BEAT-SHEET.md "Production status" and
BUILD-LOG.md.**

| # | Beat | Claim (as spoken/shown) | Verdict | Source / derivation | Fix if needed |
|---|---|---|---|---|---|
| 1 | B02 | `extractKeywords()`'s broader `enforcement` list has 7 words, `calculateBasicUrgency()`'s own narrower inline enforcement check only tests 3 of them; the broader `fraud` list has 6 words, the narrower check only tests 2 of them | PASS — confirmed by reading the real, current `workflow.dev.json`'s `Keyword Analysis & Urgency Scoring` node's `jsCode` directly this session: `enforcement: ['enforcement','penalty','fine','violation','sanctioned','charged','settled']` (7) vs. `text.includes('enforcement') \|\| text.includes('penalty') \|\| text.includes('fine')` (3); `fraud: ['fraud','misrepresentation','ponzi','manipulation','insider trading','scheme']` (6) vs. `text.includes('fraud') \|\| text.includes('manipulation')` (2) | `scripts/regulatory-intel/workflow.dev.json` (pre-fix state, read this session); `L1-VERIFICATION.md` "The bug" | — |
| 2 | B03 | `extractKeywords()` sets `is_enforcement`/the `fraud` category flag from the broader lists; `calculateBasicUrgency()`, a few lines later in the same function, re-tests the text against its own separate narrower list | PASS — confirmed via direct read of `workflow.dev.json`'s pre-fix `jsCode`: `keywordMatches = extractKeywords(fullText)` runs first, `is_enforcement: keywordMatches.enforcement` downstream, while `calculateBasicUrgency(json.title, json.content)` (pre-fix, no `keywordMatches` param) independently re-tests `text.includes(...)` | `scripts/regulatory-intel/workflow.dev.json` (pre-fix state via `git show 4bd9a74:...`, read this session); `L1-VERIFICATION.md` "The bug" | — |
| 3 | B04 | The fix: `calculateBasicUrgency` gains a `keywordMatches` parameter; its enforcement/fraud inline checks are replaced by `keywordMatches.enforcement`/`keywordMatches.fraud`; the call site is updated to pass `keywordMatches` through | PASS — confirmed verbatim against the CURRENT `workflow.dev.json` on disk this session (commit `d80ad57`): `git diff 4bd9a74 d80ad57 -- scripts/regulatory-intel/workflow.dev.json` touches exactly the function signature, the two conditionals, and the call site (plus K1's already-landed Medium threshold); `git show d80ad57 --stat` confirms the only other file changed is the new `L1-VERIFICATION.md` doc | `scripts/regulatory-intel/workflow.dev.json` (current, `d80ad57`), read this session; `git diff`/`git show`, this session | — |
| 4 | B05 | Live, re-derived from the real stored `title`/`content` text (411 rows): 3 hand-seeded fixture rows (ids 2, 3, 4) not reproducible by any version of this function; of 408 reproducible rows, 9 get a corrected higher `urgency_score` (ids 112, 153, 338, 347, 483, 555, 1008, 1028, 1093); 0 change `impact_level` | PASS — **independently re-derived this session**, not just copied from `L1-VERIFICATION.md`: queried the real `title`/`content`/`urgency_score`/`impact_level`/`is_enforcement`/`keyword_matches->>'fraud'` for all 411 rows, ported both pre-L1 and post-L1 `calculateBasicUrgency()` plus the pre-K1-threshold `determineImpactLevel()` (matching what's actually stored) to Python, and got: 408/411 reproducible, non-reproducible ids exactly `[2, 3, 4]`, corrected-score ids exactly `[112, 153, 338, 347, 483, 555, 1008, 1028, 1093]`, 0 `impact_level` changes — an **exact match** on every figure | This session's own live `psql` query + Python re-derivation, `localhost:5431/mycroft_intelligence`, 2027-01-01 (see `verification/l1_verification_output.txt`); `L1-VERIFICATION.md` "Verification" | — |
| 5 | B02/B05 | A direct SQL sanity check confirms a nonzero count of rows where the broader category catches what the narrower score-boost check misses | PASS — this session's own query: 12 rows with `is_enforcement = true` whose `title`+`content` lacks `enforcement`/`penalty`/`fine`; 1 row with the `fraud` category flag whose `title`+`content` lacks `fraud`/`manipulation` — both nonzero, confirming the described drift exists in the live data | This session's own live `psql` query, `localhost:5431/mycroft_intelligence`, 2027-01-01 (see `verification/l1_verification_output.txt`) | — |
| 6 | B04/README | Commit `d80ad57` ("L1: urgency_score now counts every keyword is_enforcement/is_fraud already count") sits directly on top of K1's `68f7c2f` on `feature/regulatory-intelligence-hardening`, and IS committed AND pushed to the fork remote (`github.com/SaiPranaviJeedigunta/mycroft`) | PASS — confirmed this session via `git log fork/feature/regulatory-intelligence-hardening --oneline -3` (shows `d80ad57` as the tip, directly above `68f7c2f`, `4bd9a74`) after `git fetch fork feature/regulatory-intelligence-hardening`. This session did not push; the commit was already pushed before this video build started | This session's own `git fetch fork` / `git log fork/...`, 2027-01-01 | — |
| 7 | B06 | `determineImpactLevel()`'s thresholds (K1), `extractKeywords()` itself, the `compliance`/`crypto`/`securities`/`derivatives` categories, and every downstream consumer of `impact_level`/`urgency_score` are untouched by this commit | PASS — `git diff 4bd9a74 d80ad57 --stat` shows only `workflow.dev.json` (the scoped change described above) and the new `L1-VERIFICATION.md` file changed; `L1-VERIFICATION.md`'s own "What's NOT touched" section lists these explicitly | `git diff 4bd9a74 d80ad57 --stat`, this session; `scripts/regulatory-intel/L1-VERIFICATION.md` "What's NOT touched" | — |
| 8 | B06 | Ids 2 and 3 are pre-existing, hand-seeded fixture data from the earliest ingestion batch, not reproducible from today's code at all, and are left exactly as stored, flagged but not corrected | PASS — confirmed by reading rows 2 and 3's real stored content directly this session: neither contains any enforcement/fraud keyword (broader or narrower) that would explain their stored `is_enforcement`/elevated scores under any version of `calculateBasicUrgency`, matching `L1-VERIFICATION.md`'s own disclosure (id 4 also appears in this session's reproducibility scan alongside 2/3, consistent with the doc's framing that these are the earliest-ingested seed rows) | This session's own re-derivation, `verification/l1_verification_output.txt`; `L1-VERIFICATION.md` "What's NOT touched" | — |
| 9 | B06 | No claim that an operator was observed to actually see a misleading severity tier in production because of this bug | PASS — this video only claims a confirmed, reproducible drift between two keyword lists, verified via re-derivation from real stored text, not an observed incident; no such incident is asserted anywhere in this video or its paperwork | Editorial framing, consistent with `L1-VERIFICATION.md`'s own framing | — |
| 10 | B07 | Takeaway: two keyword lists for one concept is one list away from drifting again; a bug that flags an item correctly and scores it wrong is still a bug | PASS — editorial framing of the mechanism established in B02-B05 and the real commit (`d80ad57`), not a new factual claim requiring separate citation | — | — |

## Dramatization check

No beat claims this defect was observed to mislead a real operator in production — B02/B05's
numbers are this session's own independent re-derivation from the real stored `title`/`content`
text (not merely copied from `L1-VERIFICATION.md`), matching that write-up's own reported figures
exactly. B04/README state, at full weight, that the fix IS committed AND pushed to the fork remote —
confirmed via `git fetch` against the real remote this session, not asserted from memory. No real
third-party individual is named or implicated; no row titles are shown in this video (only
aggregate counts and code).

## Resolved 2027-01-01

1. Confirmed the pre-fix `Keyword Analysis & Urgency Scoring` node's two independently-written
   keyword lists (`extractKeywords()`'s broader `keywordCategories` vs. `calculateBasicUrgency()`'s
   own narrower inline checks) by reading `L1-VERIFICATION.md`'s own quoted `jsCode` and
   cross-checking it against `git show 4bd9a74:scripts/regulatory-intel/workflow.dev.json`.
2. Confirmed the post-fix condition (`keywordMatches.enforcement`/`keywordMatches.fraud`) by reading
   the CURRENT `workflow.dev.json` on disk directly.
3. Confirmed via `git diff 4bd9a74 d80ad57 -- scripts/regulatory-intel/workflow.dev.json` that the
   commit touches exactly the function signature, its two conditionals, and the one call site, and
   via `git show d80ad57 --stat` that the only other file touched is the new `L1-VERIFICATION.md`
   doc.
4. Independently re-derived the 411/3/408/9/0 figures this session via a direct `psql` query plus a
   Python re-implementation of both function versions against the real stored `title`/`content`
   text at `localhost:5431/mycroft_intelligence` — got an exact match to `L1-VERIFICATION.md`'s own
   reported figures, including the exact set of 9 corrected ids.
5. Ran a direct SQL sanity check confirming a nonzero count of rows where the broader category
   catches what the narrower score-boost check misses (12 for enforcement, 1 for fraud).
6. Confirmed via `git -C /Users/pranavijs/mycroft log fork/feature/regulatory-intelligence-hardening
   --oneline -3` (after `git fetch fork feature/regulatory-intelligence-hardening`) that `d80ad57`
   is already live on the fork remote, directly on top of `68f7c2f`.
7. Confirmed via `git -C /Users/pranavijs/mycroft status --short` that this session made no changes
   to the `mycroft` repo and ran no `git add`/`commit`/`push` there, beyond read-only
   `log`/`diff`/`status`/`show`/`fetch`: only the same two pre-existing, unrelated
   `package-lock.json` diffs (`Goal_Setting_System`, `Insider_Trading_System`) found untouched.

Gate P (narration review) on the SCRIPT/claims passed, and narration generated 2027-01-01 — see
`BEAT-SHEET.md`/`BUILD-LOG.md` for the render history.
