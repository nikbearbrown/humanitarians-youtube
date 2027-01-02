# H5, H6, Atlas and N1/N2 results

**Week:** Dec 16 – 22, 2026
**Project:** MoE Causal Atlas (Medhavy)
**Fellow:** Charitha Sree Veluru

**Goal:** Finish H5 and H6, build and run the Atlas, and run the N1/N2 comparison.

## Done

- H5 confirmatory results: MIXED OR INDETERMINATE for both base and instruct models, so H5 is not supported; the design has no refutation outcome. ([e45d859](https://github.com/GeneralMing/moe-causal-atlas/commit/e45d859), [7b61409](https://github.com/GeneralMing/moe-causal-atlas/commit/7b61409))
- H6 calibration-domain results: SUPPORTED in the general domain (24 of 24 cells); MIXED OR INDETERMINATE in code (16 of 24, 1 reversed). ([2e7ef72](https://github.com/GeneralMing/moe-causal-atlas/commit/2e7ef72), [0141092](https://github.com/GeneralMing/moe-causal-atlas/commit/0141092), [204a33e](https://github.com/GeneralMing/moe-causal-atlas/commit/204a33e))
- Atlas runner, tests, sizing and verdict code built, then revised after a blind audit. ([f620d3e](https://github.com/GeneralMing/moe-causal-atlas/commit/f620d3e), [e13a0ba](https://github.com/GeneralMing/moe-causal-atlas/commit/e13a0ba), [9aba1e5](https://github.com/GeneralMing/moe-causal-atlas/commit/9aba1e5))
- Atlas verdicts: H1a, H1b and H3a NOT ACCEPTED. Four of six checkpoints failed sizing, so most of the question was not tested. ([aaeab70](https://github.com/GeneralMing/moe-causal-atlas/commit/aaeab70), [bf7d24e](https://github.com/GeneralMing/moe-causal-atlas/commit/bf7d24e), [3c701ac](https://github.com/GeneralMing/moe-causal-atlas/commit/3c701ac), [94092a4](https://github.com/GeneralMing/moe-causal-atlas/commit/94092a4))
- N1/N2 on nine models: both NOT ACCEPTED, opposite direction. ([e791de4](https://github.com/GeneralMing/moe-causal-atlas/commit/e791de4), [27196d0](https://github.com/GeneralMing/moe-causal-atlas/commit/27196d0), [12fb736](https://github.com/GeneralMing/moe-causal-atlas/commit/12fb736))

The project repository is private, so commit links open only for people with access.

## Videos

- STEM/AI: *Why Reliability Gates Matter in MoE Research* (`stem-ai-explainer-reliability-gates`), 16:9
- Progress update: *Progress Update: Dec 16 to 22* (`weekly-progress-dec16-to-22`), 16:9
- Narration in both is the Kokoro af_bella AI voice reading a script drafted from the project records.
- The MP4s are not stored in this repo.

## Files

- [slides.html](./slides.html): this week's deck
- [FRICTIONAL.md](./FRICTIONAL.md): where the work resisted

## Next

- Review the decision table and the Atlas and N1/N2 addenda against the results
- Agree the next Atlas design with Vineet Sehrawat before any new run
- Draft the arXiv note
