# FACTCHECK — Multi-Head Models: When the Score and the Label Disagree

**Status: RESOLVED — 2026-12-02.** General AI/ML topic explainer, not a report of a live incident.
Confirmed distinct from this fellow's fourteen prior videos, with explicit disambiguation against
the two most topically adjacent (calibration; Goodhart's Law / proxy metrics). The ONE real-world
tie-in (B06) names a real, already-fixed bug (H1) from this week in a reference project, confirmed
by direct source read, not from a summary alone. The ONE quantified demo
(`verification/multihead_disagreement_demo.py`) is a real, reproducible local run over a toy
dataset, captured verbatim in `verification/demo_output.txt`.

## 1. Core mechanism — "two signals that usually agree but aren't constrained to" (B02, B04, B05)

**Claim:** a system that produces two outputs over the same input — a numeric score (regression-head
style) and a categorical label (classification-head style) — built from overlapping-but-different
underlying logic is correlated in typical/training data but not mathematically constrained to agree
on every input. Nothing enforces cross-signal consistency unless something explicit adds that
constraint (a shared/consistency loss term during training, a joint calibration step, or downstream
logic that checks both signals rather than trusting one in isolation).

**Status:** generically true and well-documented machine-learning/software-engineering knowledge.
Multi-task learning literature routinely discusses "head disagreement" or "inter-task
inconsistency" as a real, known phenomenon in models with shared trunks but independent output
heads — nothing in a standard multi-task architecture's loss function forces two heads' outputs to
agree with each other unless an explicit consistency term is added; absent that term, each head is
only ever trained to match its OWN label, never to match the other head. The same structural gap
exists in simpler, non-ML rule-based systems with two independently-maintained scoring rule sets
(exactly H1's shape). Not a claim about any specific vendor's current production model's behavior
being universal — it is illustrated with one real, reproducible local demo (see #4 below) plus one
real, already-fixed, named example (see #3 below).

## 2. The 3-question framework — "Name the Constraint / Trace the Logic / Gate on Both" (B03, B07)

**Claim:** three questions for auditing a two-signal (or multi-head) system:
1. Name the Constraint — is there anything (a shared loss term, a joint calibration step, an
   explicit reconciliation rule) that mathematically forces the two signals to agree, or do they
   just happen to agree on the data seen so far?
2. Trace the Logic — do the two signals come from genuinely different rules, keyword lists, feature
   subsets, or training objectives? If so, divergence isn't a maybe, it's a when.
3. Gate on Both — does the decision that matters check only one signal, or does it check both and
   reconcile disagreement explicitly instead of silently picking a favorite?

**Status:** this is this video's own original pedagogical framing (not a published external
standard; no citation implying one exists is made on screen or in narration). It is a reasonable,
internally consistent synthesis of a real, common failure pattern in systems with multiple
independently-computed signals (multi-task models, ensemble systems, rule-based scorers with
separate severity dimensions) — consistent with general machine-learning literature on multi-task
inconsistency and with ordinary software-engineering practice around validating redundant signals.
Framed on screen purely as "a test," never as an industry-standard or peer-reviewed framework.

## 3. Real-world tie-in — mycroft's H1, ALREADY FIXED (B06)

**Claim:** `mycroft`'s Project 29 regulatory-intelligence pipeline (`scripts/regulatory-intel/
workflow.dev.json`, the `High Priority Filter` node) gated alerting on a single numeric field,
`urgency_score > 6`, and never checked the independently-computed categorical `impact_level` field
— built from a BROADER fraud-keyword list than the narrower list that bumps `urgency_score`. An item
could be genuinely `impact_level: 'Critical'` while `urgency_score` sat at the scorer's baseline (5
or 6), below the gate, and never alert, with no error anywhere. Found and fixed THIS WEEK (H1): the
gate's numeric condition was replaced with a string condition on `impact_level` (regex
`^(Critical|High)$`), keeping the existing `llm_downgrade` exclusion and `combineOperation: "all"`
unchanged. Verified live against the real `mycroft_intelligence` database (411 rows): old gate
passes 119, new gate passes 131 — 12 newly included (6 real `Critical`-impact items at
`urgency_score` 5–6, 6 real `High`-impact items at the same range), 0 newly excluded — a strict
widening, not a tradeoff.

**Status — CONFIRMED by direct source read, not assumed from the brief:**
- Read `H1-VERIFICATION.md` (`/Users/pranavijs/mycroft/scripts/regulatory-intel/H1-VERIFICATION.md`)
  directly, in full, before writing this beat.
- The exact JSON diff (gate before/after), the 411-row live-DB comparison (119/131/12/0), the 12
  newly-included real SEC/FINRA/CFTC item titles, and the "what's NOT touched" scope note (the
  keyword-scoring logic itself, `llm_downgrade`, `Generate Email`, every other node) are all taken
  directly from that file, not paraphrased from a secondary summary.
- B06 frames this EXPLICITLY as "a real, already-fixed example from this week" — never as a live bug
  in mycroft, and never implying the fellow is currently debugging it. `mycroft/` is read-only
  reference for this entire build; no file inside it was modified.
- This is the SAME underlying bug a separate, sibling "work" video this week
  (`../2026-12-02-the-alert-that-trusted-the-wrong-score/`) reports in full engineering detail. This
  STEM video does not re-report the fix as new work, and this build never touched that sibling
  video's folder — confirmed by directory listing before and after this build.

## 4. The ONE quantified demo — `verification/multihead_disagreement_demo.py` (B04/B05 numbers)

**Claim (on screen, B04/B05):** over a 20-item toy dataset, a numeric-only gate (score > 6) and a
categorical signal (impact level, built from a broader keyword list) agree on 14/20 items (70%), but
on 6 items specifically constructed to trip the broader keyword list without tripping the narrower
one, the numeric gate misses all 6 while the categorical signal correctly flags them Critical/High —
and when the gate is changed to check both signals, it catches everything the old gate caught plus
all 6 edge cases, with zero newly excluded (a strict widening).

**Status:** backed by a real, reproducible local run. `verification/multihead_disagreement_demo.py`
defines two small, independent, deterministic functions (`urgency_score()`, a narrow-keyword-list
numeric signal; `impact_level()`, a broader-keyword-list categorical signal) over a 20-item toy
dataset (14 ordinary items + 6 constructed edge-case items), and prints real agreement counts and
real per-item gate results for both the numeric-only gate and the gate-on-both version.
`verification/demo_output.txt` captures one real run verbatim. All assertions in the script passed:
every ordinary item shows signal agreement, every constructed edge-case item shows the numeric-only
gate missing while the categorical signal flags it, and the gate-on-both version shows 0 newly
excluded. No number shown on screen is hypothetical or hand-written; every number traces directly to
this captured file. This is a from-scratch, deterministic toy illustration — NOT a claim that any
specific real ML model or vendor system behaves exactly this way; it is offered as a minimal,
reproducible illustration of the general mechanism, alongside the real, already-fixed H1 example
(#3) which grounds the mechanism in an actual production system.

## 5. Distinctness from this fellow's prior videos

This is a distinct topic from all fourteen prior videos in this series. Two require explicit
disambiguation because they sound adjacent:

- **Not calibration** (`2026-10-21-calibration-why-confidence-isnt-accuracy`) — calibration is about
  whether a SINGLE model's stated confidence matches its actual accuracy rate over many trials: one
  signal, checked against ground truth. This video is about TWO separate, independently-computed
  signals over the same input disagreeing with EACH OTHER. A model could be perfectly calibrated
  (its confidence numbers are trustworthy on average) and STILL have its score head and its label
  head disagree on a specific input, because calibration says nothing about cross-signal agreement.
  Read `2026-10-21-calibration-why-confidence-isnt-accuracy/README.md` directly before writing this
  beat sheet to confirm the distinction holds.
- **Not Goodhart's Law / proxy metrics** (`2026-11-04-goodharts-law-proxy-metrics`) — Goodhart's Law
  is specifically about a proxy metric breaking down UNDER OPTIMIZATION PRESSURE, once something
  starts gaming it. This video's mechanism has no optimization pressure and no adversary: the two
  signals are independently-computed and non-adversarial; they diverge simply because nothing ties
  them together, not because anyone (or anything) started optimizing against the proxy. Read
  `2026-11-04-goodharts-law-proxy-metrics/README.md` directly before writing this beat sheet to
  confirm the distinction holds.
- **Not shared state in singletons** (`2026-11-24-shared-state-in-singletons`) — that video's
  mechanism is object/process lifecycle (a reused instance silently carrying state across requests).
  This video has no lifecycle, reuse, or object-identity question anywhere: both signals are
  computed fresh and correctly every single time; the gap is that nothing reconciles two fresh,
  correct, independently-computed outputs with each other.

Both `2026-10-21-calibration-why-confidence-isnt-accuracy/README.md` and
`2026-11-04-goodharts-law-proxy-metrics/README.md` were read directly (not assumed from memory or
title alone) to confirm this framing before finalizing this beat sheet.

## 6. Verbatim accuracy check (on-screen code/JSON quote, B06)

The quoted JSON condition fragments in B06 (the pre-fix `"number": [{"value1":
"={{$json.urgency_score}}", "operation": "larger", "value2": 6}]` block and the post-fix `"string":
[{"value1": "={{$json.impact_level}}", "operation": "regex", "value2": "^(Critical|High)$"}]` block)
are copied verbatim from `H1-VERIFICATION.md`'s own diff of `workflow.dev.json`'s `High Priority
Filter` node, confirmed by direct read immediately before finalizing `scenes.py`. The 411/119/131/
12/0 figures are copied verbatim from the same source's verification table and prose. `mycroft/` was
read-only reference throughout; nothing inside it was modified by this build.
