# Sources — The Score That Didn't Get the Memo

This is a real Project 29 (`mycroft`) engineering report, not a general topic explainer. Every
on-screen claim traces to this week's real fix in the repo, or to this session's own re-derivation
from real stored data, not an external source.

1. **`scripts/regulatory-intel/L1-VERIFICATION.md`** — this week's own write-up of the bug (L1):
   the root-cause mechanism (`extractKeywords()` and `calculateBasicUrgency()` each maintain their
   own, independently-written keyword list for the same two concepts — enforcement, fraud — and the
   lists disagree: the broader list sets `is_enforcement`/the `fraud` category flag, the columns
   every other consumer treats as authoritative, but the narrower inline check is all that moves
   `urgency_score`), the pre-fix/post-fix `jsCode` excerpt, the fix diff, and the verification
   narrative (411 rows total; 3 hand-seeded fixture rows (ids 2, 3, 4) not reproducible by any
   version of this function from their real content; of the 408 reproducible rows, 9 get a
   corrected higher `urgency_score` — ids 112, 153, 338, 347, 483, 555, 1008, 1028, 1093 — and 0
   change `impact_level`, since all 9 were already `High`/`Critical` via the pre-existing
   `is_enforcement`/`is_fraud` OR-conditions). Used verbatim in B02's list counts, B03's mechanism,
   B04's diff, and B05's re-derivation table.
2. **`scripts/regulatory-intel/workflow.dev.json`** (current/post-L1 state, commit `d80ad57`, read
   directly from disk this session, read-only) — the real `Keyword Analysis & Urgency Scoring`
   node's `jsCode`: `extractKeywords()`'s `keywordCategories.enforcement`/`.fraud` broader lists, and
   `calculateBasicUrgency()`'s corrected `if (keywordMatches.enforcement) score += 2;`/
   `if (keywordMatches.fraud) score += 1;` lines — quoted verbatim in B03/B04.
3. **`git diff 4bd9a74 d80ad57 -- scripts/regulatory-intel/workflow.dev.json`** (read-only, this
   session) — confirms the L1 commit touches exactly `calculateBasicUrgency`'s signature (adds a
   `keywordMatches` parameter), its two narrower inline checks (replaced by
   `keywordMatches.enforcement`/`keywordMatches.fraud`), and the one call site passing
   `keywordMatches` through, plus K1's already-landed `>= 6` Medium threshold — nothing else in the
   workflow file changed. **`git show d80ad57 --stat`** (read-only) confirms the only other file in
   the commit is the new `L1-VERIFICATION.md` doc — supporting B06's "everything downstream
   untouched" honest limit.
4. **This session's own live re-derivation against `localhost:5431/mycroft_intelligence`**
   (read-only, `SELECT`-only, no writes) — queried the real `title`/`content`/`urgency_score`/
   `impact_level`/`is_enforcement`/`keyword_matches->>'fraud'` for all 411 rows, then independently
   ported both the pre-L1 and post-L1 versions of `calculateBasicUrgency()`, plus
   `determineImpactLevel()` at the pre-K1 threshold that matches what's actually stored, to Python
   and re-ran them against the real text (not a re-aggregation of the already-stored numeric
   columns):
   - **408 of 411 rows reproduce their stored `urgency_score`/`impact_level` exactly**; the 3 that
     don't (ids 2, 3, 4) are confirmed — by reading their content directly — to contain none of the
     enforcement/fraud keywords that would explain their stored values under any version of this
     function, exactly matching `L1-VERIFICATION.md`'s disclosed hand-seeded-fixture set.
   - **9 of the 408 reproducible rows get a corrected (higher) `urgency_score`** (ids 112, 153, 338,
     347, 483, 555, 1008, 1028, 1093), **0 change `impact_level`** — an exact match to
     `L1-VERIFICATION.md`'s own reported figures.
   - A direct SQL sanity check also confirms a nonzero count of rows where the broader category
     catches what the narrower score-boost check misses: 12 rows with `is_enforcement = true` whose
     title+content lacks `enforcement`/`penalty`/`fine`; 1 row with the `fraud` category flag whose
     title+content lacks `fraud`/`manipulation`.
   Captured in `verification/l1_verification_output.txt`. Used verbatim in B02/B05.
5. **`feature/regulatory-intelligence-hardening`, commit `d80ad57`** ("L1: urgency_score now counts
   every keyword is_enforcement/is_fraud already count") — confirmed via `git log --oneline -3` to
   sit directly on top of K1's `68f7c2f`, read-only, this session. Confirmed PUSHED to the fork
   remote via `git fetch fork feature/regulatory-intelligence-hardening` + `git log
   fork/feature/regulatory-intelligence-hardening --oneline -3` (shows `d80ad57` as the remote tip).
   Named in B04/README as the closing, already-pushed commit — no "not yet pushed" caveat.
6. **`L1-VERIFICATION.md`'s "What's NOT touched"** — `determineImpactLevel()`'s thresholds (K1,
   already fixed), `extractKeywords()` itself, the `compliance`/`crypto`/`securities`/`derivatives`
   categories (informational tagging only, never fed into scoring), and every downstream consumer of
   `impact_level`/`urgency_score` — all explicitly named as untouched, used in B06. The 3
   hand-seeded fixture rows (ids 2, 3, 4) are left exactly as stored — named as a separate, smaller,
   explicitly-not-fixed-here item, used in B06's second honest limit.

No external (non-`mycroft`) sources used. No real third-party individual is implicated by name —
this video shows only aggregate counts and code, no row titles, matching this series' established
convention (id 153's title is quoted only in this session's own `verification/
l1_verification_output.txt` as a worked spot-check, not shown on screen).
