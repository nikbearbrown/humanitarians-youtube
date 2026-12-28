# Frictional log: progress week 5 (2026-11-27 to 2026-12-03)

Entries are appended, never rewritten. This week is a backfill. Each entry was written on 2026-12-07 from the project work log, not at the time.

## 2026-11-27, pre-registration 0.3 and re-audit (backfill entry, written 2026-12-07)

**What I tried and expected.** I expected a small revision to METHOD_S.md and a clean re-audit, so the method could be frozen.

**Where it resisted and what I did next.** An independent read-only review of the analysis script found nine defects. Each was a case where a missing or undefined input was handled silently instead of stopping the analysis. All nine were fixed, with eight new audit cases. The first audit run, on the text before the review, was superseded and not reported. The whole audit was rerun on the final text, with the hash of the text and of five scripts in the header. The M1 criterion had failed the week before. It was loosened in writing, with the reason, and the text notes that the loosening came after an audit output existed.

**What AI tools or other people contributed.** An AI coding assistant revised the text and the scripts. An independent review agent found the nine defects. All nine findings were fixed. The first audit run was not used as the evidence for the freeze.

**What is understood and what is open.** Understood: a pass on the audit covers only the minimum grid of 129 cells. Open: the decisions in section S9.4, which needed my confirmation before any run.

## 2026-11-30, freeze, runs and primary result (backfill entry, written 2026-12-07)

**What I tried and expected.** I expected S either to find that learner-aligned errors hurt more at the same false-accept rate, or to show no large effect. The method fixed in advance what would count as each.

**Where it resisted and what I did next.**

- Before the freeze I checked that no S run, no run table and no signed-hash file existed. I confirmed the S9.4 decisions in chat and signed the hash. The freeze edit was two lines (status and version), checked with a diff against the audited text.
- Phase A was checked by a separate agent before phases B to D, as the method required. The controls passed. The gate was applied as written.
- The primary result was a small negative delta (-0.040) inside a Refuted verdict. The report calls the small effect fragile: the interval contains 0 under several reasonable alternatives, and SAT has the opposite sign.
- The independent check noted that the learner-correlated arm had a lower effective dose than the consistent arm (0.166 against 0.176). The report discusses it. The secondary analyses show the small effect is at least partly dose.
- A rule slip, disclosed. METHOD_S.md S7.1 says code for the other tables must be hashed and logged before the primary analysis. Only the headline code existed then. The other tables were written after the result was seen. They are labelled post-hoc and cannot change the verdict.

**What AI tools or other people contributed.** AI coding assistants ran the runs, wrote the analysis, the dashboard, the secondary-analysis script and the first draft of S_REPORT.md. An independent agent reimplemented the S5 analysis from the raw CSVs without reading the analysis code, and attacked the controls and the units. I chose the design (the primary contrast and the matching rule), confirmed the pre-registered decisions and signed the hash. The independent check matched 204 of 204 values.

**What is understood and what is open.** Understood: at matched round-1 false-accept rate, error structure did not add an effect of 0.20 or more in this toy testbed. Open: whether error structure matters for same-model judges and large learners (not tested), whether the small negative delta is anything but dose, and what the next experiment should be.

## How I used AI in this week

I used AI coding assistants and independent review agents to draft and check code and analysis. I made the design decisions, confirmed the pre-registered decisions in chat, and signed the pre-registration hash before any verifier-arm run.
