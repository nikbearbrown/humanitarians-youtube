# FACTCHECK — Training-Serving Skew: When Two Copies of the Same Logic Quietly Disagree

**Status: RESOLVED — 2026-12-15.** This is a named, standard ML-engineering topic explainer, not a
report of a live incident. Every non-obvious claim below was verified by `WebSearch`/`WebFetch`
against a credible primary or near-primary source (Google's own Rules of Machine Learning, Google's
TensorFlow Data Validation documentation, Databricks' feature-store documentation, and Eugene Yan's
widely-cited feature-store engineering reference) rather than asserted from memory, per this video's
build requirement. The ONE real-world tie-in (B06) generalizes the formal concept to a real, already-
fixed bug (J1) from today in a reference project, confirmed by direct source read. The ONE quantified
demo (`verification/training_serving_skew_demo.py`) is a real, reproducible local run over a toy
dataset, captured verbatim in `verification/demo_output.txt`.

## 1. Core definition — "training-serving skew" is a named, standard term (B01, B02, B03)

**Claim:** training-serving skew is a real, named failure mode in production ML systems: a
difference between how a model performs on training data versus how it performs when serving live
predictions, most often because the SAME feature or logic is computed by two independent code paths
(one for training, one for serving) that are supposed to produce identical values but don't.

**Status: CONFIRMED against primary source.** Google's own "Rules of Machine Learning" (the canonical
public ML-engineering guide referenced across the industry) names this exact failure as **Rule #37,
"Measure Training/Serving Skew"**, and defines skew in that document as covering differences that can
appear "between the performance on the training data and the holdout data" and, more specifically,
performance differences between the training and serving environments on the *same* example. Rule #29
in the same document states the standard mitigation directly: **"The best way to make sure that you
train like you serve is to save the set of features used at serving time, and then pipe those
features to a log to use them at training time."** Source: `developers.google.com/machine-learning/
guides/rules-of-ml/` (fetched 2026-12-15; see SOURCES.md).

## 2. The three named skew types — schema skew / feature skew / distribution skew (B03 framework beat)

**Claim:** production ML tooling (Google's TensorFlow Data Validation, TFDV — part of the TFX
pipeline toolkit) names three distinct, non-overlapping kinds of training-serving skew that a real
audit should check separately:
1. **Schema skew** — the training and serving inputs don't conform to the same schema (a field
   present in one, missing or differently-typed in the other).
2. **Feature skew** — the *engineered* feature values differ between training and serving because
   the feature-engineering CODE differs between the two pipelines, even though the raw inputs agree.
3. **Distribution skew** — the statistical distribution of feature values seen at serving time has
   drifted from the distribution seen in the training data, even when the code computing the feature
   is identical (e.g. real traffic shifts, or a biased training sample).

**Status: CONFIRMED against primary source, verbatim definition for distribution skew.** TFDV's own
documentation states: **"TensorFlow Data Validation can detect distribution skew between training and
serving data. Distribution skew occurs when the distribution of feature values for training data is
significantly different from serving data."** The same page documents "Schema Based Example
Validation" (schema skew's detection mechanism: a schema both environments must satisfy, with
`default_environment()`/`in_environment()`/`not_in_environment()` used to express fields that are
legitimately only present in one environment, e.g. a label present at training time but absent at
serving time) as a separate, named capability from skew/drift detection. Source:
`tensorflow.org/tfx/guide/tfdv` (fetched 2026-12-15; see SOURCES.md). "Feature skew" as its own named
category (distinct wording: "Engineered data differs between training and serving... because feature
engineering code differs between training and serving, producing different engineered data") was
confirmed via Google's Machine Learning Crash Course production-ML-systems monitoring material,
surfaced in the same research pass (see SOURCES.md) — this video presents all three as TFDV's/Google's
own taxonomy, not as this video's own invention (contrast with last week's video, whose 3-question
framework WAS this video-maker's own original pedagogical synthesis — see #6 below for the explicit
disambiguation).

## 3. Common real-world causes (B02 hook, narrated, not independently quantified)

**Claim, stated narratively (not claimed as independently measured by this video beyond the one real
demo in #5):** training-serving skew commonly arises from: (a) different code paths — a feature
computed in a batch/offline pipeline (e.g. Spark or SQL) for training, reimplemented separately for
an online serving microservice; (b) different library/dependency versions between the training and
serving environments producing different outputs for the same inputs; (c) time-based features
computed differently relative to "now" at train time (a fixed historical/label timestamp) versus
serve time (live wall-clock time) — a point-in-time-correctness failure; (d) inconsistent null-
handling between the two implementations; (e) serving-time data that was not available, or not
captured, at training time (or vice-versa) — a "data availability asymmetry" that training/serving
code paths can silently paper over differently.

**Status:** these causes are well-documented, standard ML-engineering knowledge, consistent across
every source consulted in this research pass (Google's Rules of ML, TFDV docs, Databricks' feature-
store engineering blog, Eugene Yan's feature-store reference). Eugene Yan's own reference explicitly
lists, as a named pain point, **"Inconsistency between features used in training and serving, leading
to suboptimal model performance when deployed online"** and separately names point-in-time
correctness ("time travel") as the mechanism that "ensures that historical features and labels used
in offline training and evaluation don't have data leaks" — i.e., the train-time-vs-now distinction in
(c) above is the same mechanism this source calls data leakage when it fails. Source:
`eugeneyan.com/writing/feature-stores/` (fetched 2026-12-15; see SOURCES.md). No specific numeric
industry-wide prevalence statistic (e.g. "X% of production models affected") is asserted anywhere in
this video — a close secondary source surfaced such a figure during research, attributed to a
third-party report the research pass could not independently verify against its primary source, so it
is deliberately NOT used on screen or in narration (DOUBLE-CHECK LAW: unverifiable statistics are cut
rather than repeated).

## 4. Real-world defenses — feature stores, point-in-time correctness, monitoring, contract tests (B07)

**Claim:** real production ML systems guard against training-serving skew primarily by: (a) a shared
feature-computation library or service used identically by both the training and serving paths,
rather than two independent implementations; (b) a **feature store** — infrastructure that computes a
feature's value once and serves that same definition to both the offline/training path and the
online/serving path, with point-in-time-correct joins for historical training data; (c) monitoring
that explicitly diffs the statistical distribution of training-time features against live serving-time
features and alerts on divergence; (d) contract/consistency tests that assert the trained model
produces the same score given the same example in both the training and serving code paths.

**Status: CONFIRMED against primary sources.**
- **Feature store / shared computation:** Databricks' own feature-store documentation states: **"The
  definitions of features used to train a model must exactly match the features provided in online
  serving. When they don't match, training-serving skew is introduced, which can cause catastrophic
  and hard-to-debug model performance problems,"** and that a feature store lets a team **"define a
  feature transformation once, then calculate and serve its values consistently"** for both paths,
  explicitly stating: **"Transformation code is reused across environments preventing training-serving
  skew."** Source: `databricks.com/en/blog/what-is-a-feature-store` (fetched 2026-12-15).
- **Point-in-time correctness:** Eugene Yan's reference states the offline/training store provides
  "point-in-time correct views of the state of the world for each example used to train a model"
  (also called "time travel"), and quotes material attributed to Uber's Michelangelo feature platform
  team on the general principle: **"It is absolutely important to make sure that the data that you're
  using in real-time, at serving time... matches the data that is used at training."** (Quoted
  secondhand via Eugene Yan's piece, not independently verified against Uber's own original source by
  this research pass — attributed accordingly, never presented as this video's own direct reading of
  Uber's material.) Source: `eugeneyan.com/writing/feature-stores/` (fetched 2026-12-15).
- **Monitoring/distribution diffing:** TFDV's own stated purpose is exactly this: "TensorFlow Data
  Validation can detect distribution skew between training and serving data" by comparing statistics
  computed over each environment against a shared schema. Source: `tensorflow.org/tfx/guide/tfdv`.
- **Contract test framing ("same example, same score in both environments"):** directly grounded in
  Google's Rules of ML Rule #29/#37 material cited in #1 above (log serving-time features, replay them
  through the training-time code path, and check for divergence) — this video states the general
  practice narratively; it does not claim to have built or run an automated contract-test suite itself.
- A related, closely-aligned industry paper — Breck et al., **"The ML Test Score: A Rubric for ML
  Production Readiness and Technical Debt Reduction"** (Google, 2017) — is named on screen/in SOURCES
  as further reading for the general practice of writing explicit tests for training/serving data
  consistency, but this video does NOT quote a specific sentence from that paper verbatim: this
  research pass could not extract reliable verbatim text from the paper's PDF (a binary/compressed
  stream, not machine-readable text in this environment), so per DOUBLE-CHECK LAW no quotation marks
  are placed around any paraphrase of it anywhere in this video's narration, on-screen text, or this
  document — it is cited by title/author/year only, as a pointer for further reading, never quoted.

## 5. Real-world tie-in — mycroft's J1, ALREADY FIXED, as a generalized instance of the SAME failure
class training-serving skew formally names (B06)

**Claim:** `mycroft`'s Project 29 regulatory-intelligence pipeline
(`scripts/regulatory-intel/workflow.dev.json`) is this fellow's own running example, across several
weeks, of the general failure class training-serving skew is the formal ML name for: the SAME
underlying rule/logic — "is this item high priority?" — needed independently by multiple consumers,
each computing its own copy, with nothing enforcing that the copies stay identical. By 2026-12-15 this
one authoritative rule (`impact_level IN ('Critical','High')`, established 2026-12-02 as H1) had been
independently re-implemented in (at least) four separate places in this one pipeline: the
`High Priority Filter` alert-email gate (H1 itself — the authoritative, current implementation), the
`Layer 2 - LLM Re-Score` safety-check gate (fixed 2026-12-07 as I1, after it was found still running
the pre-H1 stale rule `urgency_score > 6`), the web dashboard's `get_stats()` API endpoint (fixed
earlier as D1, a different component), and the daily HTML digest's own "High Priority" stat
card/section/JSON-summary field inside the `Generate HTML Report` node (found and fixed TODAY,
2026-12-15, as J1 — also still running the pre-H1 stale rule). J1's own live-database comparison on
the real `mycroft_intelligence` table (411 rows): the old gate counts 119 rows as "high priority"; the
current rule counts 131; a 12-row gap, confirmed to be the identical 12 row IDs H1 and I1 already
reported — the report undercounts/omits exactly the rows that actually alert, making the daily digest
"look calmer than reality."

**Status — CONFIRMED by direct source read, not assumed from the brief:**
- Read `J1-VERIFICATION.md` (`/Users/pranavijs/mycroft/scripts/regulatory-intel/J1-VERIFICATION.md`)
  directly, in full, before writing this beat. The exact JS filter line before/after
  (`items.filter(i => i.json.urgency_score > 6)` → `items.filter(i => i.json.impact_level ===
  'Critical' || i.json.impact_level === 'High')`), the 411-row live-DB comparison (119/131/12/0), the
  "same 12 rows as H1/I1" cross-check by row id, and the "what's NOT touched" scope note (H1, I1, and
  D1 are each independent, untouched siblings of this same root inconsistency — J1 is explicitly
  documented as "a fourth, independent sibling," not a re-fix of any of them) are all taken directly
  from that file, not paraphrased from a secondary summary.
- B06 frames this EXPLICITLY as "a real, already-fixed example from today" — never as a live bug in
  mycroft, and never implying the fellow is currently debugging it. `mycroft/` is read-only reference
  for this entire build; no file inside it was modified.
- **Honest framing of the generalization:** J1 (and H1/I1/D1 before it) are NOT, strictly, a
  literal training-pipeline-vs-serving-pipeline split — they are four independent CONSUMERS of one
  shared business rule inside one data/reporting pipeline (an alert gate, an LLM re-scoring gate, a
  dashboard API, and a report generator), which is the SAME general shape training-serving skew
  formally names but in its broader form (see this video's own B02/B03 framing: "once per consumer of
  a shared concept," not only "once for training, once for serving"). This video states that
  generalization explicitly on screen and in narration — it never claims mycroft's pipeline literally
  has a separate ML training stage and ML serving stage for this specific rule, which would misstate
  the source. This matches the video brief's own instruction that training-serving skew is "once for
  training/offline computation, once for serving/online computation — or more generally, once per
  consumer of a shared concept."
- This real-world note is the SAME underlying system (mycroft's Project 29 regulatory-intel pipeline)
  this fellow's prior STEM video (`../2026-12-07-duplicated-gates-two-places-one-rule/`) also used as
  its own real-world note (there, I1 specifically) — this week's note updates to the newest finding
  (J1, today) and explicitly cites it as a running example across weeks, never re-presenting last
  week's I1 finding as if it were new.
- This build never read from or wrote to the SEPARATE sibling "work" video's folder this week
  (`../2026-12-15-the-daily-digest-that-lost-count/`, which reports J1 in full engineering detail) —
  confirmed by directory listing only (`ls -la`, to confirm the folder exists and to avoid colliding
  on it), never opened or read as content.

## 6. Distinctness from last week's "Duplicated Gates" video (explicit disambiguation, per task brief)

**Claim:** this video teaches a DIFFERENT concept from last week's STEM video
(`2026-12-07-duplicated-gates-two-places-one-rule`, "Duplicated Gates: When the Same Rule Lives in Two
Places"), even though both videos are illustrated, in part, by the same underlying mycroft pipeline.

**Status — confirmed by direct comparison of both videos' own BEAT-SHEET.md/FACTCHECK.md:** last
week's video taught a GENERAL software-engineering code-smell ("shotgun surgery" / duplicated-logic),
illustrated with last week's fellow-authored, original 3-question framework ("Name the Rule / Count
the Copies / Collapse to One Source") — a general software-engineering lens with no specific ML
vocabulary. THIS video teaches **training-serving skew** specifically: a NAMED, standard ML-engineering
term (Google Rules of ML Rule #37; TFDV's schema/feature/distribution skew taxonomy) with its OWN
vocabulary not used at all last week — **feature stores, point-in-time correctness, online/offline
parity, schema/feature/distribution skew** — and its own canonical failure causes specific to ML
pipelines (time-based features computed relative to a different "now" at train vs. serve time; data
available at serving time that wasn't available historically at training time; library/version
differences between training and serving environments) that have no equivalent in last week's generic
software-rule-duplication framing. This video's own framework beat (B03) is explicitly Google's/TFDV's
established taxonomy, not an invented one — the reverse of last week's video, whose framework WAS this
fellow's own original synthesis (see last week's own FACTCHECK.md #2, confirmed by direct read). The
on-screen disambiguation tag in B02 states this distinction explicitly, matching last week's own
disambiguation convention (see last week's FACTCHECK.md #5) applied in the other direction this week.

## 7. Verbatim accuracy check (on-screen code quote, B06)

The quoted JS filter line in B06 (`items.filter(i => i.json.urgency_score > 6)` and
`items.filter(i => i.json.impact_level === 'Critical' || i.json.impact_level === 'High')`) is copied
verbatim from `J1-VERIFICATION.md`'s own "The bug" / "The fix" sections, confirmed by direct read
immediately before finalizing `scenes.py`. The 411/119/131/12/0 figures are copied verbatim from the
same source's "Why this matters" table and "Verification" SQL/result. `mycroft/` was read-only
reference throughout; nothing inside it was modified by this build.
