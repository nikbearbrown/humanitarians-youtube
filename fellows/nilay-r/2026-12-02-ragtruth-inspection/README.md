# RAGTruth inspection: how the hallucination labels attach to text

**Group:** Brutalist · **Reporting week:** 2026-11-30 through 2026-12-06

## Executive Summary

Before building a claim-level verifier (supported / contradicted / not in source), I inspected the annotation format of RAGTruth, the benchmark the research plan uses. I downloaded the official release (pinned commit, MIT license), wrote a standard-library script that counts responses, label types and flags and checks where span offsets point, and wrote notes on the format.

Every count matches the dataset's README:
- 17,790 responses and 14,289 labeled spans.
- Four label types: Evident Baseless Info 6,237; Evident Conflict 5,324; Subtle Baseless Info 2,527; Subtle Conflict 201.
- All 14,289 span offsets index into the response text.

The main open issue for mapping labels to verdicts: 74% of Subtle Baseless Info spans are flagged `implicit_true` (correct, but not in the source). The mapping itself is not decided yet.

## Evidence — Open Directly

- **Code and notes:** branch [`feat/ragtruth-inspect`](https://github.com/NilayRaut/humanitarians-fellowship/tree/feat/ragtruth-inspect) in my research repo.
  - [`scripts/inspect_ragtruth.py`](https://github.com/NilayRaut/humanitarians-fellowship/blob/feat/ragtruth-inspect/scripts/inspect_ragtruth.py), [commit 83fdfa0](https://github.com/NilayRaut/humanitarians-fellowship/commit/83fdfa09e134225cf044378414be3c9c1d6b2ef3).
  - [`research/ragtruth-notes.md`](https://github.com/NilayRaut/humanitarians-fellowship/blob/feat/ragtruth-inspect/research/ragtruth-notes.md), [commit 6272185](https://github.com/NilayRaut/humanitarians-fellowship/commit/6272185979ed7c859022825163823f0e0d49821e): source, license, file layout, label counts, open questions. The label-to-verdict mapping section is still empty.
  - Where fellowship code should live (org GitHub or personal) is still an open question for my PM; it may move.
- **Dataset:** [ParticleMedia/RAGTruth](https://github.com/ParticleMedia/RAGTruth) (Wu et al., ACL 2024; MIT). Downloaded locally from commit `c103204b`; not copied into either repo.
- [Frictional log](FRICTIONAL.md).
- [Weekly hours](../weekly-hours/2026-11-30-weekly-hours.md).
- **Video:** none for this piece of work.
- **PM feedback:** not yet received.

## Folder Contents

- README.md: what was done and where the evidence is.
- FRICTIONAL.md: process log, dated entries.
