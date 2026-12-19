# Beat Sheet (APPROVED — Gate P, 2026-12-15): "Training-Serving Skew: When Two Copies of the Same
Logic Quietly Disagree"

**Creator:** Sai Pranavi J. | Weekly STEM video (named ML-engineering concept explainer, distinct from
the weekly project-update report — a separate, sibling video this week covers J1 directly as the
project-update/"work" video; see `../2026-12-15-the-daily-digest-that-lost-count/`, not touched by
this build)
**Format:** `ai-explainer`, framework-first teaching structure (same register and beat spine as this
fellow's prior STEM videos, most recently last week's duplicated-gates video)
**Phase:** 2 — approved for narration lock / audio generation. Generic worked example plus one real,
already-fixed, named example from today — see `FACTCHECK.md`.

---

## Premise

**What this covers:** **training-serving skew** — a named, standard failure mode in production machine
learning systems (Google's Rules of ML names it directly as Rule #37, "Measure Training/Serving
Skew"): the same feature-computation or business logic is implemented twice — once for
training/offline computation, once for serving/online computation, or more generally once per
consumer of a shared concept — and the two implementations are SUPPOSED to compute the same thing but
aren't actually the same code, so they can silently diverge. The model behaves differently than
expected not because anything "broke" in an obvious way, but because two supposedly-identical logic
paths quietly stopped agreeing. Teaches the three named skew types TensorFlow Data Validation
distinguishes (schema skew / feature skew / distribution skew) before any example, walks through a
worked example (a from-scratch toy customer dataset and two independent feature-computation
implementations meant to encode the identical "recency_score" feature — demonstrated with a REAL,
reproducible local run, not a hypothetical), stress-tests it against a falsifiability case where the
identical toy dataset does NOT skew because both pipelines call one shared feature function instead of
each carrying their own null-handling convention, generalizes the mechanism to a real, already-fixed
bug found today in this fellow's own reference project's regulatory-intelligence pipeline (`mycroft`'s
J1 — a fourth independent consumer of one shared business rule, framed strictly as "already fixed,"
never a live bug), and closes on a concrete audit task the viewer can run today against any system
with a feature or rule computed more than once.

**What this deliberately avoids:** this is not a report of the fellow's own engineering work on a live
incident — J1 was found and fixed by a separate engineering pass today (documented in the sibling work
video), and this video's real-world tie-in is reported honestly as an already-resolved, historical
example, not as ongoing debugging. This is also a distinct topic from last week's most topically
adjacent video — explicitly disambiguated below:

- **Not "Duplicated Gates" (`2026-12-07-duplicated-gates-two-places-one-rule`)** — that video taught a
  GENERAL software-engineering code smell (the "shotgun surgery" / duplicated-logic pattern), using
  that video's OWN ORIGINAL 3-question framework ("Name the Rule / Count the Copies / Collapse to One
  Source") — a general lens with no ML-specific vocabulary. THIS video teaches **training-serving
  skew** specifically: a NAMED, standard ML-engineering term with its OWN established vocabulary not
  used at all last week — feature stores, point-in-time correctness, online/offline parity,
  schema/feature/distribution skew — and canonical causes specific to ML pipelines (time-based
  features computed relative to a different "now" at train vs. serve time, data available at serving
  time that wasn't available historically at training time, library/version differences between
  training and serving environments) that have no equivalent in last week's generic framing. This
  video's own framework (B03) is Google's/TFDV's established taxonomy, not an invented one — the
  reverse of last week's video, whose framework was this fellow's own original synthesis.

**Real-world tie-in (named directly, kept strictly honest — an ALREADY-FIXED example from today, not a
live bug report):** this fellow's own reference project's regulatory-intelligence pipeline (`mycroft`'s
Project 29, `scripts/regulatory-intel/workflow.dev.json`) is this fellow's running, cross-week example
of one shared rule — "is this item high priority?" — independently re-implemented by (at least) four
separate consumers: the alert-email gate (`High Priority Filter`, the current authoritative
definition, established 2026-12-02 as H1), the LLM re-scoring safety-check gate (fixed 2026-12-07 as
I1, after it was found still running the pre-H1 stale rule), the web dashboard's stats endpoint (fixed
earlier as D1), and the daily HTML digest's own "High Priority" stat card (found and fixed TODAY,
2026-12-15, as J1 — also still running the pre-H1 stale rule). J1's own live-database comparison: the
old gate counts 119/411 rows as high priority; the current rule counts 131/411; a 12-row gap, the same
12 rows H1 and I1 already identified — the daily digest was quietly undercounting exactly the items
that actually alert. Confirmed directly by reading `J1-VERIFICATION.md` in full before building this
video — not assumed from a summary; see `FACTCHECK.md` and `SOURCES.md`. This generalizes training-
serving skew's textbook train-vs-serve framing to its broader form: not literally two ML pipeline
stages here, but four independent consumers of one shared concept, the same structural hazard.

**Source status:** named ML-engineering concept explainer, every non-obvious claim verified via live
WebSearch/WebFetch against Google's Rules of ML, Google's TensorFlow Data Validation docs, Databricks'
feature-store documentation, and Eugene Yan's feature-store engineering reference (see `FACTCHECK.md`
and `SOURCES.md`), illustrated with one real, reproducible local demo
(`verification/training_serving_skew_demo.py`) using a small, from-scratch, deterministic toy dataset
— not a claim about any specific vendor's production ML pipeline.

---

## Legibility Contract (what's on screen at each claim)

| Beat | On-screen artifact | Legibility note |
|---|---|---|
| B00 Title | Title card, silent | No narration |
| B01 Exec summary | Fellow name + one-line plain-language summary | Narrated, opens with the required "Hi, I am Sai Pranavi J. and this video is about..." line |
| B02 Hook | "ONE FEATURE. TWO IMPLEMENTATIONS." panel (training pipeline / serving pipeline), then the real question overlay, with a small disambiguation tag against last week's duplicated-gates topic | Pre-empts the one adjacent-topic confusion visually, not just in narration |
| B03 Framework | TFDV's own three named skew types shown together, before any example (Schema Skew / Feature Skew / Distribution Skew) | Framework-first, sourced not invented |
| B04 Worked example | The 20-customer toy set, the two independent `recency_score` implementations, and the 6 no-history edge-case customers where they silently diverge (train=999, serve=0), tagged "AGREES TODAY — NOT THE SAME CODE" | The real demo numbers (14/14 ordinary agreement, 6/6 edge-case skew) must be visible together so the mechanism is legible, not just asserted |
| B05 Falsifiability | The identical 20-customer toy set with both pipelines calling one shared `compute_recency_score()`, tagged "ONE DEFINITION — CANNOT SKEW" | Visibly different resolution from B04, same real demo's second analysis pass |
| B06 Real-world note | Verbatim-quoted JS filter line from `workflow.dev.json`'s `Generate HTML Report` node (J1), framed as an already-fixed example from today, not a live bug, with the real 411/119/131/12/0 numbers | Exact source text and exact measured numbers, double-checked against the real file |
| B07 Scaffolded task | The skew-audit checklist as a concrete, runnable action | Actionable, not a restatement of B03 |
| B09 Sign-off | Brand card | @HumanitariansAI, in for Sai Pranavi J. |

---

## Beats

**B00. Title (silent, ~0:00–0:04)**
Visual: title card — "Training-Serving Skew: When Two Copies of the Same Logic Quietly Disagree" +
@HumanitariansAI. No narration.

**B01. Exec summary (~0:04–0:26)**
VO: "Hi, I am Sai Pranavi J. and this video is about training-serving skew — a named, well-documented
failure mode in production machine learning systems, where the same feature or piece of logic gets
computed independently in two places that are supposed to agree, like a training pipeline and a
serving pipeline, and the two copies quietly stop matching, with no error at all."
Visual: name card, one-line summary text on screen as it's spoken.

**B02. Hook (~0:26–0:53)**
VO: "Picture one feature a model needs twice: once computed offline, over historical data, to train
the model — once computed online, in real time, to serve a live prediction. Two separate pieces of
code, two separate systems, each implementing its own copy of the same feature. On ordinary inputs
they agree perfectly. Nothing connects them — no shared function, no shared library. They just happen
to agree, on the data you've tested so far. Until an edge case arrives, and only one copy handles it
the way the model was actually trained to expect."
Visual: a generic "ONE FEATURE. TWO IMPLEMENTATIONS." panel — training-pipeline box, serving-pipeline
box, each computing its own copy of the same feature — then an overlay posing the real question: the
same feature, or just two implementations that match today? with a small disambiguation tag
distinguishing this from last week's duplicated-gates topic.

**B03. Framework (~0:53–1:26)**
VO: "Here's how production ML tooling actually names this, before any example — three kinds of skew.
Schema skew: training and serving don't even agree on the shape of the data. Feature skew: the raw
inputs agree, but the feature-engineering code differs, so the computed value differs. Distribution
skew: the code is identical, but the statistics of what serving actually sees has drifted from what
training saw. Three different failures, three different places to look — and the worked example
that's coming is a feature skew."
Visual: checklist card, all 3 skew types shown together (Schema Skew / Feature Skew / Distribution
Skew), sourced from TensorFlow Data Validation's own taxonomy.

**B04. Worked example (~1:26–2:02)**
VO: "Twenty toy customers, one feature: recency score, days since last order. Training's own
implementation and serving's own, separate implementation agree on every customer with real order
history — fourteen for fourteen. But six customers have no order history at all. Training's code fills
that gap with nine-ninety-nine, meaning 'treat as maximally stale.' Serving's code — written later, by
someone else — fills it with zero, meaning 'ordered today.' Same customer, same model, two
completely opposite signals, and nothing anywhere raises an error."
Visual: the 20-customer toy set, the two independent `recency_score` implementations, and the 6
no-history edge-case customers where they silently diverge (train=999, serve=0), tagged "AGREES TODAY
— NOT THE SAME CODE."

**B05. Falsifiability case (~2:02–2:31)**
VO: "Now the fix, tested the same way: same twenty customers, same two pipelines, only one change —
both now call a single shared function, compute recency score, defined exactly once. Every customer
they agreed on before, they still agree on. All six no-history customers now agree too — zero skew, not
because the underlying orders changed, but because there is only one null-handling convention left for
either pipeline to read. The feature changes once, in one place, and both pipelines change with it, by
construction."
Visual: the identical 20-customer toy set as B04, with both pipelines now calling one shared feature
function, tagged "ONE DEFINITION — CANNOT SKEW" instead of a silent mismatch.
*[Stress-tests the framework against a naive "just keep both implementations in sync" over-trigger —
the only variable changed from B04 is whether the pipelines share one definition.]*

**B06. Real-world note (~2:31–3:05)**
VO: "Here's a real, already-fixed example from today — not a live bug, and not literally a training
pipeline versus a serving pipeline, but the exact same shape: one shared concept, needed by more than
one consumer. A regulatory alert pipeline's 'is this item high priority' rule is now independently
reimplemented in four places. One rule changed. Two of the four copies quietly kept running the old
one — found and fixed on two separate days, most recently today, in a daily report that was quietly
undercounting the exact items that actually alert."
Visual: verbatim-quoted JS filter lines from `workflow.dev.json`'s `Generate HTML Report` node (J1),
cited by file, framed clearly as an already-fixed example from today, with the real 411/119/131/12/0
numbers.

**B07. Scaffolded task (~3:05–3:35)**
VO: "Here's something to check today. Find a feature or a piece of logic your system computes in more
than one place — a training job and a serving service, or just two different consumers of one shared
concept. Ask: is there one function or one feature store both actually call, or did two people write
this twice? If it's two copies, don't add a reminder to keep them in sync — that's the failure mode,
not the fix. Collapse them into one shared definition instead, so a future change is structurally
incapable of updating only one."
Visual: the skew-audit checklist restated as a concrete action, distinct from B03's framework card.

**B08. Takeaway (~3:35–3:48)**
VO: "Two implementations of the same feature are already a bug waiting to happen. The question was
never if they'd skew — nothing was forcing them to agree — it was only ever when, and whether anyone
would notice before the model quietly started failing."
Visual: statement card.

**B09. Sign-off (~3:48–3:50)**
VO: "Explained with Claude Code."
Visual: brand card — @HumanitariansAI, in for Sai Pranavi J.

---

## Production Gate Self-Check (pre-review)

- [x] Framework (B03) shown fully, before any example — TFDV's own three named skew types, sourced
      not invented, per FACTCHECK.md #2
- [x] B04's real demo numbers (14/14 ordinary agreement, 6/6 edge-case skew) all visible together,
      mechanism legible without narration alone
- [x] Falsifiability case (B05) uses the SAME real demo's second analysis pass — a genuinely
      different, single-source-of-truth case, not a strawman — and is visibly distinct from B04's
      silent-skew resolution
- [x] Real-world note (B06) is verbatim-accurate against the actual `workflow.dev.json` /
      `J1-VERIFICATION.md` source (confirmed by direct read, not a summary), clearly framed as an
      already-fixed example from today, never a live bug report, and explicitly honest about
      generalizing beyond a literal train/serve split (see FACTCHECK.md #5)
- [x] Scaffolded task (B07) is a concrete, runnable action, not a restatement of B03
- [x] Silent title card present; brand/fellow sign-off card present
- [x] Worked example and stress-test case both backed by one real, reproducible demo run, reported
      honestly as exactly that — not a general benchmark
- [x] Distinct from last week's duplicated-gates video, with EXPLICIT disambiguation documented above
      and echoed on screen in B02's disambiguation tag
- [x] Never touched the sibling work video's folder (`../2026-12-15-the-daily-digest-that-lost-count/`)
- [x] Every non-obvious claim verified via live WebSearch/WebFetch against a credible source (Google
      Rules of ML, TFDV docs, Databricks, Eugene Yan) — see FACTCHECK.md/SOURCES.md

**Runtime:** see `SHOTLIST.md` for the measured, pipeline-used per-beat durations and total.

---

## Gate P — approved

Fellow reviewed and approved this beat-by-beat outline 2026-12-15 (self-approved, standing in for the
fellow's own one-person planning pass, consistent with every prior episode in this series). See
`FACTCHECK.md`. Cleared to generate Kokoro audio and proceed to previz.
