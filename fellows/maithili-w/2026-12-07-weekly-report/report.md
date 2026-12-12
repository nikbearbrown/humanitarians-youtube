# Weekly report — 2026-12-07 to 2026-12-13

**Project:** Medhavi cancer-textbook fact-check (figures)
**Project Manager:** Evin Gultepe
**Posted:** 2026-12-12, through pull request [#515](https://github.com/nikbearbrown/humanitarians-youtube/pull/515)

## What I worked on

1. **Figure fact-check for Chapters 26, 23, 30 and 31** (35 figures, 212 issues), each built directly in the approved one-row-per-figure workbook layout.
   - **Chapter 26** (6 figures, 42 issues): two caption/image conflicts, and the checkpoint figures repeat the drawing errors found in Chapter 16. [Folder](../2026-12-07-figure-factcheck/Chapter26/)
   - **Chapter 23** (7 figures, 43 issues): two Contradicted claims; three figures lost (two in the July merge, one deleted by an audit commit). [Folder](../2026-12-07-figure-factcheck/Chapter23/)
   - **Chapter 30** (10 figures, 64 issues): the cervical AI infographic labels accuracy (AUC) numbers as sensitivity. Two figures from older pages, now belonging to Chapter 17, were dropped in the July merge. [Folder](../2026-12-07-figure-factcheck/Chapter30/)
   - **Chapter 31** (12 figures, 63 issues): one figure's image file is a 2-byte stub; the original was recovered from git history and checked. Three Contradicted claims, and one figure passed (simplified). [Folder](../2026-12-07-figure-factcheck/Chapter31/)

2. **Reporting:** posted this week's work and the earlier weeks to this folder, and sent my weekly task update.

## Human and AI work

- **Claude Code** ran each fact-check step (inventory, blind descriptions, source checks, report, JSON) and updated the workbook script for each chapter's citation style.
- **I** set the scope and priorities, checked counts and sources at each step, made the urgency and placement decisions, and left all scientific judgments to the reviewer.
- **Corrected along the way:** a contradicted title tagged as an image issue (changed to a caption issue), and claims that would have shown as unlinked until the script was updated for each chapter.

## Presentation

Presented on Monday, December 7: [slides.html](slides.html) (the original deck is [slides-2026-12-07.pdf](slides-2026-12-07.pdf)).


## Frictional log

The figure work is logged in [../2026-12-07-figure-factcheck/FRICTIONAL.md](../2026-12-07-figure-factcheck/FRICTIONAL.md).