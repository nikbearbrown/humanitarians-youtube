# Nilay R.

**Role:** AI Research Engineer (volunteer)
**Project:** Source-grounded hallucination verification for LLM/RAG systems (research paper)
**GitHub:** [@NilayRaut](https://github.com/NilayRaut)

# Paper draft: How often is RAGTruth's `implicit_true` flag right?

**Date:** 2026-12-23
**Project manager:** Tanmay Sangam
**Code and text:** research repo, branch `docs/paper-draft`, folder `paper/` (links pinned to commit 549157c)

## What this is
A preliminary empirical draft of the fellowship paper: how often RAGTruth's `implicit_true` flag ("true but not in the source") is right, and how hallucination checkers treat the spans that carry it. Written with Prof. Brown's Research Paper Recipe, reviewed with CRITIQ in a separate session (verdict: major revision), and revised once in response.

## What's in it
- **Train-split results:**
  - flag-rate gaps for four checkers;
  - the lenient-rule AUROC result;
  - two AI-judged label pilots: of 180 labels, 31% confirmed right, 33% wrong, 36% undetermined;
  - a cross-tab of checker flags by pilot verdict;
  - why a true-vs-false swap can't be built from RAGTruth at a useful size.
- **Methods and codebook for the test-split audit.** Its results are marked `[DATA NEEDED]`.
- **Evidence ledger.** Every number maps to a result file and commit; every outside claim has its access state (full text read, abstract only, not opened).
- **Review record.** The CRITIQ findings by severity (1 critical, 8 major, 12 minor), and what was changed for each.

## Links
- [Draft](https://github.com/NilayRaut/humanitarians-fellowship/blob/549157cdf67530400d48559377e197fc3cf4dd1f/paper/draft.md)
- [Evidence ledger](https://github.com/NilayRaut/humanitarians-fellowship/blob/549157cdf67530400d48559377e197fc3cf4dd1f/paper/evidence.md)
- [Review record](https://github.com/NilayRaut/humanitarians-fellowship/blob/549157cdf67530400d48559377e197fc3cf4dd1f/paper/review.md)
- [References](https://github.com/NilayRaut/humanitarians-fellowship/blob/549157cdf67530400d48559377e197fc3cf4dd1f/paper/references.md)
- [CRITIQ review](https://github.com/NilayRaut/humanitarians-fellowship/blob/549157cdf67530400d48559377e197fc3cf4dd1f/critiq-output/true-but-unsupported-review.md)

## Status
Preliminary draft. Not submission-ready:
- the test audit is not done;
- the cross-tab, lenient-rule and pilot results have not had human review;
- venue and format aren't set.

## Hours
See [weekly-hours/2026-12-21-weekly-hours.md](../weekly-hours/2026-12-21-weekly-hours.md).

## Folder Contents
- README.md: this file.
- FRICTIONAL.md: dated process log.
