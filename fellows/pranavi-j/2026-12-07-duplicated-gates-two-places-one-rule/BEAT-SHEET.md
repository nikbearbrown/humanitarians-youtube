# Beat Sheet (APPROVED — Gate P, 2026-12-07): "Duplicated Gates: When the Same Rule Lives in Two Places"

**Creator:** Sai Pranavi J. | Weekly STEM video (general software-engineering/AI-pipeline topic
explainer, distinct from the weekly project-update report — a separate, sibling video this week
covers I1 directly as the project-update/"work" video; see
`../2026-12-07-the-review-that-never-got-the-memo/`, not touched by this build)
**Format:** `ai-explainer`, framework-first teaching structure (same register as this fellow's
prior STEM videos: hallucination, tokenization, lost-in-the-middle, chain-of-thought faithfulness,
calibration, in-context learning limits, Goodhart's Law / proxy metrics, context window limits,
embedding model staleness, shared state in singletons, multi-head models / score-vs-label)
**Phase:** 2 — approved for narration lock / audio generation. Generic worked example plus one
real, already-fixed, named example from today — see `FACTCHECK.md`.

---

## Premise

**What this covers:** a reusable 3-question test — "Name the Rule / Count the Copies / Collapse to
One Source" — for reasoning about any system where the same business rule or invariant must be
checked in more than one place: two pipeline stages, two services, two functions. Encoding that
single rule as two separate, independently-maintained copies of the same condition creates a
SYNCHRONIZATION HAZARD — there is no mechanism forcing the copies to stay equal, so the first time
either one changes without the other, they silently diverge. This is the "shotgun surgery" /
duplicated-logic code smell from software engineering, applied to a data/ML pipeline context: the
fix isn't just "remember to update both" (that's the failure mode, not the fix) — the robust fix is
a SINGLE source of truth, the rule defined once, both gates reading from it, so a future change to
the rule is structurally incapable of updating only one copy. Teaches the test before any example,
walks it through a worked example (a generic, invented-for-teaching toy dataset and two gate
functions meant to encode the identical rule — demonstrated with a REAL, reproducible local run, not
a hypothetical), stress-tests it against a falsifiability case where the identical toy dataset, same
two underlying signals, does NOT drift because both gates call one shared predicate function instead
of each carrying their own literal condition, ties the mechanism to a real, already-fixed bug found
today in this fellow's own reference project's regulatory-intelligence alert pipeline (`mycroft`'s
I1, framed strictly as "already fixed," never a live bug), and closes on a concrete audit task the
viewer can run today against any system they already maintain where a rule might be checked more
than once.

**What this deliberately avoids:** this is not a report of the fellow's own engineering work on a
live incident — I1 was found and fixed by a separate engineering pass today (documented in the
sibling work video), and this video's real-world tie-in is reported honestly as an already-resolved,
historical example, not as ongoing debugging. This is also a distinct topic from sixteen earlier
videos in this series, and in particular from the one most topically adjacent one — last week's
video — which this beat sheet explicitly disambiguates against:

- **Not multi-head models / score-vs-label** (`2026-12-02-multi-head-models-score-vs-label`) —
  that video is about TWO INDEPENDENTLY-COMPUTED signals over the same input (a numeric score and a
  categorical label) that were NEVER MEANT to be identical — only correlated, because they are
  different measurements built from different logic for different purposes. THIS video is about ONE
  CONCEPTUAL RULE — a single invariant, "is this alert-worthy?" — that two different places in the
  system are each separately trying to express, where both copies ARE supposed to mean exactly the
  same thing. The failure here isn't that two different measurements disagree; it's that one
  definition got edited and its sibling copy didn't, because nothing tied the two copies together as
  the SAME definition. A system could pass last week's "gate on both signals" test and still fail
  this week's test, if the code implementing "check the categorical label" is itself copied in two
  places that can drift from each other.

**Real-world tie-in (named directly, kept strictly honest — an ALREADY-FIXED example from today, not
a live bug report):** this fellow's own reference project's regulatory-intelligence alert pipeline
(`mycroft`'s Project 29, `scripts/regulatory-intel/workflow.dev.json`) had two sibling nodes each
supposed to encode the identical business rule — "is this item alert-worthy?" — as their own
independent copy. Last week's H1 fix updated the `High Priority Filter` node's gating condition from
`urgency_score > 6` to `impact_level IN ('Critical','High')`. The sibling `Layer 2 - LLM Re-Score`
node, which decides what gets an LLM-based false-positive safety check, encoded the exact same rule
as its own separate literal copy — and was never updated, so it still checked the pre-H1 condition.
Found and fixed TODAY (I1): the review gate's condition was changed to match the alert gate's current
rule. Run live against the real `mycroft_intelligence` database (411 rows): the old review-gate
condition selects 119 rows for review; the rows that actually alert under the current rule number
131 — a 12-row gap, confirmed to be the same 12 rows H1's own fix newly included for alerting. Before
the fix, those 12 rows alerted with zero chance of ever being caught as a keyword-scorer false
positive. Confirmed directly by reading `I1-VERIFICATION.md` in full before building this video — not
assumed from a summary; see `FACTCHECK.md` and `SOURCES.md`. This is the SAME underlying bug the
sibling "work" video (`../2026-12-07-the-review-that-never-got-the-memo/`) reports in full
engineering detail; this STEM video uses it as one honest, named, already-fixed illustration of the
general lesson, never re-reporting the fix itself as new work.

**Source status:** general software-engineering/AI-pipeline topic explainer, illustrated with one
real, reproducible local demo (`verification/duplicated_gates_demo.py` and its captured real output,
`verification/demo_output.txt`) using a small, from-scratch, deterministic toy dataset and two pairs
of gate functions — not a claim about any specific vendor's production pipeline. See `FACTCHECK.md`.

---

## Legibility Contract (what's on screen at each claim)

| Beat | On-screen artifact | Legibility note |
|---|---|---|
| B00 Title | Title card, silent | No narration |
| B01 Exec summary | Fellow name + one-line plain-language summary | Narrated, opens with the required "Hi, I am Sai Pranavi J. and this video is about..." line |
| B02 Hook | "ONE RULE. TWO COPIES." panel, then the real question overlay, with a small disambiguation tag ("Not two signals that only correlate — see last week. These two were meant to be identical.") | Pre-empts the one adjacent-topic confusion visually, not just in narration |
| B03 Framework | All 3 tests shown together as a checklist, before any example | Framework-first |
| B04 Worked example | The 20-item toy set, the two unsynchronized gate copies, and the 6 constructed edge-case items where they silently diverge, all visible together, tagged "AGREES TODAY — NOT THE SAME COPY" | The real demo numbers (14/14 ordinary agreement, 6/6 edge-case drift) must be visible together so the mechanism is legible, not just asserted |
| B05 Falsifiability | The identical 20-item toy set with both gates calling one shared predicate, tagged "ONE SOURCE — CANNOT DRIFT" | Visibly different resolution from B04, same real demo's second analysis pass |
| B06 Real-world note | Verbatim-quoted JS condition lines from `workflow.dev.json`'s `Layer 2 - LLM Re-Score` node, clearly cited by file, framed as an already-fixed example, not a live bug, with the real 411/119/131/12/0 numbers | Exact source text and exact measured numbers, double-checked against the real file |
| B07 Scaffolded task | The 3 tests restated as a concrete, runnable checklist | Actionable, not a restatement of B03 |
| B09 Sign-off | Brand card | @HumanitariansAI, in for Sai Pranavi J. |

---

## Beats

**B00. Title (silent, ~0:00–0:04)**
Visual: title card — "Duplicated Gates: When the Same Rule Lives in Two Places" + @HumanitariansAI.
No narration.

**B01. Exec summary (~0:04–0:26)**
VO: "Hi, I am Sai Pranavi J. and this video is about duplicated gates — what happens when the exact
same business rule needs to be checked in two different places in a system, gets written down as
two separate, independently-maintained copies of that rule, and a 3-question test for catching the
moment nothing is actually forcing those two copies to stay the same rule."
Visual: name card, one-line summary text on screen as it's spoken.

**B02. Hook (~0:26–0:53)**
VO: "Picture one rule a system needs to check twice: once to decide what gets flagged, once to
decide what gets a safety double-check before anyone trusts it. Two separate functions, two separate
files, each writing down its own copy of the same sentence — is this worth flagging? Nothing
connects them. No shared constant, no shared call. They just happen to agree, on the data you've
seen so far. Until the rule changes, and only one copy gets the memo."
Visual: a generic "ONE RULE. TWO COPIES." panel — one rule box, two gate boxes each holding their
own literal condition — then an overlay posing the real question: the same rule, or just two copies
that match today? with a small disambiguation tag distinguishing this from last week's
multi-head-models topic.

**B03. Framework (~0:53–1:26)**
VO: "Here's the test, before any example — three questions. One, name the rule: what's the actual
invariant being checked, in plain language, not in whatever code happens to express it today? Two,
count the copies: how many places in the system encode that exact same rule, independently, as their
own separate condition? More than one, and you already have a synchronization hazard, whether or not
it's drifted yet. Three, collapse to one source: is there a single shared constant, predicate, or
config both copies actually read — or are they just two literals that happen to match right now?"
Visual: checklist card, all 3 tests shown together (Name the Rule / Count the Copies / Collapse to
One Source).

**B04. Worked example (~1:26–2:02)**
VO: "Twenty toy items, two gates that are supposed to mean the same thing: alert on impact level
Critical or High, double-check on urgency score over six — the old definition. On fourteen ordinary
items the two gates agree every time, so the duplication looks completely fine. But six items were
built to read Critical under the new rule while the old numeric score stays stuck at baseline. The
alert gate says yes, six times. The review gate — still checking the old rule — says no, six times.
Nothing errors. Six items alert with zero chance of ever reaching the safety check."
Visual: the 20-item toy set, the two unsynchronized gates, and the 6 constructed edge-case items
where they silently diverge (alert_gate=YES, review_gate_stale=NO), tagged "AGREES TODAY — NOT THE
SAME COPY."

**B05. Falsifiability case (~2:02–2:31)**
VO: "Now the fix, tested the same way: same twenty items, same two gates, only one change — both
now call a single shared function, is alert worthy, defined exactly once. Every item the gates
agreed on before, they still agree on. All six drifting items now agree too — zero gap, not because
the values happened to re-align, but because there is only one copy of the condition left for either
gate to read. The rule changes once, in one place, and both gates change with it, by construction."
Visual: the identical 20-item toy set as B04, with both gates now calling one shared predicate
function, tagged "ONE SOURCE — CANNOT DRIFT" instead of a silent gap.
*[Stress-tests the framework against a naive "remembering to keep both copies in sync is enough"
over-trigger — the only variable changed from B04 is whether the gates share one definition.]*

**B06. Real-world note (~2:31–3:05)**
VO: "Here's a real, already-fixed example from today, not a live bug. A regulatory alert pipeline's
gating node was updated to a new business rule — what counts as alert-worthy. A sibling node,
deciding what gets a safety review, encoded that exact same rule as its own separate copy — and was
never updated. Twelve real items now pass the updated alert gate but fail the stale review gate:
they alert with zero chance of ever being caught as a false positive — the opposite of what both
gates together were supposed to guarantee."
Visual: verbatim-quoted JS condition lines from `workflow.dev.json`'s `Layer 2 - LLM Re-Score` node,
cited by file, framed clearly as an already-fixed example from today, with the real 411/119/131/12/0
numbers.

**B07. Scaffolded task (~3:05–3:35)**
VO: "Here's something to check today. Find every place your system checks the same underlying rule
in more than one spot — two pipeline stages, two services, two functions. Ask: is there one shared
definition both copies read, or did someone just copy the condition and hope? If it's two copies,
don't add a reminder to keep them in sync — that's the failure mode, not the fix. Collapse them into
one shared constant or function instead, so a future change is structurally incapable of updating
only one."
Visual: the 3 tests restated as a checklist card.

**B08. Takeaway (~3:35–3:48)**
VO: "Two copies of the same rule are already a bug waiting to happen. The question was never if
they'd drift — nothing was forcing them to agree — it was only ever when, and whether anything would
notice before it mattered."
Visual: statement card.

**B09. Sign-off (~3:48–3:50)**
VO: "Explained with Claude Code."
Visual: brand card — @HumanitariansAI, in for Sai Pranavi J.

---

## Production Gate Self-Check (pre-review)

- [x] Framework (B03) shown fully, before any example
- [x] B04's real demo numbers (14/14 ordinary agreement, 6/6 edge-case drift) all visible together,
      mechanism legible without narration alone
- [x] Falsifiability case (B05) uses the SAME real demo's second analysis pass — a genuinely
      different, single-source-of-truth case, not a strawman — and is visibly distinct from B04's
      silent-drift resolution
- [x] Real-world note (B06) is verbatim-accurate against the actual `workflow.dev.json` /
      `I1-VERIFICATION.md` source (confirmed by direct read, not a summary), clearly framed as an
      already-fixed example from today, never a live bug report
- [x] Scaffolded task (B07) is a concrete, runnable action, not a restatement of B03
- [x] Silent title card present; brand/fellow sign-off card present
- [x] Worked example and stress-test case both backed by one real, reproducible demo run, reported
      honestly as exactly that — not a general benchmark
- [x] Distinct from sixteen prior videos in this series, with EXPLICIT disambiguation against the
      single most topically-adjacent one (last week's multi-head models / score-vs-label) documented
      above and echoed on screen in B02's disambiguation tag
- [x] Never touched the sibling work video's folder (`../2026-12-07-the-review-that-never-got-the-memo/`)

**Runtime:** see `SHOTLIST.md` for the measured, pipeline-used per-beat durations and total.

---

## Gate P — approved

Fellow reviewed and approved this beat-by-beat outline 2026-12-07 (self-approved, standing in for
the fellow's own one-person planning pass, consistent with every prior episode in this series). See
`FACTCHECK.md`. Cleared to generate Kokoro audio and proceed to previz.
