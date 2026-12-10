# SOURCES — Why You Decide the Rules Before You See the Results

Two kinds of source, and nothing else:

1. **Center for Open Science (COS), "Preregistration"**, https://www.cos.io/initiatives/prereg
   (page and its on-page FAQ, read 2026-12-06). Every general claim about
   pre-registration rests on this page or is labelled INFERENCE below.
2. **Gomathy S., Mycroft insider-signals module**, `~/Brutalist/mycroft-work/insider-signals/`,
   committed files only, read with `git show`:
   `PRE_REGISTRATION.md` at commit **9a21a37** (2026-12-05) and `status.md` /
   `PRE_REGISTRATION.md` at HEAD **2c52d54** (2026-12-06) for the current state.
   The uncommitted working-tree changes (`.claude/hooks/*`) are not used.

**Not used:** Nosek, Ebersole, DeHaven & Mellor (2018), "The preregistration
revolution," PNAS. The paper could not be read (pnas.org 403; PMC served a
bot check; two other routes were not permitted in this session), so per the
author's instruction it is **not cited and nothing relies on it**. The OSF help
article (help.osf.io) was read but is not a COS initiative page; its
"time-stamped, read-only" wording was dropped from B04 for that reason.

## General claims (COS)

| Beat | Claim on screen / spoken | COS wording (verbatim, cos.io/initiatives/prereg) |
|---|---|---|
| B01, B04 | Pre-registration = writing the plan down before the study / data, and submitting it to a registry | "you're simply specifying your research plan in advance of your study and submitting it to a registry" |
| B02 | Many analyses of one data set; trying them inflates false positives | "the same data cannot be used to generate _and_ test a hypothesis", which "can happen unintentionally and reduce the credibility of your results"; planned hypothesis testing "Minimizes false positives" |
| B05 | Anything else is labeled exploratory | FAQ: if you need an unplanned analysis, "you are encouraged to still run those analyses" but these "must be labeled as exploratory or data-driven analyses" |
| B08 | Doesn't forbid exploring | FAQ: "Does preregistration mean that I can't do any unplanned analyses?" "No." … "preregistration does not prevent you from doing so"; "Exploratory analysis is very important for discovery and hypothesis generation." |
| B08 | Separate planned from unplanned | "Doing so helps to distinguish planned from unplanned work."; FAQ: "The central aims of preregistration are to distinguish confirmatory and exploratory analyses" |
| B08, B09 | Doesn't stop every change; makes changes visible / log every change | FAQ: "It is expected that most preregistered studies will have some changes."; "Start a Transparent Changes document"; "What is not okay is updating the registration after results of the initial analyses are known to shift the analyses." |
| B08 | Doesn't guarantee a true result | **INFERENCE.** COS never says it does; the nearest COS line is "Planning in advance is necessary but not sufficient for preserving diagnosticity." |

## Computed (executable evidence)

| Beat | Claim | How |
|---|---|---|
| B03 | P(at least one of 20 tests passes) = 1 − 0.95²⁰ ≈ 0.64; spoken "about a sixty-four percent chance" | `evidence/twenty_tests.py` → `evidence/twenty_tests.out.txt`: exact 0.641514; seeded simulation (seed 20261206, 100,000 runs) 0.6421. **INFERENCE (assumptions):** 20 *independent* tests, no real effect, α = 0.05 each; stated on screen. Real analyses on one data set are correlated, so the number is an illustration, not a property of any study. |
| B02 | 3 × 2 × 2 = 12 analyses | **Constructed illustration**, asserted in `scenes.py`. The branches (three scores, outliers kept/dropped, two tests) are invented examples of analytic choices, not from a source. |

## Constructed example

| Beat | Claim | Status |
|---|---|---|
| B05 | Study app / final exam score / two-sided t-test, α = 0.05, registered before any scores | **Constructed example** (labelled on screen). Not a real study. |

## Mycroft (PRE_REGISTRATION.md @ 9a21a37 unless noted)

| Beat | On screen / spoken | Source line |
|---|---|---|
| B06 | "wrote its first rules before any price existed"; "Nov 4–5, 2026 · Rules 1–6: before any price" | l.9 "First registered: 2026-11-04"; l.12–19 state at registration "**Not computed:** prices, returns, clusters, scores or labels"; Rules 2–5 (l.51–54) and 2a/6 (l.90–92) "before any prices, returns, clusters or scores were computed"; Rule 2b (2026-11-05, l.103–106) same wording. **INFERENCE (scope):** "Rules 1–6" includes 2a and 2b. |
| B06 | "every later rule before any return was viewed"; "Nov 9 – Dec 5 · Later rules: before any return was viewed · Rules 7–14, incl. commit 9a21a37" | Rules 7–8 (2026-11-09, l.117–118) "before any prices for the study's buys were fetched and before any returns were computed"; Rule 9 (2026-11-09, l.148–151) "before any returns were viewed" (per-buy returns computed that day, none viewed); Rules 10–11 (2026-11-13, l.173, l.217) "before any returns were viewed"; Rules 12–14 (2026-12-05, commit 9a21a37, l.231–234) "before any clusters, scores, labels or returns were computed or viewed … none has been viewed". The one amendment (Rule 8 denominator, 2026-11-13) also records "per-buy returns (not viewed)", and the Rule 13 clarifications at HEAD (2026-12-05) "before any returns were viewed". **INFERENCE (scope):** "every later rule" = Rules 7–14 plus that amendment and those clarifications. |
| B06, B09 | "Backtest: not yet run" / "Result: not yet tested" / "Mycroft's result isn't in yet" | `status.md` @ HEAD 2c52d54: "Next: G6 attestation … Rule 14 backtest"; G4 entry "no returns read". |
| B07 | "Then it locked in the backtest plan"; card "21-day abnormal return / Primary outcome" | Rule 14 table (l.341–346): "Primary outcome · mean 21-trading-day abnormal return (Rule 7)" |
| B07 | "one test"; "Two-sided test / Holm adjustment" | Rule 14: "Test · two-sided, null hypothesis: mean abnormal return = 0"; "p-values · unadjusted and Holm-adjusted" |
| B07 | "no changes after viewing returns"; "Frozen before viewing / Commit 9a21a37" | Rule 14: "Freeze · no rule changes after any return is viewed; a change after that is logged under Amendments and voids the backtest" |
| B08, B09 | "Mycroft logged one, with its reason"; "1 amendment (Rule 8, 2026-11-13), reason logged" | Amendments section (l.360–367): one entry, 2026-11-13, Rule 8 denominator, "Reason: …", "Decided by Gomathy S."; unchanged at HEAD (`git diff 9a21a37 HEAD` adds only the Rule 13 clarifications, which "state how Rule 13 was already implemented; no rule value changes"). |

### What the narration simplifies (labelled)

- **"one main outcome, one test"** (B07): Rule 14 registers one *primary* outcome (21-day) and one *secondary* (63-day), tested for 3 groups × 3 periods, with Holm-adjusted families. "One main outcome" is accurate for the primary; "one test" means one registered test type (two-sided, mean = 0), not a single p-value. **INFERENCE (simplification).**
- **B06 now says it in two parts** (author's correction, 2026-12-06): Rules 1–6 before any price existed; every later rule, including commit 9a21a37, before any return was viewed. Per-buy returns were computed on 9 Nov (Rule 9) but not viewed. The earlier line "before any price or return existed" was dropped because it did not hold for the later rules.
- **"Make every change visible"** (B08): visibility depends on the author logging the change; the registry/amendment log records what is logged. **INFERENCE.**
- **"Fix biased data"** was dropped from B08 to keep the column to COS-backed rows plus one labelled inference.

## On-screen disclosure

B01 and the B11 outro card, whole beat, soft ink inside title-safe: "Narration: AI voice (Kokoro)". The opening line "Hi, I am Gomathy…" is read by Kokoro `af_bella`, not recorded by Gomathy (FELLOWS-SUBMISSION.md: disclose AI narration).
