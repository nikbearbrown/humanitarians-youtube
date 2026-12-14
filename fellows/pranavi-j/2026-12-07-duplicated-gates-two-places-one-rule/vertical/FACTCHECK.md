# FACTCHECK — Duplicated Gates: When the Same Rule Lives in Two Places

**Status: RESOLVED — 2026-12-07.** General software-engineering/AI-pipeline topic explainer, not a
report of a live incident. Confirmed distinct from this fellow's fifteen prior videos, with explicit
disambiguation against the single most topically adjacent one (last week's multi-head models /
score-vs-label video). The ONE real-world tie-in (B06) names a real, already-fixed bug (I1) from
today in a reference project, confirmed by direct source read, not from a summary alone. The ONE
quantified demo (`verification/duplicated_gates_demo.py`) is a real, reproducible local run over a
toy dataset, captured verbatim in `verification/demo_output.txt`.

## 1. Core mechanism — "one rule, encoded as two unsynchronized copies, drifts" (B02, B04, B05)

**Claim:** when the same business rule or invariant needs to be checked in more than one place in a
system (two pipeline stages, two services, two functions), encoding it as two separate,
independently-maintained copies of the same condition creates a synchronization hazard — there is no
mechanism forcing the copies to stay equal, so the first time either one changes without the other,
they silently diverge. This is the "shotgun surgery" / duplicated-logic code smell from software
engineering, applied to a data/ML pipeline context.

**Status:** generically true and well-documented software-engineering knowledge. "Shotgun surgery"
(a single conceptual change requiring edits to many scattered places) and "duplicated logic" are
named code smells in the refactoring literature (e.g. Fowler, *Refactoring*) specifically because
every duplicate is a place the next change can forget to touch; nothing in having two independent
literal copies of a condition forces them to be edited together unless something external enforces
it (code review discipline, a lint rule, or — the only STRUCTURAL guarantee — a single shared
definition). Not a claim about any specific vendor's production pipeline being universal — it is
illustrated with one real, reproducible local demo (see #4 below) plus one real, already-fixed,
named example (see #3 below).

## 2. The 3-question framework — "Name the Rule / Count the Copies / Collapse to One Source" (B03, B07)

**Claim:** three questions for auditing any system where a rule might be checked more than once:
1. Name the Rule — what is the actual invariant being checked, in plain language, independent of
   whatever code currently expresses it?
2. Count the Copies — how many places in the system encode that exact same rule independently, as
   their own separate condition? More than one is already a synchronization hazard, whether or not
   it has drifted yet.
3. Collapse to One Source — is there a single shared constant, predicate function, or config value
   both copies actually read, or are they just two literals that happen to match today?

**Status:** this is this video's own original pedagogical framing (not a published external
standard; no citation implying one exists is made on screen or in narration). It is a reasonable,
internally consistent synthesis of a real, common failure pattern in systems with a rule checked in
more than one place (duplicated validation logic, duplicated gating conditions, duplicated business
rules across services) — consistent with standard software-engineering practice around the
single-source-of-truth / DRY (don't-repeat-yourself) principle. Framed on screen purely as "a test,"
never as an industry-standard or peer-reviewed framework.

## 3. Real-world tie-in — mycroft's I1, ALREADY FIXED (B06)

**Claim:** `mycroft`'s Project 29 regulatory-intelligence pipeline
(`scripts/regulatory-intel/workflow.dev.json`) had two sibling nodes that were each supposed to
encode the identical business rule — "is this item alert-worthy?" — as their own independent copy.
Last week's H1 fix updated the `High Priority Filter` node's gating condition from
`urgency_score > 6` to `impact_level IN ('Critical','High')`. The sibling `Layer 2 - LLM Re-Score`
node, which decides what gets an LLM-based false-positive safety check, encoded the exact same rule
as its own separate literal copy — and was never updated, so it still checked the pre-H1 condition
(`json.urgency_score > 6`). Found and fixed TODAY (I1): the review gate's condition was changed to
match the alert gate's current rule. Verified live against the real `mycroft_intelligence` database
(411 rows): the old review-gate condition selects 119 rows for LLM review; the rows that actually
alert under the current rule number 131 — a 12-row gap, confirmed to be the same 12 rows H1's own
fix newly included for alerting (6 Critical, 6 High). Before the fix, those 12 rows alerted with zero
chance of ever being caught as a keyword-scorer false positive.

**Status — CONFIRMED by direct source read, not assumed from the brief:**
- Read `I1-VERIFICATION.md` (`/Users/pranavijs/mycroft/scripts/regulatory-intel/I1-VERIFICATION.md`)
  directly, in full, before writing this beat.
- The exact JS condition before/after (`if (json.urgency_score > 6) {` →
  `if (json.impact_level === 'Critical' || json.impact_level === 'High') {`), the 411-row live-DB
  comparison (119/131/12/0), the "same 12 rows as H1" confirmation, and the "what's NOT touched"
  scope note (the Ollama prompt template, `detectTriggers()`, the fail-open error handling, the
  `llm_reviewed`/`llm_verdict`/`llm_downgrade` output fields, `High Priority Filter` itself) are all
  taken directly from that file, not paraphrased from a secondary summary.
- B06 frames this EXPLICITLY as "a real, already-fixed example from today" — never as a live bug in
  mycroft, and never implying the fellow is currently debugging it. `mycroft/` is read-only reference
  for this entire build; no file inside it was modified.
- This is the SAME underlying bug a separate, sibling "work" video this week
  (`../2026-12-07-the-review-that-never-got-the-memo/`) reports in full engineering detail. This STEM
  video does not re-report the fix as new work, and this build never touched that sibling video's
  folder — confirmed by directory listing before and after this build.
- Note on the on-screen code quote (B06): `I1-VERIFICATION.md` reproduces the `Layer 2 - LLM
  Re-Score` node's own `jsCode` verbatim (before and after); it does NOT reproduce the sibling `High
  Priority Filter` node's own JSON (that node's change is described narratively, attributed to H1).
  B06 therefore quotes only the `Layer 2 - LLM Re-Score` node's own before/after lines as code — never
  fabricating a `High Priority Filter` JSON fragment that isn't in the source.

## 4. The ONE quantified demo — `verification/duplicated_gates_demo.py` (B04/B05 numbers)

**Claim (on screen, B04/B05):** over a 20-item toy dataset, two gates that are each supposed to
encode the identical rule ("is this alert-worthy?") — one checking the current rule
(`impact_level` in Critical/High), one left as a stale, separate copy of the old rule
(`urgency_score > 6`) — agree on all 14 ordinary items, but on 6 items specifically constructed to
satisfy the new rule without satisfying the old one, the two gates disagree on every single one: the
item alerts, but is never reviewed. When both gates are rewritten to call one shared predicate
function instead of each carrying their own literal condition, the disagreement count drops to
0 of 20 — not because the underlying values changed, but because there is no second copy of the
condition left to diverge from the first.

**Status:** backed by a real, reproducible local run. `verification/duplicated_gates_demo.py`
defines two small, independent, deterministic signal functions (`urgency_score()`, a narrow-keyword
numeric signal; `impact_level()`, a broader-keyword categorical signal, mirroring I1's real root
cause) and three gate functions over a 20-item toy dataset (14 ordinary items + 6 constructed
edge-case items): `alert_gate()` and `review_gate_stale()` (Part 1, two unsynchronized literal
copies) and `alert_gate_fixed()`/`review_gate_fixed()` (Part 2, both calling the single shared
`is_alert_worthy()`). `verification/demo_output.txt` captures one real run verbatim. All assertions
in the script passed: all 14 ordinary items show gate agreement in both parts; all 6 edge-case items
show the alert/no-review gap in Part 1; the gap is exactly 0/20 in Part 2. No number shown on screen
is hypothetical or hand-written; every number traces directly to this captured file. This is a
from-scratch, deterministic toy illustration — NOT a claim that mycroft's actual code was refactored
this way (I1's real fix only changed the one stale condition, matching it to the current rule; it did
not introduce a shared-predicate abstraction in the live n8n workflow) — it is offered as a minimal,
reproducible illustration of the general mechanism and its general fix, alongside the real,
already-fixed I1 example (#3) which grounds the failure mode in an actual production system.

## 5. Distinctness from this fellow's prior videos

This is a distinct topic from all fifteen prior videos in this series. One requires explicit
disambiguation because it sounds directly adjacent:

- **Not multi-head models / score-vs-label**
  (`2026-12-02-multi-head-models-score-vs-label`) — that video is about TWO INDEPENDENTLY-COMPUTED
  signals over the same input (a numeric score and a categorical label) that were NEVER MEANT to be
  identical — only correlated, because they are different measurements built from different logic
  for different purposes. Nothing in that video's premise says the score and the label SHOULD agree;
  the lesson is that a decision gating on only one of two merely-correlated signals can miss what the
  other signal would have caught. THIS video is about ONE CONCEPTUAL RULE — a single invariant,
  "is this alert-worthy?" — that two different places in the system are each separately trying to
  express, where both copies ARE supposed to mean exactly the same thing. The failure here isn't that
  two different measurements disagree; it's that one definition got edited and its sibling copy
  didn't, because nothing tied the two copies together as the SAME definition. A system could pass
  last week's "gate on both signals" test (checking a numeric score AND a categorical label) and
  still fail this week's test, if the code implementing "check the categorical label" is itself
  copied in two places that can drift from each other. Read
  `2026-12-02-multi-head-models-score-vs-label/README.md` directly before writing this beat sheet to
  confirm the distinction holds; B02's on-screen disambiguation tag states it explicitly
  ("Not two signals that only correlate — see last week. These two were meant to be identical.").
- Also distinct from **shared state in singletons** (`2026-11-24-shared-state-in-singletons`,
  an object/process-lifecycle mechanism — a reused instance silently carrying state across requests
  — with no rule-duplication question at all) and from **Goodhart's Law / proxy metrics**
  (`2026-11-04-goodharts-law-proxy-metrics`, a proxy breaking down specifically UNDER OPTIMIZATION
  PRESSURE — this video's mechanism has no adversary and no optimization pressure; the two copies
  drift from ordinary, non-adversarial maintenance, not from anything gaming a metric).

`2026-12-02-multi-head-models-score-vs-label/README.md` was read directly (not assumed from title
alone) to confirm this framing before finalizing this beat sheet.

## 6. Verbatim accuracy check (on-screen code quote, B06)

The quoted JS condition lines in B06 (`if (json.urgency_score > 6) {` and
`if (json.impact_level === 'Critical' || json.impact_level === 'High') {`) are copied verbatim from
`I1-VERIFICATION.md`'s own "The fix" diff of the `Layer 2 - LLM Re-Score` node's `jsCode`, confirmed
by direct read immediately before finalizing `scenes.py`. The 411/119/131/12/0 figures are copied
verbatim from the same source's verification table and prose. `mycroft/` was read-only reference
throughout; nothing inside it was modified by this build.
