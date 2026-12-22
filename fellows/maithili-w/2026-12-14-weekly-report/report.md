# Weekly report — 2026-12-14 to 2026-12-20

**Project:** Medhavi cancer-textbook fact-check (figures)
**Project Manager:** Pooja Bernice Janarathinam
**Posted:** 2026-12-19, through pull request [#515](https://github.com/nikbearbrown/humanitarians-youtube/pull/515)

## What I worked on

1. **Finished the figure fact-check for every chapter** except Chapter 3, which is on hold. This week: Chapters 27, 33, 17, 18, 21, 22, 35 and 37 (19 figures, 156 issues), each built directly in the approved one-row-per-figure workbook layout.
   - [Chapter 27](../2026-12-14-figure-factcheck/Chapter27/) · [Chapter 33](../2026-12-14-figure-factcheck/Chapter33/) · [Chapter 17](../2026-12-14-figure-factcheck/Chapter17/) · [Chapter 18](../2026-12-14-figure-factcheck/Chapter18/) · [Chapter 21](../2026-12-14-figure-factcheck/Chapter21/) · [Chapter 22](../2026-12-14-figure-factcheck/Chapter22/) · [Chapter 35](../2026-12-14-figure-factcheck/Chapter35/) · [Chapter 37](../2026-12-14-figure-factcheck/Chapter37/)
2. **Chapters with no figures:** 20, 24, 29, 34, 36 and 38 were each audited, including their Git history for lost figures. Their inventories are in the same folder. Chapter 12's inventory (checked in November) is now posted in the [week of 2026-11-09](../2026-11-09-figure-factcheck/Chapter12/).
3. **Lost figures confirmed:** figures dropped in the July merge or by later commits were confirmed for Chapters 17, 18, 21 and 24. One image (breast TNM staging) is now used nowhere in the book. Restoring any of them is the professor's decision.
4. **Notable findings:** Chapter 17's Gleason figure shares its image and caption errors with Chapter 31's; Chapter 27 has two Contradicted claims; Chapter 35's caption credit conflicts with the copyright notice in its image; Chapter 33 includes a photograph of identifiable children whose permissions couldn't be confirmed.


## Human and AI work

- **Claude Code** ran each fact-check step (inventory, blind descriptions, source checks, report, JSON) and updated the workbook script for each chapter's citation style, checking every change against the chapters already built.
- **I** set the scope, checked counts and sources at each step, kept the blind step free of captions, made the urgency and placement decisions, and left all scientific judgments to the reviewer.
- **Corrected along the way:** quotes from summarizing helper agents in Chapter 18 were re-fetched and verified word for word; unsourced remarks in several reports were kept out of the issues; a fetch that disguised itself as a browser was blocked by auto mode and replaced with plain requests.

## Presentation

Presented at the team meeting on December 14. 

## Hours

15

## Frictional log

The figure work is logged in [../2026-12-14-figure-factcheck/FRICTIONAL.md](../2026-12-14-figure-factcheck/FRICTIONAL.md).