# Frictional Log — 2026-12-23-test-audit-prep-and-lenient-rule

Dated entries, appended as the work happens. Never rewrite an earlier entry.

## 2026-12-23

"Where it resists", "What I understand" and "Still unresolved" were added on 2026-12-27.

- **Work and expectation:** Get the test-split audit ready to start, and find out whether counting `implicit_true` spans as hallucinations or not changes how checkers score on train.
- **What I try:**
  - A counts-only script for the test split.
  - A codebook with its open decisions fixed before any span is judged.
  - A terminal audit tool with resume, timing and a self-agreement recheck.
  - A lenient-rule AUROC analysis on existing train scores, with predictions committed first.
  - A cross-tab of checker flags by label-pilot verdict, also pre-registered.
- **Where it resists:** I read about 50 training spans to prepare for the audit, and it takes a lot of time.
- **What I do next:** Write and commit my predictions, run the 10-span timed pilot, set the time limit per span, then audit the remaining 91.
- **AI and other contributions:** Claude Code was used for the counts script, codebook draft and decisions, audit tool, tests and how-to, and for running and writing up the two train analyses, including their predictions. The personal fields were drafted with it from my notes and the week's work.
- **What I understand:** Sometimes I need to understand the context before I can judge a span.
- **Still unresolved:** The two train results haven't been independently checked yet.
- **Evidence:** [README](README.md); research branches `feat/test-audit-prep` (9135a30), `docs/lenient-rule-plan` (48c4174) and `feat/flag-by-verdict` (8dffa02).

## 2026-12-27

- **Work and expectation:** Lock the predictions and the order of the codebook checks before the 10-span pilot.
- **What I try:** Committed the predictions, added a dated disclosure that they're AI-assisted, and moved GENERIC ahead of TRUE/FALSE as a dated amendment.
- **Where it resists:** The predictions were first committed without saying they were AI-assisted, so a note had to be added the same day. Christmas week also slowed things down.
- **What I do next:** Run the 10-span timed pilot, set the time limit per span, then audit the remaining 91.
- **AI and other contributions:** The predictions are AI-assisted. Claude Code was used for the order change, the amendment and the disclosure text. The personal fields were drafted with it from my notes and the week's work.
- **What I understand:** Filler spans don't need a reference search, so checking for them first saves time.
- **Still unresolved:** How long one span takes; the 10-span pilot will show that.
- **Evidence:** [predictions](https://github.com/NilayRaut/humanitarians-fellowship/blob/e9c94bfedd5d76f3eab3df3e6e0a2857dc3308ce/research/test-audit/predictions.md), [codebook amendments](https://github.com/NilayRaut/humanitarians-fellowship/blob/e9c94bfedd5d76f3eab3df3e6e0a2857dc3308ce/research/test-audit/codebook.md).
