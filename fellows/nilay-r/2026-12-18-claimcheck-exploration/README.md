# Claim-check exploration: how checkers treat "true but not in the source"

- **Project:** Brutalist (source-grounded hallucination verification)
- **Project manager:** Tanmay Sangam
- **Week:** 2026-12-14 through 2026-12-20
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)
- **Weekly report:** [2026-12-20-weekly-report/](../2026-12-20-weekly-report/REPORT.md)

## Summary

Status: exploratory, RAGTruth **train** split only. The 101 test `implicit_true` spans for the hand audit were not touched.

Who did what: I set the question, scope and rules, and ran verification steps 1–4 and 7. Claude Code built the pipeline and demo, ran the checkers and the analysis, and wrote the write-up; Claude agents did the label check and the detector audit.

- **Built a claim-level checking pipeline and a demo** (12-18), verified on 12-19 ([VERIFICATION.md](https://github.com/NilayRaut/humanitarians-fellowship/blob/4da7fa78e84f6b924195aceadfdabdde4984f855/research/claimcheck-explore/VERIFICATION.md)).
  - Four open checkers score RAGTruth responses: LettuceDetect (spans), plus HHEM-2.1-Open, MiniCheck-Flan-T5 and FactCG-DeBERTa (sentences).
  - A local demo shows what each checker flags for any pasted source and answer.
- **Asked whether checkers flag `implicit_true` content ("true but not in the source") like other unsupported content.** Predictions were written and committed before any checker ran.
- **Checked whether the `implicit_true` labels themselves are right** on 60 train spans: two AI raters, codebook committed first.
- **Audited what each checker was trained on,** from code, model cards and papers.

Tags below: **verified** = covered by a step in VERIFICATION.md (step number given); **not yet verified** = reported, not checked yet.

## 1. Checkers on train `implicit_true` spans

| Finding | Tag |
|---|---|
| HHEM and MiniCheck flag `implicit_true` sentences less often than other Baseless ones (lower in all three tasks; CI excludes 0 in 4 of 6 cells) | numbers **re-computed by me** (step 4); reading reported, not yet verified |
| MiniCheck (not trained on RAGTruth) flags implicit sentences 16.7 points less in QA and 19.0 less in Summary (95% CIs exclude 0); in Data2txt the gap is 4.7 | numbers **re-computed by me** (step 4); method and reading reported, not yet verified |
| A second checker not trained on RAGTruth (FactCG) shows the same gap: QA −10.0, Summary −17.4 (95% CIs exclude 0) | numbers **re-computed by me** (step 4); method and reading reported, not yet verified |
| LettuceDetect, trained on these spans as hallucinations, misses more of them than of other Baseless spans only in Data2txt. In QA/Summary the gap disappears once span length is held fixed (implicit spans are shorter) | numbers incl. length bins **re-computed by me** (step 4); reading reported, not yet verified |
| RAGTruth can't separate "true" from "subtle" in QA/Summary: only 84 Subtle spans there aren't `implicit_true`. A controlled swap (E′) is needed for that | reported, not yet verified |
| Train split only: the loader asserts no test row; the leak scan matched only generic phrases | **checked by me** (step 1) |
| Predictions, codebook and the FactCG amendment were each committed before the results they cover | **checked by me** (step 2) |
| Measurement mechanics on 5 random units are correct (gold span in sentence, span hits, 0.5 threshold) | **verified** (step 3) |

Evidence: [README with all results](https://github.com/NilayRaut/humanitarians-fellowship/blob/4da7fa78e84f6b924195aceadfdabdde4984f855/research/claimcheck-explore/README.md), [predictions, committed before the runs](https://github.com/NilayRaut/humanitarians-fellowship/blob/4da7fa78e84f6b924195aceadfdabdde4984f855/research/claimcheck-explore/PREDICTIONS-claude.md), [tables](https://github.com/NilayRaut/humanitarians-fellowship/blob/4da7fa78e84f6b924195aceadfdabdde4984f855/research/claimcheck-explore/results/tables.md).

## 2. Are the `implicit_true` labels right? (60 train spans, AI-judged)

| Finding | Tag |
|---|---|
| 24 of 60 (40%, 95% CI 29–53%) confirmed "true and not in the source". 14 (23%) are clearly wrong: 9 the source supports, 5 false (2 solid, 2 depend on the as-of-article-date rule, 1 disputed). 22 (37%) are filler or can't be checked | reported, not yet verified; 6 of the 60 verdicts (items 2, 9, 18, 24, 25, 29) re-checked (step 5), 6/6 agree |
| False ones include anachronisms: true today but not when the article was written (e.g. "now known as Caitlyn" in an April 2015 article) | reported, not yet verified |
| Two AI raters agreed on 56 of 60 (κ 0.91). Both are the same model, so this is an upper bound | reported, not yet verified |

Evidence: [label-check folder](https://github.com/NilayRaut/humanitarians-fellowship/tree/4da7fa78e84f6b924195aceadfdabdde4984f855/research/claimcheck-explore/label-check) (codebook committed before judging).

## 3. What the checkers were trained on

| Finding | Tag |
|---|---|
| LettuceDetect's RAGTruth preprocessing drops the `implicit_true` flag, so those spans are training positives | **verified** (step 6, installed v0.2.3 code) |
| HHEM-2.1-Open was trained on RAGTruth train (Tamber et al., arXiv 2505.04847v2 §2); its model card doesn't say so | **verified** (step 6, sentence found in the paper) |

Evidence: [detector audit](https://github.com/NilayRaut/humanitarians-fellowship/blob/4da7fa78e84f6b924195aceadfdabdde4984f855/research/claimcheck-explore/detector-audit.md), [prior-work search](https://github.com/NilayRaut/humanitarians-fellowship/blob/4da7fa78e84f6b924195aceadfdabdde4984f855/research/claimcheck-explore/prior-work-search.md).

## Demo

`python app/demo.py` in the research repo opens a local page. Paste a source and an answer to see LettuceDetect's flagged spans and HHEM's per-sentence support scores. The examples are made up. In the first example HHEM flags a planted contradiction (8 p.m. → 10 p.m.) that LettuceDetect misses: **checked by me** (step 7).
