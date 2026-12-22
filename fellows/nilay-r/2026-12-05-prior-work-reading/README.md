# Prior-work reading and direction change: RAGTruth's `implicit_true` flag

- **Project:** Brutalist (source-grounded hallucination verification)
- **Project manager:** Tanmay Sangam
- **Week:** 2026-11-30 through 2026-12-06
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)
- **Slides:** this week's deck is in [2026-12-03-weekly-presentation/](../2026-12-03-weekly-presentation/) (prepared for 12/03 office hours; no host joined, not yet presented).

## Summary

Status: dataset inspected and documented, direction narrowed, first experiment designed but not started.

On Saturday 2026-12-05 I read the two closest papers to my `implicit_true` finding and narrowed the research direction. The finding comes from last week's inspection ([2026-12-02-ragtruth-inspection/](../2026-12-02-ragtruth-inspection/)): 74% of "Subtle Baseless Info" spans (1,861 of 2,527) carry RAGTruth's `implicit_true` flag. The annotators judged that content correct even though the source doesn't support it.
- So how a checker treats correct-but-unsupported content decides how most "subtle" hallucinations in RAGTruth get scored.
- It also isn't clear the flag is applied consistently (response 16556, Open questions 1 and 3 in [`research/ragtruth-notes.md`](https://github.com/NilayRaut/humanitarians-fellowship/blob/6272185979ed7c859022825163823f0e0d49821e/research/ragtruth-notes.md)).
- **Test split:** 101 `implicit_true` spans. 49 of 943 hallucinated responses (5.2%) contain only `implicit_true` labels. *(Not yet linked: the script and output for these counts are not in the research repo yet.)*

## Direction change

- **Dropped:** comparing paraphrase-consistency with claim-level verification on RAGTruth.
  - RAGTruth has no fabricated-premise cases.
  - The paraphrase check would need fresh answers from the original generator models, some of which are retired.
  - Paraphrasing only applies to the QA task.
- **Under evaluation:** are RAGTruth's `implicit_true` spans actually correct, and does whether a detector flags them depend on its grounding rule and training rather than its skill?
- **Decision:** use the **strict grounding rule** as the primary label mapping, so content not in the source counts as unsupported even when true. The lenient rule is a planned follow-up.

## Prior work (first pass; my understanding is still being checked)

- **VeriGray** (Ding, Luo, Cao, Luo, [arXiv 2510.21118](https://arxiv.org/abs/2510.21118)): "The Gray Zone of Faithfulness: Taming Ambiguity in Unfaithfulness Detection."
  - Labels each summary sentence with one of 7 classes: Explicitly-Supported, Implicitly-Supported, Out-Dependent, Ambiguous, Fabricated, Contradicting, No-Fact.
  - Data: 412 summaries (2,044 sentences) built on FaithBench source documents.
  - Its binary evaluation sets aside Out-Dependent and Ambiguous ("Not Sure") and No-Fact.
  - Detectors' recall on Out-Dependent and Ambiguous stays low; those sentences are mostly classified as faithful.
  - **Relevance:** "Out-Dependent" (needs outside knowledge) is close to RAGTruth's `implicit_true`, and "Implicitly-Supported" (inferable from the source) is one of the categories my audit needs.
- **Cao, Dong, Cheung, "Hallucinated but Factual!"** ([ACL 2022](https://aclanthology.org/2022.acl-long.236/))
  - Separates factual from non-factual hallucinated *entities* in summaries, using each entity's prior and posterior probability from masked language models.
  - Builds an entity-level annotation on XSum (the XEnt dataset) and also evaluates on Maynez et al. (2020).
  - Uses the detector as a reward for offline reinforcement learning.
  - **Relevance:** it established that some "hallucinations" are factual, so my study can't claim that idea as new.
- **Takeaway:** both papers study single-document summarization. Neither audits RAGTruth's own `implicit_true` flag, and neither covers RAG-style tasks (QA, data-to-text). VeriGray's comparison table marks RAGTruth as not handling outside-knowledge ambiguity, but RAGTruth does have a flag for it (`implicit_true`, Niu et al. 2024, Sec. 3.4) that VeriGray doesn't mention.
- **What this study adds:** I audit RAGTruth's `implicit_true` (outside-knowledge) flag across all three tasks (QA, Summary, Data2txt). I also test whether detectors trained on RAGTruth flag those spans as hallucinations, or label them faithful as the detectors in VeriGray mostly did.

## Links

- **Notes:** [`research/ragtruth-notes.md`](https://github.com/NilayRaut/humanitarians-fellowship/blob/6272185979ed7c859022825163823f0e0d49821e/research/ragtruth-notes.md) (label counts, `implicit_true` share, response 16556), [research repo PR #1](https://github.com/NilayRaut/humanitarians-fellowship/pull/1).
- **Papers:** [arXiv 2510.21118](https://arxiv.org/abs/2510.21118), [ACL 2022 (2022.acl-long.236)](https://aclanthology.org/2022.acl-long.236/), RAGTruth (Niu et al., ACL 2024, [arXiv 2401.00396](https://arxiv.org/abs/2401.00396)).
- **PM feedback:** not yet received.

## Next steps

1. Write the strict and lenient label-to-verdict mappings, an audit codebook (true / false / unverifiable / inferable from source), and written predictions. All of this before auditing.
2. Hand-audit the 101 test `implicit_true` spans, with a self-agreement re-check on a 30-span subset several days later.

## Hours

Reading on 2026-12-05, 12:34-15:23 and 18:44-20:20 (2.81 + 1.60 h); writing this report on 2026-12-06, 00:44-02:20 (1.60 h). See [weekly-hours/2026-11-30-weekly-hours.md](../weekly-hours/2026-11-30-weekly-hours.md).

## Notes

- Before writing predictions, I have seen 6 of the 101 test spans as examples. They will be marked in the audit.
- AI tools were used for literature search, summarizing papers while reading, critique of the research plan, and refactoring my inspection script. The data checks and research decisions are mine. Claude drafted this README from my notes and readings; I edited it.

## Folder Contents

- README.md: what was done and where the evidence is.
- FRICTIONAL.md: process log, dated entries.

## Update 2026-12-07

Pointer only, no new work in this folder. The full deck for the week is [2026-12-06-weekly-report/slides.html](../2026-12-06-weekly-report/slides.html), not the 12-03 deck named in the Slides line above.
