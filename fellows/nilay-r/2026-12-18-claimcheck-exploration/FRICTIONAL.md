# Frictional Log — 2026-12-18-claimcheck-exploration

Dated entries, appended as the work happens. Never rewrite an earlier entry.

## 2026-12-18

- **Work and expectation:** Find out whether hallucination checkers flag RAGTruth's "true but not in the source" spans like other unsupported content, and whether those labels are right. Train split only, so the test audit stays blind.
- **What I try:** I set the question, the train-only rule and predictions-before-results, then had Claude Code run the exploration:
  - Predictions written and committed before any checker ran, plus one amendment when HHEM turned out to be trained on RAGTruth.
  - Scored 3,713 train responses with LettuceDetect, 3,654 sentences with HHEM, 1,341 with MiniCheck and 591 with FactCG, on CPU.
  - A codebook and a seed-0 sample of 60 spans committed before two AI raters judged them.
  - Each checker's training data audited from code, model cards and papers.
  - A local demo built.
- **Where it resists:** Separating "true" from "subtle". In QA and summaries almost every subtle unsupported span is also `implicit_true`, which leaves only 84 controls, so RAGTruth can't tell me which one the checkers react to. The label check is AI-only: κ 0.91 comes from two raters on the same model, so it's an upper bound, not human agreement. Data2txt was hard to read too, because the sentence checkers flag 48–60% of clean sentences there. Verifying it myself was slow: I needed a step-by-step guide first, and the leak-check script crashed when I ran it without a path, so it had to be fixed before I could finish step 1.
- **What I do next:**
  - Check the results and the label-check verdicts.
  - Decide whether to add IN_SOURCE, GENERIC and "contradicted by source" categories, plus a "truth as of the article's date" rule, to the test-audit codebook.
  - Weigh the subtlety confound against the E′ plan.
- **AI and other contributions:** Claude Code built the pipeline, analysis, figures, demo and write-up, and wrote the predictions file (labelled as Claude's, not mine). Claude research agents did the literature search, the paper close-reads, the detector audit and both label-check passes. Claude Code also drafted this log, including "Where it resists", "What I understand" and "Still unresolved", from the commits and my notes.
- **What I understand:** A lower flag rate on `implicit_true` doesn't mean the checkers know the content is true. It can also mean the content is just harder to spot. And two of the checkers were trained on RAGTruth labels, so their numbers partly repeat those labels back.
- **Still unresolved:** Which codebook changes go into the test audit (IN_SOURCE, GENERIC, contradicted by source, truth as of the article's date). Whether a controlled true-vs-false swap can be built from RAGTruth, or needs a different dataset.
- **Evidence:** [README](README.md), research branch `feat/claimcheck-explore` (link after pushing).
