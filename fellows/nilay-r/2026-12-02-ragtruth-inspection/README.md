# RAGTruth inspection: how the hallucination labels attach to text

- **Project:** Brutalist (source-grounded hallucination verification)
- **Project manager:** Nik Bear Brown (as of 12-03; I had no PM confirmed yet). Update 2026-12-06: my PM is Tanmay Sangam.
- **Week:** 2026-11-30 through 2026-12-06
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)
- **Slides:** [2026-12-03-weekly-presentation/](../2026-12-03-weekly-presentation/)

## Summary

Inspected the RAGTruth annotation format, verified that all 14,289 span offsets index into the response text, and found that 74% of Subtle Baseless Info spans are flagged `implicit_true`.

This is the groundwork for a claim-level verifier (supported / contradicted / not in source). I downloaded the official release (pinned commit, MIT license), wrote a standard-library script that counts responses, label types and flags and checks where span offsets point, and wrote notes on the format.

Every count matches the dataset's README:
- 17,790 responses and 14,289 labeled spans.
- Four label types: Evident Baseless Info 6,237; Evident Conflict 5,324; Subtle Baseless Info 2,527; Subtle Conflict 201.
- All 14,289 span offsets index into the response text.

The main open issue for mapping labels to verdicts: 74% of Subtle Baseless Info spans are flagged `implicit_true` (correct, but not in the source). The mapping itself is not decided yet.

## Links

- **Code and notes:** <https://github.com/NilayRaut/humanitarians-fellowship>, branch [`feat/ragtruth-inspect`](https://github.com/NilayRaut/humanitarians-fellowship/tree/feat/ragtruth-inspect).
  - [`scripts/inspect_ragtruth.py`](https://github.com/NilayRaut/humanitarians-fellowship/blob/feat/ragtruth-inspect/scripts/inspect_ragtruth.py), [commit 83fdfa0](https://github.com/NilayRaut/humanitarians-fellowship/commit/83fdfa09e134225cf044378414be3c9c1d6b2ef3).
  - [`research/ragtruth-notes.md`](https://github.com/NilayRaut/humanitarians-fellowship/blob/feat/ragtruth-inspect/research/ragtruth-notes.md), [commit 6272185](https://github.com/NilayRaut/humanitarians-fellowship/commit/6272185979ed7c859022825163823f0e0d49821e): source, license, file layout, label counts, open questions. The label-to-verdict mapping section is still empty.
  - Where fellowship code should live (org GitHub or personal) is still an open question for my PM; it may move.
- **Research proposal video (2026-11-17):** <https://youtu.be/pMp-RvhekmQ>. No video yet for this piece of work.
- **Dataset:** [ParticleMedia/RAGTruth](https://github.com/ParticleMedia/RAGTruth) (Niu et al., ACL 2024; MIT). Downloaded locally from commit `c103204b`; not copied into either repo.
- **PM feedback:** not yet received.

## Slides

This week's deck is in its own folder: [2026-12-03-weekly-presentation/](../2026-12-03-weekly-presentation/).

## Next steps

1. Map RAGTruth labels to supported / contradicted / not-in-source.
2. Then a baseline claim-level verifier.

## Hours

**Week total so far: 20.78 hrs** (recorded 2026-12-06; the week runs to 2026-12-06): 0.83 history cleanup of the research repo, 1.05 RAGTruth release/license check and inspection script, 0.51 locating the RAGTruth paper and data release, 1.40 reading and running the inspection script, 0.78 walkthrough, notes, public push and this folder, 0.36 attending Prof. Brown's office hours (no host joined), 1.13 restructuring the weekly report and slides, 1.15 PR #485 fixes, research repo PR #1 and HANDOFF update, 0.35 logging the 12-03 late session, 2.81 + 1.60 prior-work reading (12-05), 1.60 writing the prior-work report, 1.51 hours-tool review, report copy and citation checks, 0.66 reading the 12/06 emails and other fellows' folder structure, 1.61 re-reading VeriGray and Cao et al. (the papers in the progress video), 3.43 email review, session plan, PR #485 sync and two Brutalist videos. See [weekly-hours/2026-11-30-weekly-hours.md](../weekly-hours/2026-11-30-weekly-hours.md).

## Folder Contents

- README.md: what was done and where the evidence is.
- FRICTIONAL.md: process log, dated entries.

## Update 2026-12-07

Pointer only, no new work in this folder. The Next steps above (written 12-03) changed on 12-06: the baseline-verifier step is replaced by an audit of RAGTruth's `implicit_true` spans. See [research-plan.md](../research-plan.md), Revision 1.
