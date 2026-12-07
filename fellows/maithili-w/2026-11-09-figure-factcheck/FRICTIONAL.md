# Frictional log: Figure fact-check, Chapters 9, 10, 11, 13 and 14

## Entry written 2026-12-06, describing work from the week of 2026-11-09 (backfill)

- **Working on:** The figure fact-check for Chapters 9, 10, 11, 13 and 14. I also checked Chapter 12 and found it has never had any figures, and found that a new Chapter 3 figure on the visual-edits branch pointed to an image file that doesn't exist.
- **Tried / expected:** The same steps as before for each chapter, plus a progress tracker for all 38 chapters. I expected these chapters to go quickly, since the process was settled.
- **Where it resisted / what I did next:**
  - Merges had dropped figures from Chapter 10 (the two apoptosis pathway figures) and Chapter 13 (a metastasis figure). I recorded them as chapter notes and didn't change the textbook.
  - Chapter 13 has a whole section duplicated in its text, and its Figure 13.1.1 caption is NCI's text while the image doesn't appear to be NCI's illustration. I recorded both for the professor.
  - In Chapter 11, Claude Code found a bug in its own fetch script that had pulled the wrong article for one review. It discarded that text and checked every other citation.
  - In Chapter 14, the inventory step opened the images, which it isn't meant to do. The blind step still ran in a separate session, so it stayed independent, and I added "Don't open or view the image files" to the inventory prompt from then on.
- **What Claude or others contributed (accepted / changed / rejected):** Claude Code ran each step and the source audits. I checked counts and sources, decided where each finding belonged, and left scientific judgments to the reviewer. I set up a project Python environment so the workbook script didn't need rebuilding each time.
- **Understand now / still unresolved:** Some figures are being added or changed on branches other than main, so the workbooks reflect main as of the date they were checked. Still open: the professor's decision on the lost figures and on Chapter 3.
- **Files:** each `ChapterN/` folder holds the inventory, blind descriptions, report, JSON, the original review workbook and the v2 workbook (rebuilt later in the layout the professor approved), plus the images checked.