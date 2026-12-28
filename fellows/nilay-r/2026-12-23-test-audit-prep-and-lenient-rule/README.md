# Nilay R.

**Role:** AI Research Engineer (volunteer)
**Project:** Source-grounded hallucination verification for LLM/RAG systems (research paper)
**GitHub:** [@NilayRaut](https://github.com/NilayRaut)

# Test-audit prep and the lenient-rule result

**Date:** 2026-12-21 to 2026-12-27
**Project manager:** Tanmay Sangam
**Code:** research repo, branches `feat/test-audit-prep`, `docs/lenient-rule-plan` and `feat/flag-by-verdict` (links below are pinned to commits)

## What this is
Three pieces of research work this week, both on RAGTruth's `implicit_true` spans ("true, but not in the source"):
1. **The test-split audit is ready to start.** The audit will check by hand whether each of the 101 test-split spans really is true and absent from its source. The counts script, the codebook (now fixed before any span is judged), the terminal audit tool and the how-to are done. No test span has been judged yet.
2. **A new train-split result:** does it matter whether a benchmark counts these spans as hallucinations?
3. **A second train-split result:** which of these spans do checkers go easy on?

## Finding: the scoring rule barely changes how checkers score (train)
Sentence-level AUROC for four open checkers under three rules:
- **strict:** the span counts as a hallucination;
- **L1:** it counts as supported;
- **L2:** it is left out.

The analysis uses existing checker scores only. The plan and predictions were committed before it ran.

| Checker | QA strict → L2 | Summary strict → L2 | Data2txt strict → L2 | Control vs implicit AUROC |
|---|---|---|---|---|
| LettuceDetect | 0.957 → 0.963 | 0.974 → 0.977 | 0.948 → 0.962 | 0.57–0.62 |
| HHEM-2.1-Open | 0.894 → 0.901 | 0.889 → 0.889 | 0.773 → 0.798 | 0.56–0.66 |
| MiniCheck-FT5 | 0.794 → 0.830 | 0.874 → 0.883 | 0.819 → 0.832 | 0.57–0.63 |
| FactCG | – | – | – | 0.60–0.65 |

- **The rule moves AUROC by at most 0.036.** The order of the checkers is the same under all three rules in QA and Data2txt. In Summary, HHEM and MiniCheck are too close to call.
- **No checker separates these spans well from other unsupported content.** All four rank other unsupported sentences above `implicit_true` ones only weakly (0.56–0.66), and the checkers' CIs overlap. That includes LettuceDetect, which was trained to flag these spans.
- **Predictions:** 2 of 4 held. The rule order stayed the same, and L2 ≥ strict. "Under 0.02 everywhere" failed for MiniCheck in QA, and "LettuceDetect is closest to 0.5" failed in all three tasks.
- **Limits:**
  - Train only; HHEM and LettuceDetect are in-sample there.
  - Sentence level only.
  - FactCG has no clean units.

## Finding: checkers go easier on in-source spans, not on AI-judged-true ones (train)
The 180 spans judged in the label pilots were joined to the existing checker scores (plan and predictions committed first).

| Checker | Flag rate, AI-judged true | Flag rate, actually in the source |
|---|---|---|
| LettuceDetect | 96% (54/56) | 83% (38/46) |
| HHEM-2.1-Open | 68% (30/44) | 51% (19/37) |
| MiniCheck-FT5 | 68% (21/31) | 44% (8/18) |
| FactCG | 71% (20/28) | 67% (8/12) |

- **In-source spans.** Every checker flags them less often than AI-judged-true ones, and for these spans not flagging is correct.
- **AI-judged-true spans.** They are flagged about as often as other unsupported content.
- **How strong it is.** Suggestive only: the cells are small, the CIs overlap, and the verdicts are AI-judged.

## Test audit: what's ready
- **Counts.** 101 test spans: Data2txt 44, QA 46, Summary 11. 99 are Subtle Baseless. For 49 of the 943 hallucinated test responses (5.2%), every label is `implicit_true`. The script prints counts only, never text.
- **Codebook.** Six verdicts: in source, contradicted by source, true, false, filler, unverifiable. Truth is judged as of the article's date, and TRUE/FALSE need a reference that was opened. Fixed on 12-23, before any judging.
- **Predictions.** Committed on 12-27, before any judging, and AI-assisted: 28% true and not in source (range 20–38%), Summary highest, Data2txt lowest, 40% wrong label. [Predictions and disclosure](https://github.com/NilayRaut/humanitarians-fellowship/blob/e9c94bfedd5d76f3eab3df3e6e0a2857dc3308ce/research/test-audit/predictions.md).
- **Amendment, 12-27, before judging.** GENERIC is asked before TRUE/FALSE, to avoid searching for a reference on filler.
- **Audit tool.** One span at a time in the terminal. It records the verdict, reference, note and time per span, resumes after quitting, and has a 30-span self-agreement recheck. Its 13 tests run on a made-up fixture.

## Links
- [Lenient-rule results](https://github.com/NilayRaut/humanitarians-fellowship/blob/48c41744e7b75a4f4a151fea009ad2c2f42b9e86/research/claimcheck-explore/lenient-auroc-results.md), [full table](https://github.com/NilayRaut/humanitarians-fellowship/blob/48c41744e7b75a4f4a151fea009ad2c2f42b9e86/research/claimcheck-explore/results/lenient_auroc.md), [script](https://github.com/NilayRaut/humanitarians-fellowship/blob/48c41744e7b75a4f4a151fea009ad2c2f42b9e86/scripts/lenient_auroc.py)
- [Cross-tab results](https://github.com/NilayRaut/humanitarians-fellowship/blob/8dffa0218c6f64537bbfc76574185d94391bcb57/research/claimcheck-explore/flag-by-verdict-results.md), [cross-tab plan](https://github.com/NilayRaut/humanitarians-fellowship/blob/6e9b7b22abf06674c13a68ac2ea209329c208471/research/claimcheck-explore/flag-by-verdict-plan.md)
- [Plan and predictions, committed first](https://github.com/NilayRaut/humanitarians-fellowship/blob/d5a6f7810be5491b0eb26ba0359195e0fe7ff90b/research/claimcheck-explore/lenient-auroc-plan.md)
- [Test counts](https://github.com/NilayRaut/humanitarians-fellowship/blob/94831de1dc88d06dae58ef1e6b3ff2d9b0387e23/research/test-audit/test-counts.txt), [codebook](https://github.com/NilayRaut/humanitarians-fellowship/blob/e9c94bfedd5d76f3eab3df3e6e0a2857dc3308ce/research/test-audit/codebook.md), [audit tool](https://github.com/NilayRaut/humanitarians-fellowship/blob/e9c94bfedd5d76f3eab3df3e6e0a2857dc3308ce/scripts/audit_test.py), [how-to](https://github.com/NilayRaut/humanitarians-fellowship/blob/e9c94bfedd5d76f3eab3df3e6e0a2857dc3308ce/research/test-audit/README.md)

## Status
- Lenient-rule result and cross-tab: complete; not yet independently verified.
- Test audit: ready to start. Predictions are committed; the 10-span timed pilot is next.

## Hours
See [weekly-hours/2026-12-21-weekly-hours.md](../weekly-hours/2026-12-21-weekly-hours.md).

## Folder Contents
- README.md: this file.
- FRICTIONAL.md: dated process log.
