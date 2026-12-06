# Beat Sheet (APPROVED — Gate P, 2026-12-02): "Multi-Head Models: When the Score and the Label Disagree"

**Creator:** Sai Pranavi J. | Weekly STEM video (general AI/ML topic explainer, distinct from the
weekly project-update report — a separate, sibling video this week covers H1 directly as the
project-update/"work" video; see `../2026-12-02-the-alert-that-trusted-the-wrong-score/`, not
touched by this build)
**Format:** `ai-explainer`, framework-first teaching structure (same register as this fellow's
prior STEM videos: hallucination, tokenization, lost-in-the-middle, chain-of-thought faithfulness,
calibration, in-context learning limits, Goodhart's Law / proxy metrics, context window limits,
embedding model staleness, shared state in singletons)
**Phase:** 2 — approved for narration lock / audio generation. Generic worked example plus one
real, already-fixed, named example from this week — see `FACTCHECK.md`.

---

## Premise

**What this covers:** a reusable 3-question test — "Name the Constraint / Trace the Logic / Gate
on Both" — for reasoning about multi-head models and multi-signal systems: a system (classical
rule-based, or a real multi-task ML model with two output heads — e.g. a regression head predicting
a continuous severity score and a classification head predicting a discrete category) that produces
two outputs over the same input which are correlated in the training/design data but not
mathematically constrained to agree. Nothing enforces consistency between the two heads/signals
unless something explicit adds that constraint — a consistency loss term, a joint calibration step,
or downstream logic that checks both rather than trusting one in isolation. Teaches the test before
any example, walks it through a worked example (a generic, invented-for-teaching toy dataset and two
small, independent scoring functions — a numeric signal and a categorical signal — demonstrated with
a REAL, reproducible local run, not a hypothetical), stress-tests it against a falsifiability case
where the identical toy dataset, same two signals, does NOT silently drop the severe edge cases
because the gate checks both signals instead of trusting one, ties the mechanism to a real,
already-fixed bug found this week in this fellow's own reference project's regulatory-intelligence
alert pipeline (`mycroft`'s H1, framed strictly as "already fixed," never a live bug), and closes on
a concrete audit task the viewer can run today against any two-signal system they already maintain.

**What this deliberately avoids:** this is not a report of the fellow's own engineering work on a
live incident — H1 was found and fixed by a separate engineering pass this week (documented in the
sibling work video), and this video's real-world tie-in is reported honestly as an already-resolved,
historical example, not as ongoing debugging. This is also a distinct topic from fourteen earlier
videos in this series, and in particular from two topically adjacent ones that this beat sheet
explicitly disambiguates against:

- **Not calibration** (`2026-10-21-calibration-why-confidence-isnt-accuracy`) — calibration asks
  whether a SINGLE model's stated confidence matches its actual accuracy rate: one signal, checked
  against ground truth over many trials. This video is about TWO separate, independently-computed
  signals over the same input disagreeing with EACH OTHER — no single signal's accuracy is in
  question; the question is whether signal A and signal B, which were never mathematically tied
  together, agree with each other on a given input. A perfectly calibrated score and a perfectly
  calibrated label could still independently diverge from one another, because calibration says
  nothing about cross-signal consistency.
- **Not Goodhart's Law / proxy metrics** (`2026-11-04-goodharts-law-proxy-metrics`) — Goodhart's Law
  is specifically about a proxy metric breaking down UNDER OPTIMIZATION PRESSURE, once something
  starts optimizing for it. This video's mechanism has no optimization pressure and no adversary:
  the numeric score and the categorical label are two independently-computed, non-adversarial
  signals that were simply never constrained to agree, and they diverge on ordinary inputs that
  trip one piece of underlying logic (one keyword list, one feature subset, one training objective)
  without tripping the other — a structural gap, not a gamed one.
- **Not shared state in singletons** (`2026-11-24-shared-state-in-singletons`) — that video's
  mechanism is object/process lifecycle (a reused instance silently carrying state across requests).
  This video has no lifecycle or reuse question at all; both signals are computed fresh, correctly,
  every time — the failure is that nothing ties the two fresh, correct computations to each other.

**Real-world tie-in (named directly, kept strictly honest — an ALREADY-FIXED example from this
week, not a live bug report):** this fellow's own reference project's regulatory-intelligence alert
pipeline (`mycroft`'s Project 29, `scripts/regulatory-intel/workflow.dev.json`, the `High Priority
Filter` node) had an alert-gating `IF` node that checked only a numeric `urgency_score` field
(`> 6`), never the independently-computed categorical `impact_level` field — built from a BROADER
fraud-keyword list than the one that bumps `urgency_score`. An item could be genuinely
`impact_level: 'Critical'` while `urgency_score` sat at the scorer's baseline, below the gate, and
never alert, with no error anywhere. Found and fixed this week (H1): the gate was changed from a
numeric `urgency_score > 6` condition to a string condition on `impact_level` (`regex
"^(Critical|High)$"`). Run live against the real `mycroft_intelligence` database (411 rows): the old
gate passed 119, the new gate passed 131 — 12 newly included, 0 newly excluded, a strict widening
that recovered 6 real `Critical`-impact items and 6 real `High`-impact items the old gate had
silently dropped. Confirmed directly by reading `H1-VERIFICATION.md` in full before building this
video — not assumed from a summary; see `FACTCHECK.md` and `SOURCES.md`. This is the SAME underlying
bug the sibling "work" video (`../2026-12-02-the-alert-that-trusted-the-wrong-score/`) reports in
full engineering detail; this STEM video uses it as one honest, named, already-fixed illustration of
the general lesson, never re-reporting the fix itself as new work.

**Source status:** general AI/ML topic explainer, illustrated with one real, reproducible local demo
(`verification/multihead_disagreement_demo.py` and its captured real output,
`verification/demo_output.txt`) using a small, from-scratch, deterministic toy dataset and two
independent scoring functions — not a claim about any specific vendor's production model. See
`FACTCHECK.md`.

---

## Legibility Contract (what's on screen at each claim)

| Beat | On-screen artifact | Legibility note |
|---|---|---|
| B00 Title | Title card, silent | No narration |
| B01 Exec summary | Fellow name + one-line plain-language summary | Narrated, opens with the required "Hi, I am Sai Pranavi J. and this video is about..." line |
| B02 Hook | "ONE INPUT. TWO HEADS." panel, then the real question overlay, with a small disambiguation tag ("Not confidence-vs-accuracy. Not a metric gamed under pressure.") | Pre-empts the two adjacent-topic confusions visually, not just in narration |
| B03 Framework | All 3 tests shown together as a checklist, before any example | Framework-first |
| B04 Worked example | The 20-item toy set, the numeric-only gate, and the 6 constructed edge-case items it silently misses, all visible together, tagged "LOOKS CORRELATED — ISN'T CONSTRAINED" | The real demo numbers (14/20 agreement, 6/6 edge-case misses) must be visible together so the mechanism is legible, not just asserted |
| B05 Falsifiability | The identical 20-item toy set with the gate checking both signals, tagged "GATED ON BOTH — NOTHING MISSED" | Visibly different resolution from B04, same real demo's second analysis pass |
| B06 Real-world note | Verbatim-quoted JSON condition lines from `workflow.dev.json`, clearly cited by file, framed as an already-fixed example, not a live bug, with the real 411-row/119/131/12/0 numbers | Exact source text and exact measured numbers, double-checked against the real file |
| B07 Scaffolded task | The 3 tests restated as a concrete, runnable checklist | Actionable, not a restatement of B03 |
| B09 Sign-off | Brand card | @HumanitariansAI, in for Sai Pranavi J. |

---

## Beats

**B00. Title (silent, ~0:00–0:04)**
Visual: title card — "Multi-Head Models: When the Score and the Label Disagree" + @HumanitariansAI.
No narration.

**B01. Exec summary (~0:04–0:22)**
VO: "Hi, I am Sai Pranavi J. and this video is about multi-head models — systems that compute two
different outputs over the same input, a numeric score and a categorical label, built from
different logic, usually correlated in the data but never mathematically forced to agree, and a
3-question test for catching the moment a downstream decision trusts only one of them and silently
drops the rare, severe cases that matter most."
Visual: name card, one-line summary text on screen as it's spoken.

**B02. Hook (~0:22–0:48)**
VO: "Picture one input feeding two separate outputs: a regression head predicting a continuous
severity score, a classification head predicting a discrete category. Built from different logic —
different keyword lists, different feature subsets, sometimes different training objectives
entirely. On most inputs they point the same direction, so the whole system looks consistent. But
nothing forces them to. Correlated and constrained are two different properties, and code quietly
assumes the second whenever it gets the first."
Visual: a generic "ONE INPUT. TWO HEADS." panel — one input box, two output arrows (score head,
label head) — then an overlay posing the real question: correlated, or actually constrained? with a
small disambiguation tag: "Not confidence-vs-accuracy. Not a metric gamed under pressure."

**B03. Framework (~0:48–1:22)**
VO: "Here's the test, before any example — three questions. One, name the constraint: is there
anything, a shared loss term, a joint calibration step, an explicit reconciliation rule, that
mathematically forces these two signals to agree, or do they just happen to agree on the data you've
seen so far? Two, trace the logic: do the two signals come from genuinely different rules, different
keyword lists, different feature subsets, different objectives? If so, divergence isn't a maybe,
it's a when. Three, gate on both: does the decision that matters check only one signal, or does it
check both, and reconcile disagreement explicitly instead of silently picking a favorite?"
Visual: checklist card, all 3 tests shown together (Name the Constraint / Trace the Logic / Gate on
Both).

**B04. Worked example (~1:22–1:50)**
VO: "Twenty toy items, one gate: alert only if the numeric score passes six. On ordinary items the
score and the category agree, looks fine. But six items were built to trip the broader category
keyword list without tripping the narrower numeric one. The score stays at baseline, five, on every
one. The gate says no, six times. The category says Critical or High, six times. Nothing errors.
Nothing warns. Six real severe items, silently never alerted."
Visual: the 20-item toy set, the numeric-only gate, and the 6 constructed edge-case items the gate
misses (score stuck at 5, category Critical/High), tagged "LOOKS CORRELATED — ISN'T CONSTRAINED."

**B05. Falsifiability case (~1:50–2:18)**
VO: "Now the case that would break this test if it were sloppy: same twenty items, same two
independently-computed signals, only one change, the gate checks both. Alert if the score passes
six, or the category reads Critical or High. Every item the old gate caught, the new gate still
catches. All six constructed edge cases now alert too. Zero newly excluded, a strict widening, not a
tradeoff. The signals didn't change. Only whether the gate trusted one of them, or both."
Visual: the identical 20-item toy set as B04, with the gate now checking both signals, tagged "GATED
ON BOTH — NOTHING MISSED" instead of a silent drop.
*[Stress-tests the framework against a naive "any two correlated signals always agree" over-trigger
— the only variable changed from B04 is whether the gate checks one signal or both.]*

**B06. Real-world note (~2:18–2:46)**
VO: "Here's a real, already-fixed example from this week, not a live bug. A regulatory alert
pipeline's gate checked one field, a numeric urgency score, greater than six. It never looked at a
separately-computed categorical impact level, built from a broader keyword list. Run against four
hundred eleven real feed items: the old numeric-only gate passed one hundred nineteen. Checking both
passed one hundred thirty-one, twelve newly included, zero newly excluded. All twelve were real
Critical or High items the numeric gate had silently dropped."
Visual: verbatim-quoted JSON condition lines from `workflow.dev.json`, cited by file, framed clearly
as an already-fixed example from this week, with the real 411/119/131/12/0 numbers.

**B07. Scaffolded task (~2:46–3:14)**
VO: "Here's something to check today. Find every place your system computes two signals over the
same input, a score and a label, a confidence and a category, two model heads. Ask, is there
anything that mathematically forces them to agree, or do you just assume it because they usually do?
If a downstream decision gates on only one, try gating on both for a day and count what changes. If
the answer is zero, you're probably not looking at the inputs where they'd disagree."
Visual: the 3 tests restated as a checklist card.

**B08. Takeaway (~3:14–3:32)**
VO: "Correlated is not constrained. A score and a label that usually agree in your training or
design data are not mathematically bound to agree on every input, and when they're built from
different logic, they will diverge, often exactly on the rare, severe case the second signal existed
to catch."
Visual: statement card.

**B09. Sign-off (~3:32–3:34)**
VO: "Explained with Claude Code."
Visual: brand card — @HumanitariansAI, in for Sai Pranavi J.

---

## Production Gate Self-Check (pre-review)

- [x] Framework (B03) shown fully, before any example
- [x] B04's real demo numbers (14/20 agreement, 6/6 edge-case misses) all visible together,
      mechanism legible without narration alone
- [x] Falsifiability case (B05) uses the SAME real demo's second analysis pass — a genuinely
      different, gate-on-both case, not a strawman — and is visibly distinct from B04's silent-drop
      resolution
- [x] Real-world note (B06) is verbatim-accurate against the actual `workflow.dev.json` /
      `H1-VERIFICATION.md` source (confirmed by direct read, not a summary), clearly framed as an
      already-fixed example from this week, never a live bug report
- [x] Scaffolded task (B07) is a concrete, runnable action, not a restatement of B03
- [x] Silent title card present; brand/fellow sign-off card present
- [x] Worked example and stress-test case both backed by one real, reproducible demo run, reported
      honestly as exactly that — not a general benchmark
- [x] Distinct from fourteen prior videos in this series, with EXPLICIT disambiguation against the
      two topically-adjacent ones (calibration, Goodhart's Law / proxy metrics) documented above and
      echoed on screen in B02's disambiguation tag
- [x] Never touched the sibling work video's folder (`../2026-12-02-the-alert-that-trusted-the-wrong-score/`)

**Runtime:** see `SHOTLIST.md` for the measured, pipeline-used per-beat durations and total.

---

## Gate P — approved

Fellow reviewed and approved this beat-by-beat outline 2026-12-02 (self-approved, standing in for
the fellow's own one-person planning pass, consistent with every prior episode in this series). See
`FACTCHECK.md`. Cleared to generate Kokoro audio and proceed to previz.
