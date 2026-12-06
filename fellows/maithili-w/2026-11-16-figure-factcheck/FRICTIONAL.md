# Frictional log: Figure fact-check, Chapters 15, 25, 28 and 32

## Entry written 2026-12-06, describing work from the week of 2026-11-16 (backfill)

- **Working on:** The figure fact-check for Chapters 15, 25, 28 and 32, following the priority order I set for the remaining chapters. I also pulled the latest version of the textbook's main branch and recorded which already-checked figures had changed.
- **Tried / expected:** The same steps for each chapter. I expected Chapter 32 (2 figures) to be quick, and Chapter 25 (14 figures) to take longest.
- **Where it resisted / what I did next:**
  - Chapter 25: Figure 25.4.1 pointed to a `.jpg` file that doesn't exist; a `.gif` of the same name does. I checked the `.gif` as the intended image and recorded the broken link as its own issue.
  - Chapter 28: two images are `.svg` files, which the blind step and the workbook script couldn't read directly, so they were converted to PNG copies for viewing only. One label is misspelled "Hydrophiliic".
  - Chapter 32: the source audit dropped one cited article because it wasn't a review, and quotes from two reviews were checked word for word against the full text.
  - The main branch update changed figures or captions in Chapters 1, 2, 5, 7, 11 and 25, which were already checked. I listed every change for a later update pass rather than redoing those chapters at once.
- **What Claude or others contributed (accepted / changed / rejected):** Claude Code ran each step and the source checks. I checked counts and sources, kept only the simplified claims that were actually inaccurate as issues, and left scientific judgments to the reviewer.
- **Understand now / still unresolved:** The textbook keeps changing on its branches, so each workbook reflects the version checked on its date. Still open: the update pass for the six changed chapters.
- **Files:** each `ChapterN/` folder holds the inventory, blind descriptions, report, JSON, the original review workbook and the v2 workbook (rebuilt later in the layout the professor approved), plus the images checked.