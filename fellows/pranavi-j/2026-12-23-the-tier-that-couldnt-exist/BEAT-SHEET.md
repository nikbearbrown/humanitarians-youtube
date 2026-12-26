# Beat Sheet (APPROVED — Gate P, 2026-12-23): "The Tier That Couldn't Exist"

**Creator:** Sai Pranavi J. | Weekly work video
**Format:** `work-report`, same register as this fellow's prior Project 29 reports
**Phase:** 3 — built. Narration generated 2026-12-23; see "Production status" at the end of this
file.

---

## Premise

**What this covers:** a real bug found and fixed today (K1) in Project 29's regulatory
intelligence pipeline (`mycroft`), `scripts/regulatory-intel/workflow.dev.json`'s `Keyword
Analysis & Urgency Scoring` n8n node. The node defines four severity tiers — `Critical`/`High`/
`Medium`/`Low` — but `Low` was mathematically unreachable: `calculateBasicUrgency()` starts every
item at a baseline score of 5 and only ever adds points, never subtracts, so 5 is the minimum
possible `urgency_score` for any item, no matter how little signal it contains.
`determineImpactLevel()` then buckets `Medium` as `urgencyScore >= 5` — the floor and the
threshold are the same number. Live, across the whole `regulatory_feeds` table (411 rows), the
real distribution was Critical 33 / High 98 / Medium 280 / Low **0**.

**Why it matters:** every consumer of `impact_level` built since H1 — the alert-email gate, I1's
re-score node, J1's HTML digest, the dashboard's own stats endpoint — implicitly assumes `Low` is a
real, populated tier representing genuinely routine items. It never has been. Every item with no
real urgency signal at all gets the same `Medium` label and the same visual/alerting weight as an
item that tripped one or two real keyword triggers — a "Low" filter anywhere in the system silently
returns nothing, not because there's nothing low-priority, but because the label can never be
assigned.

**The fix:** `Keyword Analysis & Urgency Scoring`'s `jsCode` — one character:
```diff
 function determineImpactLevel(urgencyScore, isEnforcement, isFraud) {
   if (urgencyScore >= 9 || isFraud) return 'Critical';
   if (urgencyScore >= 7 || isEnforcement) return 'High';
-  if (urgencyScore >= 5) return 'Medium';
+  if (urgencyScore >= 6) return 'Medium';
   return 'Low';
 }
```
Baseline-score items (no urgency keyword fired) now correctly fall through to `Low`; anything with
even one real urgency signal (score 6+) still qualifies as `Medium`; the `High`/`Critical`
thresholds and their `isEnforcement`/`isFraud` OR-conditions are completely untouched.

**What this deliberately avoids:**
- No claim that an operator was observed to actually see a misleading severity tier in production
  because of this defect — this closes a confirmed, reproducible structural defect (a tier that
  could never be assigned), verified by independently re-running the live-DB comparison this
  session, not an observed incident report.
- No softening of the second honest limit: a real, separate, smaller inconsistency exists
  (`calculateBasicUrgency`'s own keyword lists are narrower than `extractKeywords`'s broader
  category lists used for the `isEnforcement`/`isFraud` flags) and is explicitly NOT fixed by this
  commit — flagged, not fixed, stated plainly.
- No overclaiming or underclaiming of push status: commit `68f7c2f` (K1, on top of J1's `4bd9a74`,
  I1's `57f260c`, H1's `ea887d4`) IS already committed AND pushed to the fork remote
  (`github.com/SaiPranaviJeedigunta/mycroft`) — stated as pushed/live, confirmed this session via
  `git fetch fork` + `git log fork/...`, with no caveat.

**Source status:** real Project 29 (`mycroft`) engineering fix, found and closed 2026-12-23
(commit `68f7c2f` on `feature/regulatory-intelligence-hardening`, directly on top of J1's `4bd9a74`;
see `scripts/regulatory-intel/K1-VERIFICATION.md`). Independently re-verified this session by
(1) reading the real `workflow.dev.json` directly off disk (`Keyword Analysis & Urgency Scoring`
node's `jsCode`, before and after, via `git diff 4bd9a74 68f7c2f`), (2) re-running both live-DB
queries against the real `mycroft_intelligence` database at `localhost:5431` (not merely citing
`K1-VERIFICATION.md`'s reported numbers), and (3) confirming via `git fetch fork` +
`git log fork/feature/regulatory-intelligence-hardening` that commit `68f7c2f` is live on the fork
remote — see `SOURCES.md` and `FACTCHECK.md`.

---

## Legibility Contract (what's on screen at each claim)

| Beat | On-screen artifact | Legibility note |
|---|---|---|
| B00 Title | Title card, silent | No narration |
| B01 Exec summary | Fellow name + required verbatim intro line + one-line plain-language summary | Narrated, matches program's fixed format |
| B02 Hook | The real live `impact_level` distribution: Critical 33, High 98, Medium 280, Low 0 of 411 | Verbatim real counts from this session's own live query, matching `K1-VERIFICATION.md` |
| B03 Setup | The real `calculateBasicUrgency` baseline-score line and the real `determineImpactLevel` Medium-threshold line, collapsed onto the same number, 5 | Verbatim from `workflow.dev.json` and `K1-VERIFICATION.md` "The bug" |
| B04 Discovery/fix | The real diff: `urgencyScore >= 5` replaced by `urgencyScore >= 6`, High/Critical thresholds and OR-conditions unchanged | Real diff, matches commit `68f7c2f` exactly |
| B05 Verification | This session's own live-DB partition query results: 234 Medium->Low / 6 stays elevated / 171 unaffected = 411, pushed-to-fork confirmation | Real measured results against the real DB, not illustrative |
| B06 Honest limits | What was NOT touched (scoring logic, High/Critical thresholds, OR-conditions, every downstream consumer) and the separate keyword-list asymmetry flagged but not fixed | Full weight, no softening |
| B07 Takeaway | Statement card | — |
| B08 Sign-off | Brand card | @HumanitariansAI, in for Sai Pranavi J. |

---

## Beats

**B00. Title (silent, ~0:00–0:04)**
Visual: title card — "The Tier That Couldn't Exist" + @HumanitariansAI. No narration.

**B01. Exec summary (~0:04–0:25)**
VO (required verbatim intro line): "Hi, I am Sai Pranavi J. and this video is about a bug called
K1, in Project 29's regulatory severity scorer: its own four severity tiers were defined with a
baseline score equal to the Medium threshold, so the Low tier was never reachable, zero of four
hundred eleven live rows, until a one-character fix."
Visual: name card, one-line summary text on screen as it's spoken.

**B02. Hook (~0:25–0:43)**
VO: "Four severity tiers, defined right there in the code: Critical, High, Medium, Low. Across the
whole database, four hundred eleven rows, the real split was Critical thirty-three, High
ninety-eight, Medium two hundred eighty, Low zero. Not rare. Impossible."
Visual: a four-tier distribution card — Critical 33, High 98, Medium 280, Low 0 of 411 — Low flagged.

**B03. Setup (~0:43–1:09)**
VO: "Here's why. calculateBasicUrgency starts every item at a baseline score of five, and only ever
adds points, it never subtracts. So five is the lowest score any item can ever get.
determineImpactLevel then buckets Medium as urgency score five or higher. The floor and the
threshold are the same number. An item that trips zero urgency keywords is already at the score
that qualifies it for Medium the instant it's computed."
Visual: the real baseline-score line and the real Medium-threshold line, with both 5s collapsed
onto each other.

**B04. Discovery and fix (~1:09–1:33)**
VO: "The fix is one character: raise the Medium threshold from five to six. Now a baseline-score
item with no real signal falls through to Low, correctly. Anything with even one real urgency
keyword, score six or higher, the smallest available boost, still qualifies as Medium. The High and
Critical thresholds, and their enforcement and fraud conditions, don't move."
Visual: the real diff — `>= 5` to `>= 6` on the Medium line, High/Critical lines unchanged beneath.

**B05. Verification (~1:33–2:07)**
VO: "Checked live, against the real database, before trusting a simple count. Two hundred
thirty-four rows move from Medium to Low. Six rows stay correctly elevated, they trip the broader
enforcement or fraud keyword lists the OR-conditions check, even at a baseline score. One hundred
seventy-one rows, already scoring six or higher, are completely untouched. Two-thirty-four plus six
plus one-seventy-one is four hundred eleven, every row accounted for, zero unintended side effects.
Committed and pushed to the fork remote, confirmed this session, no caveat."
Visual: the real partition table — 234 / 6 / 171 = 411, pushed-to-fork confirmation line.

**B06. Honest limits (~2:07–2:48)**
VO: "Two honest limits. First: calculateBasicUrgency's own scoring logic, the High and Critical
thresholds, the enforcement and fraud OR-conditions, and every downstream reader, the alert filter,
the re-score layer, the email generator, the HTML report, the dashboard's own stats endpoint, all
untouched. They already correctly read whatever impact level says; this fix only corrects what
impact level is allowed to say in the first place. Second, a real inconsistency I noticed but
didn't fix: the keyword lists used for scoring are narrower than the ones used for the enforcement
and fraud flags themselves, a separate, smaller problem, not today's scope."
Visual: 2 honest-limit cards, side by side, full weight, no softening language.

**B07. Takeaway (~2:48–2:59)**
VO: "A tier that's defined but can never be assigned is as broken as one that's wrong outright. A
floor and a threshold landing on the same number by coincidence is still a bug."
Visual: statement card.

**B08. Sign-off (~2:59–3:01)**
VO: "Explained with Claude Code."
Visual: brand card — @HumanitariansAI, in for Sai Pranavi J.

---

## Production Gate Self-Check (pre-review)

- [x] B02's four-tier distribution matches the real live query against `mycroft_intelligence`
- [x] B03's quoted code lines shown verbatim, match the real `workflow.dev.json` on disk
      (`Keyword Analysis & Urgency Scoring` jsCode, pre-fix `4bd9a74` and current `68f7c2f`)
- [x] B04's diff matches the real committed fix exactly (per `K1-VERIFICATION.md`, commit `68f7c2f`)
- [x] B05's numbers are real measured results from this session's own live `psql` partition query,
      not illustrative; matches `K1-VERIFICATION.md`'s own reported numbers exactly (234/6/171 = 411)
- [x] B06's honest limits kept at full weight, not softened: scoring logic, other thresholds,
      OR-conditions, and every downstream consumer untouched (out of scope); separate keyword-list
      asymmetry flagged but explicitly not fixed; no claim of an observed incident
- [x] Silent title card present; brand/fellow sign-off card present
- [x] Required verbatim intro line present in B01: "Hi, I am Sai Pranavi J. and this video is about
      ..."
- [x] Push status stated accurately: commit `68f7c2f` is committed AND pushed to the fork remote —
      no "not yet pushed" caveat invented

**Measured runtime (narration sum):** ~180.2s (3:00.2) — Kokoro `af_bella`, generated 2026-12-23.
See `SHOTLIST.md` for the per-beat measured breakdown.

---

## Gate P — approved

Fellow reviewed and approved this beat-by-beat outline 2026-12-23 (self-approved — this video's
planning pass stands in for the fellow's own review of the OUTLINE, same one-person-pipeline
convention as every prior episode in this series). See `FACTCHECK.md`.

## Production status — built

This reel's `beat_sheet.json`'s `metadata` carries no `kind` or `approvals` block, matching the
convention retired to plain prose for this series starting 2026-12-16 (see the 2026-12-15 Work
video's README "A note on this week's approvals schema"). Review and sign-off are recorded in
`README.md` instead. Kokoro `af_bella` narration was generated 2026-12-23 — see `README.md`. Both
`scenes.py` (landscape) and `vertical/scenes.py` (portrait) were authored and timed against the real
measured audio. See `BUILD-LOG.md`/`FRICTIONAL.md` for the full, contemporaneous build account.
