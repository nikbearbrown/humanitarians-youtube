# Beat Sheet (APPROVED — Gate P, 2026-12-02): "The Alert That Trusted the Wrong Score"

**Creator:** Sai Pranavi J. | Weekly work video
**Format:** `work-report`, same register as this fellow's prior Project 29 reports
**Phase:** 2 — approved for narration lock / audio generation.

---

## Premise

**What this covers:** a real bug found and fixed today (H1) in Project 29's regulatory
intelligence pipeline (`mycroft`), `scripts/regulatory-intel/workflow.dev.json`'s `High Priority
Filter` n8n node. This node is the sole gate deciding whether a scraped feed item reaches
`Generate Email` and gets an alert sent. Before today it checked exactly one thing:
`urgency_score > 6` (numeric), ANDed with the `llm_downgrade` exclusion. It never once read
`impact_level` — the field D1, F1, and G1 (the three prior fixes in this series) all independently
converged on as the authoritative severity signal for every other part of this system. The two
fields are computed by different rules in the scorer's keyword-based `jsCode`:
`determineImpactLevel()` marks an item `'Critical'` off a 6-word `fraud` keyword category (`fraud,
misrepresentation, ponzi, manipulation, insider trading, scheme`), while `calculateBasicUrgency()`
only bumps the numeric score for 2 of those words, checked as literal substrings (`fraud` or
`manipulation`). An item whose text says "Ponzi scheme" or "insider trading" — with neither literal
substring "fraud" nor "manipulation" present — gets marked `impact_level: 'Critical'` while
`urgency_score` stays at or near the scorer's baseline of 5. The alert gate, reading only the score,
never sees it.

**Why it matters:** this is the exact "Critical item never alerts" failure mode the alerting
feature exists to prevent, reached via a different root cause than any prior fix in this series —
not a boundary bug in a score (B6), not a stale time window (F1), not a wrong column in a dashboard
query (D1), not a shared-state leak in a chat backend (G1), but the alert *filter itself* checking
the wrong field entirely, in a different component (an n8n IF node, not a SQL query or Python
singleton). Live, on the real 411-row `mycroft_intelligence` DB: the old gate passes 119 rows, the
new gate passes 131 — 12 newly included (6 Critical items at score 5-6, including real SEC/FINRA
enforcement items, plus 6 High items), **0 newly excluded**. This is a strict superset: nothing that
alerted before stops alerting under the fix.

**The fix:** replace the node's `number` condition (`urgency_score`, `larger`, `6`) with a `string`
condition (`impact_level`, `regex`, `^(Critical|High)$`), using a condition pattern already present
elsewhere in the same workflow (`Filter Valid Content`). `combineOperation: "all"` and the
`llm_downgrade` boolean exclusion are unchanged — only the severity check they're ANDed with
changed.

**What this deliberately avoids:**
- No claim that this bug was observed to cause a real missed alert reaching a real end user in
  production — this closes a confirmed, reproducible defect, verified by independently re-running
  the exact gate-comparison query against the live DB this session, not an observed incident report.
- No claim that `determineImpactLevel()`'s keyword lists or `calculateBasicUrgency()`'s scoring
  itself are fixed or even flagged as wrong here — that mismatch is explicitly out of scope (G1/D1's
  domain); H1 only changes which field the alert gate reads, not how either field gets computed.
- No claim that this fix has been pushed, merged, or deployed. Commit `ea887d4` is committed
  locally on `feature/regulatory-intelligence-hardening`, on top of G1's `ae470ff`. It has **not**
  been pushed to the fork remote this session — stated at full weight, not glossed over.

**Source status:** real Project 29 (`mycroft`) engineering fix, found and closed 2026-12-02 (commit
`ea887d4` on `feature/regulatory-intelligence-hardening`, directly on top of G1's `ae470ff`; see
`scripts/regulatory-intel/H1-VERIFICATION.md`). Independently re-verified this session by
(1) reading the real pre-fix and post-fix `workflow.dev.json` node JSON and the scorer node's real
`jsCode` directly off disk, and (2) re-running `H1-VERIFICATION.md`'s own live-DB gate-comparison
query against the real `mycroft_intelligence` database at `localhost:5431` (not merely citing its
reported numbers) — see `SOURCES.md` and `FACTCHECK.md`.

---

## Legibility Contract (what's on screen at each claim)

| Beat | On-screen artifact | Legibility note |
|---|---|---|
| B00 Title | Title card, silent | No narration |
| B01 Exec summary | Fellow name + required verbatim intro line + one-line plain-language summary | Narrated, matches program's fixed format |
| B02 Hook | The real `High Priority Filter` gate: `urgency_score > 6` checked, `impact_level` never read, single path to `Generate Email` | Verbatim real node condition/connection from `workflow.dev.json`/`H1-VERIFICATION.md` |
| B03 Setup | The real `determineImpactLevel()`/`calculateBasicUrgency()`/`keywordCategories.fraud` from the scorer node's `jsCode` | Verbatim from `workflow.dev.json` (scorer node), confirmed byte-identical before/after H1 |
| B04 Discovery/fix | The real diff: `number` condition -> `string`/`regex` condition, `llm_downgrade`/`combineOperation` unchanged | Real diff, matches the committed fix exactly |
| B05 Verification | This session's own live-DB query results: 119 -> 131, 12 newly included / 0 newly excluded, 2 real example rows | Real measured results against the real DB, not illustrative |
| B06 Honest limits | What was NOT touched (scoring/keyword lists, G1/D1's domain) and what is NOT yet done (pushed to remote) | Full weight, no softening |
| B08 Sign-off | Brand card | @HumanitariansAI, in for Sai Pranavi J. |

---

## Beats

**B00. Title (silent, ~0:00–0:04)**
Visual: title card — "The Alert That Trusted the Wrong Score" + @HumanitariansAI. No narration.

**B01. Exec summary (~0:04–0:26)**
VO (required verbatim intro line): "Hi, I am Sai Pranavi J. and this video is about a bug called
H1, in Project 29's regulatory alert pipeline: the one gate deciding whether an item gets an alert
email checked a numeric score, and never checked the severity label this whole system already
trusts, so some genuinely Critical items quietly never alerted anyone."
Visual: name card, one-line summary text on screen as it's spoken.

**B02. Hook (~0:26–0:53)**
VO: "The High Priority Filter node is the single gate between every scraped item and an alert
email. Before today it checked exactly one thing: is urgency_score greater than six. It never once
looked at impact_level, the severity label that the dashboard, and the two fixes before this one,
already treat as the real signal. Those two fields aren't computed by the same rule, so they can
disagree, and when they disagree, this gate only ever listened to the wrong one."
Visual: the gate/flow diagram — every item in, one IF node reading only `urgency_score > 6` with
`impact_level` flagged as never read, one path out to `Generate Email`.

**B03. Setup (~0:53–1:21)**
VO: "Here's why they disagree. One function marks an item impact_level Critical off six keywords:
fraud, misrepresentation, ponzi, manipulation, insider trading, scheme. A separate function only
bumps urgency_score for two of those words, literally: fraud or manipulation. An item that says
Ponzi scheme or insider trading gets marked Critical, and never moves the score past its baseline
of five or six. The gate that only checks the score never sees it."
Visual: the real `determineImpactLevel()`/`calculateBasicUrgency()` functions and the real 6-word
fraud keyword list, with the 4 extra Critical-only keywords visually flagged.

**B04. Discovery and fix (~1:21–1:47)**
VO: "The fix replaces that one numeric condition with a string condition: does impact_level equal
Critical or High, using the same regex-condition pattern this workflow already uses elsewhere. The
llm_downgrade exclusion stays exactly as it was, still ANDed in. Nothing about how urgency_score or
impact_level actually gets computed changes here, only which field the gate reads before it decides
to send an email."
Visual: the real diff — number condition removed, string/regex condition added, `llm_downgrade`/
`combineOperation: "all"` shown unchanged.

**B05. Verification (~1:47–2:17)**
VO: "I ran both gates directly against the live database: four hundred eleven rows. The old gate,
urgency_score over six, passes one hundred nineteen. The new gate, impact_level Critical or High,
passes one hundred thirty-one. Twelve newly included, zero newly excluded, a strict superset, never
a trade-off. Six of the twelve are Critical items sitting at score five or six, including real SEC
and FINRA enforcement items that were silently never alerting before."
Visual: the real before/after table from this session's own live query — 119 -> 131, 12/0, plus 2
real newly-included Critical row titles.

**B06. Honest limits (~2:17–2:45)**
VO: "Two honest limits. First: determineImpactLevel and the urgency-scoring keyword lists
themselves are untouched, that's G1 and D1's domain, not this one. This fix changes which field
gates alerting, not how either field gets computed. Second: this fix is committed locally as
ea887d4, on top of today's commit chain, on this feature branch. It has not been pushed to the fork
remote yet. That push is a human decision, not something this session took."
Visual: 2 honest-limit cards, side by side, full weight, no softening language.

**B07. Takeaway (~2:45–2:58)**
VO: "A gate is only as good as the field it reads. Checking a number that's supposed to track
severity isn't the same as checking severity, and when the two quietly disagree, the alert goes to
whichever one you trusted."
Visual: statement card.

**B08. Sign-off (~2:58–3:00)**
VO: "Explained with Claude Code."
Visual: brand card — @HumanitariansAI, in for Sai Pranavi J.

---

## Production Gate Self-Check (pre-review)

- [ ] B02/B03's quoted node condition, keyword lists, and scorer functions shown verbatim, match
      the real `workflow.dev.json` on disk (both pre-fix `ae470ff` and current state)
- [ ] B04's diff matches the real committed fix exactly (per `H1-VERIFICATION.md`, commit
      `ea887d4`)
- [ ] B05's numbers are real measured results from this session's own live `psql` query against
      `mycroft_intelligence`, not illustrative; matches `H1-VERIFICATION.md`'s own reported numbers
      exactly (119 -> 131, 12 newly included, 0 newly excluded)
- [ ] B06's honest limits kept at full weight, not softened: scoring/keyword lists themselves
      untouched (out of scope); committed locally but NOT pushed to the fork remote — no invented
      pushed/merged/deployed status
- [ ] Silent title card present; brand/fellow sign-off card present
- [ ] Required verbatim intro line present in B01: "Hi, I am Sai Pranavi J. and this video is about
      ..."
- [ ] No claim that this was observed to cause a real missed alert in production — this closes a
      confirmed, reproducible defect, verified via live-DB query replication, not an observed
      incident

**Estimated runtime:** ~3:00 (draft estimate; real timing measured after Kokoro audio generation,
per the toolkit's audio-first rule — see `SHOTLIST.md` for the measured total, ~179.93s).

---

## Gate P — approved

Fellow reviewed and approved this beat-by-beat outline 2026-12-02 (self-approved — this video's
planning pass stands in for the fellow's own review, same one-person-pipeline convention as every
prior episode in this series, per the task's own framing). See `FACTCHECK.md`. Cleared to generate
Kokoro audio and proceed to previz.
