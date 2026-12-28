# Beat Sheet (APPROVED — Gate P, 2026-12-07): "The Review That Never Got the Memo"

**Creator:** Sai Pranavi J. | Weekly work video
**Format:** `work-report`, same register as this fellow's prior Project 29 reports
**Phase:** 2 — approved for narration lock / audio generation.

---

## Premise

**What this covers:** a real bug found and fixed today (I1) in Project 29's regulatory
intelligence pipeline (`mycroft`), `scripts/regulatory-intel/workflow.dev.json`. Last week's fix
(H1, 2026-12-02, commit `ea887d4`) changed the `High Priority Filter` node to gate alerting on
`impact_level IN ('Critical','High')` instead of `urgency_score > 6`, specifically to unlock 12
items (6 Critical, 6 High) that sat at baseline urgency score but were genuinely high-impact.
Nobody updated the sibling `Layer 2 - LLM Re-Score` node — the node that decides which alerting
items get an Ollama-based false-positive safety check before they go out. It still gated on the
pre-H1 condition, `urgency_score > 6`. Net effect: the exact same 12 items H1 unlocked now reach
the alert path (correct, per H1) but are never selected for LLM re-scoring — they fall through to
the `llm_reviewed: false, llm_downgrade: false` branch unconditionally. Since `High Priority
Filter`'s `llm_downgrade` exclusion can never fire for an item that was never reviewed, these 12
items became **structurally guaranteed to always alert**, with zero chance of ever being caught as
a keyword-scorer false positive — unlike every other alerting item, which gets the full safety
check.

**Why it matters:** the LLM re-score step exists specifically to stop keyword-misfire noise (an
incidental "fraud"/"Ponzi"/"insider trading" keyword match on an otherwise routine item) from
spamming alert emails. This stale gate silently carved out an exception for precisely the rows H1
just made alert-eligible — fraud/Ponzi/insider-trading keyword hits at borderline urgency scores,
the category *most* prone to keyword-match false positives — removing their one safety net at the
exact moment H1 made them newly alert-eligible. Live, on the real 411-row `mycroft_intelligence`
DB: the old re-score gate (`urgency_score > 6`) selects 119 rows for review; the rows that actually
alert post-H1 (`impact_level IN ('Critical','High')`) number 131 — a 12-row gap, exactly H1's own
12 newly-included rows, confirmed to be the same rows.

**The fix:** `Layer 2 - LLM Re-Score`'s `jsCode` — match the re-score gate to H1's alert gate:
replace `if (json.urgency_score > 6)` with `if (json.impact_level === 'Critical' || json.impact_level
=== 'High')`. Everything downstream of the condition (the Ollama call, the fail-open error
handling, the `llm_reviewed`/`llm_downgrade` fields written back) is untouched — only which items
enter the review branch changes.

**What this deliberately avoids:**
- No claim that this bug was observed to cause a real false positive to actually alert
  uncaught in production — this closes a confirmed, reproducible structural gap, verified by
  independently re-running the gate-comparison query against the live DB this session, not an
  observed incident report.
- No claim that `determineImpactLevel()`/`calculateBasicUrgency()` (G1/D1's domain) or
  `High Priority Filter` itself (H1's own fix) are touched, re-evaluated, or implicated here — this
  fix only changes which field the re-score node's OWN gate reads, mirroring a change H1 already
  made to a different node.
- No overclaiming of the push status: commit `57f260c` (I1, on top of H1's `ea887d4`) IS already
  committed AND pushed to the fork remote (`github.com/SaiPranaviJeedigunta/mycroft`) — stated as
  pushed/live, confirmed this session via `git fetch fork` + `git log fork/...`, not left as a
  "not yet pushed" caveat (unlike last week's H1 video, this is not an open item).

**Source status:** real Project 29 (`mycroft`) engineering fix, found and closed 2026-12-07 (commit
`57f260c` on `feature/regulatory-intelligence-hardening`, directly on top of H1's `ea887d4`; see
`scripts/regulatory-intel/I1-VERIFICATION.md`). Independently re-verified this session by
(1) reading the real `workflow.dev.json` directly off disk (`Layer 2 - LLM Re-Score` node's
`jsCode`, before and after, via `git diff ea887d4 57f260c`), (2) re-running the live-DB
gate-comparison query against the real `mycroft_intelligence` database at `localhost:5431` (not
merely citing `I1-VERIFICATION.md`'s reported numbers), and (3) confirming via `git fetch fork` +
`git log fork/feature/regulatory-intelligence-hardening` that commit `57f260c` is live on the fork
remote — see `SOURCES.md` and `FACTCHECK.md`.

---

## Legibility Contract (what's on screen at each claim)

| Beat | On-screen artifact | Legibility note |
|---|---|---|
| B00 Title | Title card, silent | No narration |
| B01 Exec summary | Fellow name + required verbatim intro line + one-line plain-language summary | Narrated, matches program's fixed format |
| B02 Hook | The two real sibling nodes: `High Priority Filter` (H1, already updated) and `Layer 2 - LLM Re-Score` (still on the old condition) | Verbatim real node names/condition from `workflow.dev.json`/`I1-VERIFICATION.md` |
| B03 Setup | The real mechanism: the 12 H1-unlocked items fall into the re-score node's unconditional "not reviewed" branch, so `llm_downgrade` can never fire for them | Verbatim from `workflow.dev.json` (`Layer 2 - LLM Re-Score` jsCode) and `I1-VERIFICATION.md` "Why this matters" |
| B04 Discovery/fix | The real diff: `urgency_score > 6` replaced by `impact_level === 'Critical' \|\| impact_level === 'High'`, everything downstream unchanged | Real diff, matches commit `57f260c` exactly |
| B05 Verification | This session's own live-DB query results: 119 -> 131, 12 newly covered / 0 regressions, exact parity with the 131 rows that alert | Real measured results against the real DB, not illustrative |
| B06 Honest limits | What was NOT touched (Ollama prompt/fail-open handling/output fields, `High Priority Filter` itself, scoring itself) and what is NOT claimed (no observed production incident) | Full weight, no softening |
| B07 Takeaway | Statement card | — |
| B08 Sign-off | Brand card | @HumanitariansAI, in for Sai Pranavi J. |

---

## Beats

**B00. Title (silent, ~0:00–0:04)**
Visual: title card — "The Review That Never Got the Memo" + @HumanitariansAI. No narration.

**B01. Exec summary (~0:04–0:26)**
VO (required verbatim intro line): "Hi, I am Sai Pranavi J. and this video is about a bug called
I1, in Project 29's regulatory alert pipeline: last week's fix changed which items get an alert
email, but nobody updated the sibling gate deciding which of those same items get a false-positive
safety check, so twelve items became permanently un-reviewable at the exact moment they started
alerting."
Visual: name card, one-line summary text on screen as it's spoken.

**B02. Hook (~0:26–0:53)**
VO: "Two nodes sit side by side in this pipeline. High Priority Filter decides who gets an alert
email. Layer 2, LLM Re-Score, decides who gets a safety check first — an Ollama model checking
whether a keyword match is a real event or just noise. Last week's fix changed what High Priority
Filter reads. Nobody touched Layer 2's own gate. It still reads the condition from before that fix
ever happened."
Visual: two sibling node panels side by side — `High Priority Filter` labeled "updated" in sage,
`Layer 2 - LLM Re-Score` labeled "unchanged" in crimson, both still reading their own copy of the
old condition shape.

**B03. Setup (~0:53–1:21)**
VO: "Here's what that means. Twelve items now alert because their impact level is Critical or
High. But Layer 2 still checks the old field, urgency score over six — and those same twelve items
sit right at the baseline, five or six. They fail that check, so they fall into the branch marked
not reviewed, every time, automatically. And the alert gate's own downgrade exclusion can only ever
fire for an item that was reviewed. These twelve are now structurally guaranteed to always alert,
with no safety net at all."
Visual: the real `Layer 2 - LLM Re-Score` jsCode condition and its two branches (reviewed vs.
`llm_reviewed: false, llm_downgrade: false`), with the 12 items' flow traced into the unconditional
branch.

**B04. Discovery and fix (~1:21–1:47)**
VO: "The fix matches Layer 2's gate to the one High Priority Filter already uses: does impact
level equal Critical or High, the same condition, in the same shape. The Ollama call, the
fail-open error handling, the fields it writes back — none of that changes. Only which items walk
into the review branch."
Visual: the real diff — `if (json.urgency_score > 6)` removed, `if (json.impact_level === 'Critical'
|| json.impact_level === 'High')` added, everything else in the node shown unchanged.

**B05. Verification (~1:47–2:17)**
VO: "I ran both gates directly against the live database: four hundred eleven rows, same as last
week. The old re-score gate passes one hundred nineteen. The new one passes one hundred
thirty-one — exact parity with the hundred thirty-one rows that actually alert. Twelve rows newly
covered, zero regressions: nothing that was reviewed before stops being reviewed."
Visual: the real before/after table from this session's own live query — 119 -> 131, parity with
131 alerting rows, 12/0.

**B06. Honest limits (~2:17–2:45)**
VO: "Two honest limits. First: the Ollama prompt, the fail-open handling, the fields it writes
back, High Priority Filter itself, and how impact level or urgency score actually get computed —
none of that is touched here. This is purely one gate catching up to a sibling that already
changed. Second: I'm not claiming this was caught causing a real false positive to slip through
in production. This closes a confirmed structural gap, verified against the live database, not an
observed incident."
Visual: 2 honest-limit cards, side by side, full weight, no softening language.

**B07. Takeaway (~2:45–2:58)**
VO: "When one gate's rule changes, every sibling gate reading a different field is still checking
something that quietly stopped being true. A fix that unlocks new alerts has to carry its safety
net with it."
Visual: statement card.

**B08. Sign-off (~2:58–3:00)**
VO: "Explained with Claude Code."
Visual: brand card — @HumanitariansAI, in for Sai Pranavi J.

---

## Production Gate Self-Check (pre-review)

- [ ] B02/B03's quoted node names and conditions shown verbatim, match the real
      `workflow.dev.json` on disk (`Layer 2 - LLM Re-Score` jsCode, pre-fix `ea887d4` and current
      `57f260c`)
- [ ] B04's diff matches the real committed fix exactly (per `I1-VERIFICATION.md`, commit
      `57f260c`)
- [ ] B05's numbers are real measured results from this session's own live `psql` query against
      `mycroft_intelligence`, not illustrative; matches `I1-VERIFICATION.md`'s own reported numbers
      exactly (119 -> 131, 12 newly covered, 0 regressions, parity with 131 alerting rows)
- [ ] B06's honest limits kept at full weight, not softened: Ollama prompt/fail-open
      handling/output fields, `High Priority Filter`, and scoring itself all untouched (out of
      scope); no claim of an observed production incident
- [ ] Silent title card present; brand/fellow sign-off card present
- [ ] Required verbatim intro line present in B01: "Hi, I am Sai Pranavi J. and this video is about
      ..."
- [ ] No claim that this was observed to cause a real missed false positive in production — this
      closes a confirmed, reproducible structural gap, verified via live-DB query replication, not
      an observed incident
- [ ] Push status stated accurately: commit `57f260c` is committed AND pushed to the fork remote —
      no "not yet pushed" caveat invented or carried over from last week

**Estimated runtime:** ~3:00 (draft estimate; real timing measured after Kokoro audio generation,
per the toolkit's audio-first rule — see `SHOTLIST.md` for the measured total).

---

## Gate P — approved

Fellow reviewed and approved this beat-by-beat outline 2026-12-07 (self-approved — this video's
planning pass stands in for the fellow's own review, same one-person-pipeline convention as every
prior episode in this series, per the task's own framing). See `FACTCHECK.md`. Cleared to generate
Kokoro audio and proceed to previz.
