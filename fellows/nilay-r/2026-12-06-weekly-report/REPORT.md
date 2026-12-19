# Weekly report — week of 2026-11-30

**Project:** Brutalist (source-grounded hallucination verification)  
**PM:** Tanmay Sangam  
**Fellow:** Nilay R. ([@NilayRaut](https://github.com/NilayRaut))  
**Reporting period:** Mon 2026-11-30 to Sun 2026-12-06

- **Deck:** [slides.html](slides.html) (arrow keys or space to move; `f` for fullscreen)
- **Presentation:** not presented this week. No host joined Prof. Brown's office hours on 12/03, where I brought the [12/03 deck](../2026-12-03-weekly-presentation/). This deck covers the whole week. I brought it to office hours on 12/08, but an audio problem on my side meant Prof. Brown couldn't hear me. He asked me to email my questions, which I did on 12/09. I'll present it at the next office hours.
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md); each work folder below also has its own.
- **Evidence for my first contribution:** [PR #485](https://github.com/nikbearbrown/humanitarians-youtube/pull/485) ([diff](https://github.com/nikbearbrown/humanitarians-youtube/pull/485/files)). I can't post directly to the repo yet, so this week's work is on that PR's branch.
- **PM:** until 12-06 I had no confirmed PM, so the 12-02 and 12-03 reports name Prof. Brown. Tanmay confirmed on 12-06.

## What I did this week

- **RAGTruth inspection (12-02 to 12-03).** Folder: [2026-12-02-ragtruth-inspection/](../2026-12-02-ragtruth-inspection/README.md).
  - Downloaded the official RAGTruth release (Niu et al., ACL 2024, MIT license) and wrote a standard-library script that counts responses, label types and flags, and checks where each span offset points.
  - Every count matches the dataset's README: 17,790 responses, 14,289 labeled spans, and all 14,289 span offsets index into the response text.
  - Finding: 74% of "Subtle Baseless Info" spans (1,861 of 2,527) carry the `implicit_true` flag, meaning the annotators judged the content correct even though the source doesn't support it.
  - Evidence: [`scripts/inspect_ragtruth.py` at 83fdfa0](https://github.com/NilayRaut/humanitarians-fellowship/blob/83fdfa09e134225cf044378414be3c9c1d6b2ef3/scripts/inspect_ragtruth.py), [`research/ragtruth-notes.md` at 6272185](https://github.com/NilayRaut/humanitarians-fellowship/blob/6272185979ed7c859022825163823f0e0d49821e/research/ragtruth-notes.md), [commit 78b7d0e](https://github.com/NilayRaut/humanitarians-fellowship/commit/78b7d0e9b723c5c5142450740515de61385381ef).
- **Weekly deck and office hours (12-03).** Folder: [2026-12-03-weekly-presentation/](../2026-12-03-weekly-presentation/README.md). Built a six-slide deck and attended office hours; no host joined.
- **Prior-work reading and direction change (12-05 to 12-06).** Folder: [2026-12-05-prior-work-reading/](../2026-12-05-prior-work-reading/README.md).
  - Read two papers closely related to the `implicit_true` finding: VeriGray ([arXiv 2510.21118](https://arxiv.org/abs/2510.21118)) and Cao, Dong, Cheung, "Hallucinated but Factual!" ([ACL 2022](https://aclanthology.org/2022.acl-long.236/)). My reading of both papers is a first pass and not yet checked against them.
  - Dropped the paraphrase-consistency comparison: RAGTruth's label types don't include a fabricated-premise category, the paraphrase check would need fresh answers from generator models, some of which are retired, and paraphrasing applies only to the QA task.
  - New question: are RAGTruth's `implicit_true` spans actually correct, and does whether a detector flags them depend on its grounding rule rather than its skill?
  - Decision: the strict grounding rule (content not in the source counts as unsupported, even when true) is the primary label mapping; the lenient rule is a planned follow-up.
  - Evidence: [commit a8cc711](https://github.com/NilayRaut/humanitarians-youtube/commit/a8cc7111f4c3eb90e5983a5d74c98bc11481dabd).
- **Two Brutalist videos (12-06).** Both 3840×2160 landscape, narrated with an AI voice (Kokoro `am_onyx`), disclosed on the title card.
  - Progress update: [2026-12-06-progress-week-of-11-30/](../2026-12-06-progress-week-of-11-30/README.md), [watch on Drive](https://drive.google.com/file/d/1VlpQ6QrPJq8WN77ksrU0NLb7AiVfbVSp/view?usp=sharing) (65.2 s).
  - STEM/AI topic, "What is RAG, and why does it still make things up?": [2026-12-06-what-is-rag/](../2026-12-06-what-is-rag/README.md), [watch on Drive](https://drive.google.com/file/d/1aQXBVCko39BqfRNKIgex1cBU5qWoz7wZ/view?usp=sharing) (79.5 s).
  - Source files: [research repo commit 56630c8](https://github.com/NilayRaut/humanitarians-fellowship/commit/56630c8e5177d944fe237f97bddad24202527161); fellows folders in [commit 08c370a](https://github.com/NilayRaut/humanitarians-youtube/commit/08c370a2a5727602897763b37ede5fb9fc595f0a). SHA-256 for each master is in its folder's README.
  - The 9:16 vertical versions are missing this week; they follow next week.
- **Repo and reporting upkeep.** Research-repo history cleanup, PR #485 fixes, an hours tool for my own time log ([commit fb516f1](https://github.com/NilayRaut/humanitarians-fellowship/commit/fb516f15a86b365ff89041daf2b34d4b36fb83e2)), and reading the 12/06 reporting emails. Each block is a row in the hours file below.

## Hours

**20.78 h** for 2026-11-30 to 2026-12-06. Every row, with its times and evidence, is in [weekly-hours/2026-11-30-weekly-hours.md](../weekly-hours/2026-11-30-weekly-hours.md). Two 12-06 afternoon rows were added later from exact times and are marked "(added later)".

## Backfill: week of 2026-11-23 to 2026-11-29

Labeled as a backfill: this week was posted only in [PR #485](https://github.com/nikbearbrown/humanitarians-youtube/pull/485), with no weekly report of its own.

- **4.98 h, all on 2026-11-29:** onboarding videos and the example fellow folder (1.00 h), then setting up this Fellows folder: fork, README, research plan, hours log and the proposal folder (3.98 h).
- **Evidence:** [weekly-hours/2026-11-23-weekly-hours.md](../weekly-hours/2026-11-23-weekly-hours.md), [commit 022ae5fa](https://github.com/NilayRaut/humanitarians-youtube/commit/022ae5faec7a98ba308df43a8c69ae24eba9c123), [Frictional entry 2026-11-29](../2026-11-17-research-proposal/FRICTIONAL.md#2026-11-29).
- The [2026-11-17 proposal video](../2026-11-17-research-proposal/README.md) was made before I joined and is not counted in any week.

## Open items and next steps

1. Write the strict and lenient label-to-verdict mappings, an audit codebook (true / false / unverifiable / inferable from source), and my predictions, all before auditing.
2. Hand-audit the test-split `implicit_true` spans, with a self-agreement re-check on a subset several days later.
3. Check my reading of VeriGray and Cao et al. against the papers.
4. Build the vertical versions of both videos.
5. Open with my PM: paper scope and timeline, where fellowship code should live, a shared Drive folder for videos, and direct-post access to this repo.

## Notes

- PM feedback: not yet received.
- Claude drafted this report and the deck from my notes, folders and commits; I edited them. AI use for each piece of work is described in that folder's README and FRICTIONAL.md.
