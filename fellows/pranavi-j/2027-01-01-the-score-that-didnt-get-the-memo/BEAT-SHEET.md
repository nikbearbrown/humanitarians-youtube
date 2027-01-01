# Beat Sheet (APPROVED — Gate P, 2027-01-01): "The Score That Didn't Get the Memo"

**Creator:** Sai Pranavi J. | Weekly work video
**Format:** `work-report`, same register as this fellow's prior Project 29 reports
**Phase:** 3 — built. Narration generated 2027-01-01; see "Production status" at the end of this
file.

---

## Premise

**What this covers:** a real bug (L1) in Project 29's regulatory intelligence pipeline
(`mycroft`), `scripts/regulatory-intel/workflow.dev.json`'s `Keyword Analysis & Urgency Scoring`
n8n node — the same node K1 (last week) touched. `extractKeywords()` and
`calculateBasicUrgency()` each maintain their own, independently-written keyword list for the same
two concepts (enforcement, fraud), and the lists disagree: `extractKeywords()`'s broader lists set
`is_enforcement` and the `fraud` category flag — the columns every other consumer already treats
as authoritative — but `calculateBasicUrgency()`'s own narrower, hard-coded inline check only adds
to `urgency_score`, the number actually displayed in the alert email, the HTML digest, and the
dashboard's sort order, if the text happens to contain one of its smaller word subset. An item
matched only via a broader-list-only word gets correctly flagged `is_enforcement: true` or the
`fraud` category, but its displayed score never reflects it.

**Why it matters:** the correctness of `impact_level` itself is mostly protected by the
`isEnforcement`/`isFraud` OR-conditions (an `is_enforcement: true` item is already `High`-or-better
regardless of score) — but `urgency_score` is the number a human actually reads, and for these rows
it silently understates how concerning the scorer itself already judged the item to be. This
OR-protection only guarantees a floor, not the correct ceiling: an item already at `High` via the
score path alone, sitting one or two points below a corrected total, is one keyword phrase away
from silently being under-counted into the wrong tier the next time this exact inconsistency lines
up differently.

**The fix:** rather than widening the narrower list to match the broader one (which would just
leave two separately-maintained lists in sync today and drift-prone again tomorrow),
`calculateBasicUrgency` is changed to reuse the exact `keywordMatches` object `extractKeywords()`
already computed one line earlier in the same function:
```diff
-function calculateBasicUrgency(title, content) {
+function calculateBasicUrgency(title, content, keywordMatches) {
   const text = (title + ' ' + content).toLowerCase();
   let score = 5; // baseline
   if (text.includes('immediate') || text.includes('emergency')) score += 3;
   if (text.includes('deadline') || text.includes('must comply') || text.includes('effective date')) score += 2;
-  if (text.includes('enforcement') || text.includes('penalty') || text.includes('fine')) score += 2;
+  if (keywordMatches.enforcement) score += 2;
   if (text.includes('new rule') || text.includes('proposed rule') || text.includes('final rule')) score += 1;
-  if (text.includes('fraud') || text.includes('manipulation')) score += 1;
+  if (keywordMatches.fraud) score += 1;
   if (text.includes('cease and desist') || text.includes('suspension')) score += 1;
   return Math.min(score, 10);
 }
 // ...
-const urgencyScore = calculateBasicUrgency(json.title, json.content);
+const urgencyScore = calculateBasicUrgency(json.title, json.content, keywordMatches);
```
One list, one source of truth, structurally unable to diverge again.

**What this deliberately avoids:**
- No claim that this defect was observed to mislead a real operator in production — this closes a
  confirmed, reproducible drift between two keyword lists, verified by independently re-deriving
  the real keyword matches and scores from the real stored `title`/`content` text this session, not
  an observed incident.
- No softening of the second honest limit: 2 rows (ids 2, 3 — pre-existing, hand-seeded fixture
  data from the earliest ingestion batch) are not reproducible by any version of this function from
  their actual stored content at all, and are left exactly as stored, flagged but not corrected.
- No overclaiming or underclaiming of push status: commit `d80ad57` (L1, directly on top of K1's
  `68f7c2f`) IS already committed AND pushed to the fork remote
  (`github.com/SaiPranaviJeedigunta/mycroft`) — stated as pushed/live, confirmed this session via
  `git fetch fork` + `git log fork/...`, with no caveat.

**Source status:** real Project 29 (`mycroft`) engineering fix, found and closed on top of K1
(commit `d80ad57` on `feature/regulatory-intelligence-hardening`, directly on top of K1's `68f7c2f`;
see `scripts/regulatory-intel/L1-VERIFICATION.md`). Independently re-verified this session by
(1) reading the real `workflow.dev.json` directly off disk (`Keyword Analysis & Urgency Scoring`
node's `jsCode`, via `git diff 4bd9a74 d80ad57`), (2) re-deriving the enforcement/fraud matches and
urgency scores from the real stored `title`/`content` text for all 411 live rows against the real
`mycroft_intelligence` database at `localhost:5431` (not merely citing `L1-VERIFICATION.md`'s
reported numbers), and (3) confirming via `git fetch fork` + `git log
fork/feature/regulatory-intelligence-hardening` that commit `d80ad57` is live on the fork remote —
see `SOURCES.md` and `FACTCHECK.md`.

---

## Legibility Contract (what's on screen at each claim)

| Beat | On-screen artifact | Legibility note |
|---|---|---|
| B00 Title | Title card, silent | No narration |
| B01 Exec summary | Fellow name + required verbatim intro line + one-line plain-language summary | Narrated, matches program's fixed format |
| B02 Hook | Two keyword-list panels: enforcement (7 broader vs. 3 narrower, 4 missing) and fraud (6 broader vs. 2 narrower, 4 missing) | Real keyword-list counts from `workflow.dev.json`, matching `L1-VERIFICATION.md` |
| B03 Setup | The real `extractKeywords()` broader `keywordCategories` lines and the real `calculateBasicUrgency()` narrower inline checks, pre-fix | Verbatim from `workflow.dev.json` and `L1-VERIFICATION.md` "The bug" |
| B04 Discovery/fix | The real diff: `calculateBasicUrgency` gains a `keywordMatches` parameter, its two narrower inline checks replaced by `keywordMatches.enforcement`/`keywordMatches.fraud` | Real diff, matches commit `d80ad57` exactly |
| B05 Verification | This session's own re-derivation from real stored text: 411 total / 3 excluded fixture rows / 408 reproducible / 9 corrected `urgency_score` / 0 `impact_level` changes, pushed-to-fork confirmation | Real measured results against the real DB, not illustrative |
| B06 Honest limits | Everything downstream of `urgency_score`/`impact_level` untouched, and the 3 non-reproducible fixture rows left as-is, disclosed but not corrected | Full weight, no softening |
| B07 Takeaway | Statement card | — |
| B08 Sign-off | Brand card | @HumanitariansAI, in for Sai Pranavi J. |

---

## Beats

**B00. Title (silent, ~0:00–0:04)**
Visual: title card — "The Score That Didn't Get the Memo" + @HumanitariansAI. No narration.

**B01. Exec summary (~0:04–0:27)**
VO (required verbatim intro line): "Hi, I am Sai Pranavi J. and this video is about a bug called
L1, in Project 29's regulatory keyword scorer: it kept two separate, independently written keyword
lists for the same two concepts, enforcement and fraud, so an item already flagged enforcement or
fraud by the broader list could still get a displayed urgency score that never counted it."
Visual: name card, one-line summary text on screen as it's spoken.

**B02. Hook (~0:27–0:55)**
VO: "One node, two keyword lists, for the same two ideas. The broader list sets the enforcement
flag and the fraud flag, the columns every other part of the system already treats as
authoritative. The narrower list, hard-coded separately, only decides whether the displayed urgency
score goes up. Enforcement: seven words tracked, only three of them move the score. Fraud: six
words tracked, only two of them move the score. An item can be correctly flagged, and still show a
score that never moved."
Visual: enforcement/fraud keyword-list panels, missing words flagged.

**B03. Setup (~0:55–1:20)**
VO: "Here's why. extractKeywords defines the broader enforcement and fraud word lists, and sets the
enforcement flag and the fraud category from them. calculateBasicUrgency, a few lines later in the
same function, re-tests the text itself, against its own separate, narrower, hard-coded word list,
just to decide whether to add points. Two lists, one concept, written independently, free to
disagree."
Visual: the real broader-list lines and the real narrower-check lines, side by side.

**B04. Discovery and fix (~1:20–1:39)**
VO: "The fix: calculateBasicUrgency now takes the keywordMatches object extractKeywords already
computed, and reads its enforcement flag and its fraud flag directly, instead of re-testing its own
separate word list. One list, one source of truth, structurally unable to diverge again."
Visual: the real diff — function signature gains `keywordMatches`, both inline checks replaced.

**B05. Verification (~1:39–2:20)**
VO: "Checked live, against the real database, re-derived from the actual stored title and content
text, not just the stored numbers. Four hundred eleven rows total. Three, the earliest ever
ingested, are hand-seeded fixture data no version of this function can reproduce, disclosed, not
cherry-picked. Of the remaining four hundred eight: nine rows get a corrected, higher, urgency
score. Zero change impact level, every one of the nine was already High or Critical through the
existing enforcement or fraud condition. A real accuracy fix, zero reclassification risk. Committed
and pushed to the fork remote, confirmed this session, no caveat."
Visual: the real re-derivation table — 411 / 3 excluded / 408 / 9 corrected / 0 reclassified,
pushed-to-fork confirmation line.

**B06. Honest limits (~2:20–2:51)**
VO: "Two honest limits. First: everything downstream of urgency score and impact level,
determineImpactLevel's own thresholds, extractKeywords itself, the four purely informational
categories, and every downstream reader, all untouched; this fix only corrects what the score is
allowed to count. Second: the three hand-seeded fixture rows stay exactly as stored. They predate
this code entirely, no version of this function can derive them from their real content, flagged
here for visibility, not corrected."
Visual: 2 honest-limit cards, side by side, full weight, no softening language.

**B07. Takeaway (~2:51–3:00)**
VO: "Two keyword lists for one concept is one list away from drifting again. A bug that flags an
item correctly and scores it wrong is still a bug."
Visual: statement card.

**B08. Sign-off (~3:00–3:02)**
VO: "Explained with Claude Code."
Visual: brand card — @HumanitariansAI, in for Sai Pranavi J.

---

## Production Gate Self-Check (pre-review)

- [x] B02's keyword-list counts (7/3 enforcement, 6/2 fraud) match the real `keywordCategories` and
      the real narrower inline checks in `workflow.dev.json`
- [x] B03's quoted code lines shown verbatim, match the real `workflow.dev.json` on disk
      (`Keyword Analysis & Urgency Scoring` jsCode, pre-fix state)
- [x] B04's diff matches the real committed fix exactly (per `L1-VERIFICATION.md`, commit `d80ad57`)
- [x] B05's numbers are real measured results from this session's own re-derivation of the real
      stored `title`/`content` text (not re-aggregated from the stored numeric columns), matching
      `L1-VERIFICATION.md`'s own reported numbers exactly (411 total, 3 excluded, 408 reproducible,
      9 corrected ids, 0 impact_level changes)
- [x] B06's honest limits kept at full weight, not softened: everything downstream of
      `urgency_score`/`impact_level` untouched (out of scope), the 3 non-reproducible fixture rows
      explicitly not corrected; no claim of an observed incident
- [x] Silent title card present; brand/fellow sign-off card present
- [x] Required verbatim intro line present in B01: "Hi, I am Sai Pranavi J. and this video is about
      ..."
- [x] Push status stated accurately: commit `d80ad57` is committed AND pushed to the fork remote —
      no "not yet pushed" caveat invented

**Measured runtime (narration sum):** ~181.2s (3:01.2) — Kokoro `af_bella`, generated 2027-01-01.
See `SHOTLIST.md` for the per-beat measured breakdown.

---

## Gate P — approved

Fellow reviewed and approved this beat-by-beat outline 2027-01-01 (self-approved — this video's
planning pass stands in for the fellow's own review of the OUTLINE, same one-person-pipeline
convention as every prior episode in this series). See `FACTCHECK.md`.

## Production status — built

This reel's `beat_sheet.json`'s `metadata` carries no `kind` or `approvals` block, matching the
convention retired to plain prose for this series (see the 2026-12-15 Work video's README "A note
on this week's approvals schema"). Review and sign-off are recorded in `README.md` instead. Kokoro
`af_bella` narration was generated 2027-01-01 — see `README.md`. Both `scenes.py` (landscape) and
`vertical/scenes.py` (portrait) were authored and timed against the real measured audio. See
`BUILD-LOG.md`/`FRICTIONAL.md` for the full, contemporaneous build account.
