# Frictional Log — 2026-12-05-prior-work-reading

Dated entries, appended as the work happens. Never rewrite an earlier entry.

## 2026-12-05

Written 2026-12-06, the day after the reading. "Work and expectation", "What I try", "What I do next" and "Evidence" were drafted by Claude from the [report](README.md) and my notes, then reviewed by me. I wrote the other fields.

- **Work and expectation:** Read the two closest papers to my `implicit_true` finding, VeriGray ([arXiv 2510.21118](https://arxiv.org/abs/2510.21118)) and Cao, Dong, Cheung 2022 ([ACL 2022](https://aclanthology.org/2022.acl-long.236/)), to find out whether the finding is already covered.
- **What I try:**
  - Read both papers on 2026-12-05 and took notes.
  - Compared VeriGray's 7 sentence classes with RAGTruth's labels and the `implicit_true` flag.
  - Wrote up the reading and the direction change in the [report](README.md) on 2026-12-06.
- **Where it resists:** Working out whether my implicit_true finding is actually new. Cao et al. (2022) already showed that some "hallucinations" are factual. VeriGray has a close category ("Out-Dependent") under a different name. I had to separate what they covered (single-document summaries) from what's left (RAGTruth's own flag, across QA, summary and data-to-text). Matching VeriGray's 7 classes to RAGTruth's labels was slow. The reading also killed my earlier plan (paraphrase vs claim-level checks), because RAGTruth doesn't have the cases that plan needs.
- **What I do next:**
  - Write the strict and lenient label-to-verdict mappings in [`research/ragtruth-notes.md`](https://github.com/NilayRaut/humanitarians-fellowship/blob/6272185979ed7c859022825163823f0e0d49821e/research/ragtruth-notes.md), the audit categories and my predictions, before auditing any spans.
  - Check my reading of VeriGray and Cao et al. against the papers.
- **AI and other contributions:**
  - Claude critiqued my research plan, drafted this report's text from my notes, and checked citations and links. I edited the report.
  - **Accepted:** Claude's recommendation to drop the paraphrase-vs-claim-level plan.
  - **Changed:** I rewrote the "what my study adds" sentence in my own words. I proposed the strict mapping first, with the lenient run depending on its results; Claude flagged that as a forking path, so I changed it to commit to running both regardless.
  - **Rejected:** nothing outright.
- **What I understand:** Most of RAGTruth's "subtle" hallucinations (74%) are content the annotators judged true but not in the source. So whether a checker counts "true but not in the source" as a hallucination decides a big part of its score. My main rule is strict: anything not in the source counts as unsupported, even if it's true. As far as I've checked, neither paper audits RAGTruth's flag, and neither covers QA or data-to-text.
- **Still unresolved:**
  - Whether annotators applied the flag consistently (response 16556).
  - The written strict and lenient mappings, the audit categories, and my predictions. All of these come before the audit.
  - Whether detectors trained on RAGTruth flag these spans or call them faithful. That comparison rests mostly on data-to-text, because QA and summary have few cases to compare against.
  - I haven't finished checking my reading of VeriGray against the paper.
  - Paper scope is still open with the PM.
- **Evidence:** [report](README.md), [`research/ragtruth-notes.md` at commit 6272185](https://github.com/NilayRaut/humanitarians-fellowship/blob/6272185979ed7c859022825163823f0e0d49821e/research/ragtruth-notes.md), [VeriGray](https://arxiv.org/abs/2510.21118), [Cao et al. 2022](https://aclanthology.org/2022.acl-long.236/).
