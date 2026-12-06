# Frictional log: Figure fact-check, Chapter 16, and the review workbook redesign

## Entry written 2026-12-06, describing work from the week of 2026-11-23 (backfill)

- **Working on:** The figure fact-check for Chapter 16 (18 figures), and the professor's request to redesign the review workbook so each figure can be understood from one row.
- **Tried / expected:** For Chapter 16, the same steps as before. For the workbook, a new script that builds one row per figure from the existing JSON, without redoing any fact-checking. I expected the redesign to be mostly a layout change.
- **Where it resisted / what I did next:**
  - Chapter 16: Figure 16.1.1 was the first figure in the project to pass. Four figures (16.4.3, 16.5.3, 16.6.1 and 16.6.3) show the wrong image, because their image files are swapped among themselves, and Figure 16.4.2 points to a file that doesn't exist. So 5 of the 18 figures currently show the wrong image or none.
  - During the Chapter 16 fact-check, Claude Code's safety system flagged the biology content, and the session switched from Opus 5.5 to Opus 5. I recorded the switch in the report.
  - I approved several file edits without checking which file each one touched. Afterwards I confirmed with git status that the textbook repository was unchanged; Claude Code had also edited the shared workbook script, in a way that left earlier chapters' output the same.
  - Workbook redesign: the first pilot still referred to files the professor never sees and to internal claim IDs, and some Level 1 errors had no source shown. I removed the references, added image/caption tags and a one-line "why it needs review" summary, and added sources for every issue that has one. The professor approved the Chapter 1 pilot.
- **What Claude or others contributed (accepted / changed / rejected):** Claude Code ran the Chapter 16 steps and wrote the v2 script. I set the requirements from the professor's email, rejected changes that made the sheet harder to read (such as splitting a figure across two rows), and kept the scope to what she asked for.
- **Understand now / still unresolved:** A reviewer only sees the workbook, so every cell has to make sense on its own. Still open: whether the professor wants the four swapped images and the broken link fixed in the textbook.
- **Files:** `Chapter16/` holds the inventory, blind descriptions, report, JSON, the original and v2 workbooks, and the images checked. `build_figures_workbook.py` is the original workbook script; `build_figures_review_v2.py` builds the one-row-per-figure layout from each chapter's JSON.