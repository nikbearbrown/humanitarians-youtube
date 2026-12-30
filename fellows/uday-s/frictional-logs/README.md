# Frictional logs — market-sentiment pipeline

A frictional log is a short, dated, honest record of what was tried, where the
work resisted, what was done about it, and what was learned. It lives beside the
evidence it describes.

These cover the six steps of `market-sentiment-analysis-part-1` in
`nikbearbrown/mycroft`, written as each step was built.

| Date | Step | Merged in |
|---|---|---|
| 2026-08-27 | [Step 1 — verify provenance](./2026-08-27-step-1-verify-provenance.md) | [mycroft #23](https://github.com/nikbearbrown/mycroft/pull/23) |
| 2026-09-03 | [Step 2 — ingest declared inputs](./2026-09-03-step-2-ingest-declared-inputs.md) | [mycroft #37](https://github.com/nikbearbrown/mycroft/pull/37) |
| 2026-09-03 | [Step 3 — validate data shape](./2026-09-03-step-3-validate-data-shape.md) | [mycroft #37](https://github.com/nikbearbrown/mycroft/pull/37) |
| 2026-09-10 | [Step 4 — transform and quality check](./2026-09-10-step-4-transform-and-quality-check.md) | [mycroft #40](https://github.com/nikbearbrown/mycroft/pull/40) |
| 2026-09-10 | [Step 5 — run approved tools](./2026-09-10-step-5-run-approved-tools.md) | [mycroft #40](https://github.com/nikbearbrown/mycroft/pull/40) |
| 2026-09-17 | [Step 6 — produce human report](./2026-09-17-step-6-produce-human-report.md) | [mycroft #48](https://github.com/nikbearbrown/mycroft/pull/48) |
| 2026-09-25 | [Recipe promotion to RUNNABLE-SAMPLE, and the gate fixes](./2026-09-25-recipe-promotion-and-gate-fixes.md) | not yet merged upstream |
| 2026-10-02 | [Closing the DEFINE and APPROVE TODOs](./2026-10-02-closing-the-two-todos.md) | `8c13b87`, on the feature branch |
| 2026-10-09 | [Unhiding the step scripts from conformance](./2026-10-09-conformance-skip-list.md) | `fbd30b6`, on `fix/conformance-skip-list` |
| 2026-10-09 | [`.gitattributes` and manifest drift](./2026-10-09-gitattributes-and-manifest-drift.md) | same branch |
| 2026-10-15 | [Building the `snickerdoodle` CLI](./2026-10-15-snickerdoodle-cli.md) | `d85106b`, on `feat/snickerdoodle-cli` |
| 2026-10-15 | [The `check` verb](./2026-10-15-check-verb.md) | same branch |
| 2026-10-22 | [Gate records](./2026-10-22-gate-records.md) | `93485c4`, on `feat/gate-records` |
| 2026-10-30 | [Recipe lifecycle frontmatter](./2026-10-30-lifecycle-frontmatter.md) | `6428457`, on `chore/recipe-lifecycle-frontmatter` |
| 2026-10-30 | [Making `check` status-aware](./2026-10-30-check-status-awareness.md) | same branch |
| 2026-10-30 | [Conformance over data and Python](./2026-10-30-conformance-data-python.md) | same branch |
| 2026-11-05 | [The flag contract](./2026-11-05-flag-contract.md) | `0358ab9`, on `chore/recipe-lifecycle-frontmatter` |
| 2026-11-05 | [Rebase and TODO drift](./2026-11-05-rebase-todos-drift.md) | same branch |
| 2026-11-13 | [Making the map cover the repo](./2026-11-13-map-covers-repo.md) | `b425b19`, on `chore/map-covers-repo` |
| 2026-11-18 | [The YAML batch that never ran](./2026-11-18-yaml-batch-never-ran.md) | `08b92d3`, on `fix/conformance-multidoc-yaml` |
| 2026-11-27 | [Promoting the scenario agent](./2026-11-27-promote-scenario-agent.md) | `20795b2`, on `chore/promote-scenariostresstestingagent` |
| 2026-12-01 | [Gate tests that cannot fail](./2026-12-01-gate-tests-that-cannot-fail.md) | `3afab8c`, on `feat/check-gate-tests-that-cannot-fail` |
| 2026-12-08 | [Retail anxiety index, week 1](./2026-12-08-retail-anxiety-week1.md) | `2aa82a3`, on `feat/retail-anxiety-index-week1` |
| 2026-12-15 | [Retail anxiety index, step 2 — ingest](./2026-12-15-retail-anxiety-step2.md) | `fc94c49`, on `feat/retail-anxiety-index-step2` |
| 2026-12-23 | [Retail anxiety index, step 3 — validate data shape](./2026-12-23-retail-anxiety-step3.md) | `5cbdda6`, on `feat/retail-anxiety-index-step3` |
| 2026-12-30 | [Retail anxiety index, step 4 — transform and quality check](./2026-12-30-retail-anxiety-step4.md) | `faa9a33`, on `feat/retail-anxiety-index-step4` |

## Where the video work's logs are

The eight videos in this folder each carry their own equivalent record as
`BUILD-LOG.md`, inside that video's folder — what was attempted, which quality
gates failed and why, what was corrected, and what carried forward to the next
build.

## Relationship to `RUN_LOG.md`

These are deliberately not the RUN_LOG. The RUN_LOG is the durable record of
what a run *did* — the evidence chain an auditor follows. These record what it
cost to get there: dead ends, wrong diagnoses, tooling that mangled a file,
checks that reported green while not running at all.
