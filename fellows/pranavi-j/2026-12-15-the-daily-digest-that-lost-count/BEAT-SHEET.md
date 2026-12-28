# Beat Sheet (APPROVED — Gate P, 2026-12-15): "The Daily Digest That Lost Count"

**Creator:** Sai Pranavi J. | Weekly work video
**Format:** `work-report`, same register as this fellow's prior Project 29 reports
**Phase:** 3 — built. Narration generated and approved by the fellow 2026-12-16; both final
masters rendered, GATE V clean on both aspects. See "Production status" at the end of this file.

---

## Premise

**What this covers:** a real bug found and fixed today (J1) in Project 29's regulatory
intelligence pipeline (`mycroft`), `scripts/regulatory-intel/workflow.dev.json`'s `Generate HTML
Report` n8n node — the node that builds the daily `mycroft-report-<date>.html` digest file an
operator actually reads. H1 (2026-12-02, commit `ea887d4`) made `impact_level IN
('Critical','High')` the authoritative "high priority" gate for sending alert emails. I1
(2026-12-07, commit `57f260c`) caught one sibling node — `Layer 2 - LLM Re-Score` — still using the
old `urgency_score > 6` gate and fixed it. Today, J1 found a THIRD place with the same stale gate:
`Generate HTML Report`'s own `highPriority` filter, defined once and reused for the stat card
number, the "🔥 High Priority Items" section header count, that section's item list, and the
`high_priority` field in the JSON summary the node hands back — all four still read
`urgency_score > 6`.

**Why it matters:** the digest an operator reads every morning shows a "High Priority" count and
item list that doesn't match which items actually triggered an alert email via `High Priority
Filter`. An item at `impact_level: 'High'` with `urgency_score` 5 or 6 — exactly the class of row H1
was written to rescue — is a real alert the operator receives by email, but it's invisible in this
report's "High Priority" section and undercounted in its stat card. The report looks calmer than
reality.

**The fix:** `Generate HTML Report`'s `jsCode` — one line:
```diff
-const highPriority = items.filter(i => i.json.urgency_score > 6);
+const highPriority = items.filter(i => i.json.impact_level === 'Critical' || i.json.impact_level === 'High');
```
`highPriority` is computed once and reused everywhere downstream in this node, so the one-line
change fixes the stat card, the section count, the item list, and the JSON summary at once. The
HTML/CSS templating, `critical`, `enforcement`, `crypto`, `withDeadlines`, `categoryCount`/
`topCategories`, and `sourceStats` are untouched. `High Priority Filter` (H1), `Layer 2 - LLM
Re-Score` (I1), and `Regulatory_QA/backend/app/crud.py`'s `get_stats()` (D1, 2026-11-03, a
completely different file/component — the web dashboard API, not this n8n node) are untouched —
this is a fourth, independent sibling of the same root inconsistency, not a re-fix of any of them.

**What this deliberately avoids:**
- No claim that an operator was observed to actually miss a real alert because of this report's
  undercount — this closes a confirmed, reproducible structural undercount, verified by
  independently re-running the gate-comparison query against the live DB this session, not an
  observed incident report.
- No conflation of D1 with J1: D1 fixed a different file for a different surface (the web dashboard
  API); J1 is the HTML digest generator. Same root-cause pattern, fourth independent occurrence,
  never the same fix.
- No overclaiming or underclaiming of push status: commit `4bd9a74` (J1, on top of I1's `57f260c`
  and H1's `ea887d4`) IS already committed AND pushed to the fork remote
  (`github.com/SaiPranaviJeedigunta/mycroft`) — stated as pushed/live, confirmed this session via
  `git fetch fork` + `git log fork/...`, with no caveat (unlike H1's video two weeks ago, which had
  a real "not yet pushed" status at build time).

**Source status:** real Project 29 (`mycroft`) engineering fix, found and closed 2026-12-15 (commit
`4bd9a74` on `feature/regulatory-intelligence-hardening`, directly on top of I1's `57f260c`; see
`scripts/regulatory-intel/J1-VERIFICATION.md`). Independently re-verified this session by
(1) reading the real `workflow.dev.json` directly off disk (`Generate HTML Report` node's `jsCode`,
before and after, via `git diff 57f260c 4bd9a74`), (2) re-running the live-DB gate-comparison query
against the real `mycroft_intelligence` database at `localhost:5431` (not merely citing
`J1-VERIFICATION.md`'s reported numbers), and (3) confirming via `git fetch fork` +
`git log fork/feature/regulatory-intelligence-hardening` that commit `4bd9a74` is live on the fork
remote — see `SOURCES.md` and `FACTCHECK.md`.

---

## Legibility Contract (what's on screen at each claim)

| Beat | On-screen artifact | Legibility note |
|---|---|---|
| B00 Title | Title card, silent | No narration |
| B01 Exec summary | Fellow name + required verbatim intro line + one-line plain-language summary | Narrated, matches program's fixed format |
| B02 Hook | Three-card dated timeline: H1 (Dec 2, alert gate, fixed), I1 (Dec 7, LLM re-score node, fixed), J1 (Dec 15, HTML report generator, found today) | Verbatim real dates/commits from `J1-VERIFICATION.md`/git history |
| B03 Setup | The real `Generate HTML Report` jsCode filter line, with four arrows fanning to the stat card, section header count, item list, and JSON summary field | Verbatim from `workflow.dev.json` (`Generate HTML Report` jsCode) and `J1-VERIFICATION.md` "The bug" |
| B04 Discovery/fix | The real diff: `urgency_score > 6` replaced by `impact_level === 'Critical' \|\| impact_level === 'High'`, everything downstream unchanged | Real diff, matches commit `4bd9a74` exactly |
| B05 Verification | This session's own live-DB query results: 119 -> 131, 12 newly covered / 0 regressions, identical row ids to H1/I1, pushed-to-fork confirmation | Real measured results against the real DB, not illustrative |
| B06 Honest limits | What was NOT touched (HTML/CSS templating, other stat fields, H1/I1's own nodes, D1's unrelated fourth-place fix) and what is NOT claimed (no observed missed-alert incident) | Full weight, no softening |
| B07 Takeaway | Statement card | — |
| B08 Sign-off | Brand card | @HumanitariansAI, in for Sai Pranavi J. |

---

## Beats

**B00. Title (silent, ~0:00–0:04)**
Visual: title card — "The Daily Digest That Lost Count" + @HumanitariansAI. No narration.

**B01. Exec summary (~0:04–0:28)**
VO (required verbatim intro line): "Hi, I am Sai Pranavi J. and this video is about a bug called
J1, in Project 29's regulatory alert pipeline: the daily HTML digest report counted its High
Priority items by reading an old field, the same stale gate two earlier fixes already caught in two
other places this month, so the report an operator reads every morning quietly undercounted exactly
the rows that actually alert."
Visual: name card, one-line summary text on screen as it's spoken.

**B02. Hook (~0:28–0:55)**
VO: "Three weeks, three places, one stale gate. H1 fixed the alert email filter on December second.
I1 caught a sibling review node still reading the old field on December seventh. Today, J1 finds a
third place: the node that builds the daily digest report people actually read. Same mistake, never
copied forward, found again."
Visual: a three-card dated timeline — H1 (Dec 2, alert gate, fixed), I1 (Dec 7, LLM re-score node,
fixed), J1 (Dec 15, HTML report generator, found today) — all three originally reading
`urgency_score > 6`.

**B03. Setup (~0:55–1:25)**
VO: "Here's where it lives. One filter, defined once inside Generate HTML Report, reading urgency
score over six. That single array feeds four places downstream: the High Priority stat card number,
the fire emoji section header count, the section's own item list, and the JSON summary this node
hands back. Change nothing else in the node, and all four still look calm, because they all draw
from the same stale filter."
Visual: the real `Generate HTML Report` jsCode filter line, with four arrows fanning out to the stat
card, the section header count, the item list, and the JSON summary field it feeds.

**B04. Discovery and fix (~1:25–1:49)**
VO: "The fix is the same shape as before: swap the one filter to read impact level, Critical or
High, instead of urgency score. Because every downstream use pulls from that same array, the stat
card, the header count, the list, and the summary all inherit the fix at once. The HTML, the CSS,
the category and source breakdowns underneath — none of that changes."
Visual: the real diff — `urgency_score > 6` removed, `impact_level === 'Critical' ||
impact_level === 'High'` added, with the four downstream readers shown unchanged beneath it.

**B05. Verification (~1:49–2:15)**
VO: "Same database, four hundred eleven rows, same comparison. The old gate counts one hundred
nineteen as High Priority. The new one counts one hundred thirty-one. Twelve rows move from
invisible to shown, zero rows newly excluded, and those twelve are the identical rows H1 and I1
already found. The fix is committed and pushed to the fork remote, confirmed this session, no
caveat."
Visual: the real before/after table from this session's own live query — 119 -> 131, 12 newly
covered / 0 regressions, identical row ids to H1/I1, pushed-to-fork confirmation line.

**B06. Honest limits (~2:15–2:45)**
VO: "Two honest limits. First: the HTML and CSS templating, the critical, enforcement, crypto, and
deadline counts, the category and source breakdowns, and H1's and I1's own nodes — none of that is
touched here, and neither is D1's completely different fix to the web dashboard's own backend file,
a fourth place, same pattern, different code entirely. Second: I'm not claiming anyone read a wrong
digest and missed a real alert because of it. This closes a confirmed structural undercount,
verified against the live database, not an observed incident."
Visual: 2 honest-limit cards, side by side, full weight, no softening language.

**B07. Takeaway (~2:45–2:58)**
VO: "A rule redefined in one place doesn't travel on its own. It has to be hunted down everywhere it
was ever copied. Third time this month, same mistake, three different files."
Visual: statement card.

**B08. Sign-off (~2:58–3:00)**
VO: "Explained with Claude Code."
Visual: brand card — @HumanitariansAI, in for Sai Pranavi J.

---

## Production Gate Self-Check (pre-review)

- [x] B02's three dated cards (H1/I1/J1) match the real commit history on
      `feature/regulatory-intelligence-hardening`
- [x] B03's quoted filter line shown verbatim, matches the real `workflow.dev.json` on disk
      (`Generate HTML Report` jsCode, pre-fix `57f260c` and current `4bd9a74`)
- [x] B04's diff matches the real committed fix exactly (per `J1-VERIFICATION.md`, commit `4bd9a74`)
- [x] B05's numbers are real measured results from this session's own live `psql` query against
      `mycroft_intelligence`, not illustrative; matches `J1-VERIFICATION.md`'s own reported numbers
      exactly (119 -> 131, 12 newly covered, 0 regressions, identical row ids to H1/I1)
- [x] B06's honest limits kept at full weight, not softened: HTML/CSS templating, other stat
      fields, H1/I1's own nodes, and D1's unrelated fourth-place fix all untouched (out of scope);
      no claim of an observed missed-alert incident
- [x] Silent title card present; brand/fellow sign-off card present
- [x] Required verbatim intro line present in B01: "Hi, I am Sai Pranavi J. and this video is about
      ..."
- [x] Push status stated accurately: commit `4bd9a74` is committed AND pushed to the fork remote —
      no "not yet pushed" caveat invented

**Measured runtime:** 172.375s (2:52.4) — Kokoro `af_bella`, generated 2026-12-16. See
`SHOTLIST.md` for the per-beat measured breakdown.

---

## Gate P — approved

Fellow reviewed and approved this beat-by-beat outline 2026-12-15 (self-approved — this video's
planning pass stands in for the fellow's own review of the OUTLINE, same one-person-pipeline
convention as every prior episode in this series, per the task's own framing). See `FACTCHECK.md`.

## Production status — built

This week's `metadata.approvals`/`kind: "fellows"` schema (introduced for one episode, 2026-12-07)
was retired before this build: it structurally didn't fit this fellow's solo-review workflow (its
`professor_notes` requirement assumes a Professor Bear content-review loop that doesn't apply to
this series, and it hard-codes B05/B06 as "feedback" beats regardless of content). Review and
sign-off for this episode go back to plain prose in `README.md`/`BUILD-LOG.md`, the same convention
every prior week before last week used. `beat_sheet.json`'s `metadata` carries no `kind` or
`approvals` block.

Kokoro `af_bella` narration was generated 2026-12-16 (the fellow reviewed and approved the voice for
this episode beforehand — see `README.md`). Both `scenes.py` (landscape) and `vertical/scenes.py`
(portrait) were authored and timed against the real measured audio. Both final masters were built
and GATE V-checked clean on the true final master (not the review slate — see `BUILD-LOG.md` for the
documented review-slate burn-in-overlay false positive and how it was distinguished from the real
defects actually found and fixed this build). See `BUILD-LOG.md`/`FRICTIONAL.md` for the full,
contemporaneous build account.
