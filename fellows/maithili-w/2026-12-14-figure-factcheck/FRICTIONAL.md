# Frictional log: Figure fact-check, week of 2026-12-14

## Entry written 2026-12-19: Chapters 27, 33, 17, 18, 21, 22, 35 and 37, and the chapters with no figures

- **Working on:** Finishing the figure fact-check for every remaining chapter: Chapters 27, 33, 17, 18, 21, 22, 35 and 37 (19 figures), plus Chapters 20, 24, 29, 34, 36 and 38, which have no figures and were audited for lost figures only.
- **Tried / expected:** The same seven steps for each chapter with figures, and an inventory alone for the others. I expected the later chapters to be quick, since several had only one or two figures.
- **Where it resisted / what I did next:**
  - Chapter 27: Opus 5.5's safeguards flagged the biology content in several sessions, and Opus 5 finished those steps. I recorded which model ran each step in the JSON.
  - Chapter 18: the report's quotes from cancer.gov came from helper agents that summarize pages, so I asked for every page to be fetched again as raw text. All 78 quotes matched. From then on, I asked each report to fetch pages itself.
  - Chapter 17's Gleason image is byte-identical to Chapter 31's and has the same two caption errors, so a fix should go into both chapters.
  - Lost figures were confirmed for Chapters 17, 18, 21 and 24, all dropped in the July merge or by later commits. The breast TNM staging image is now used nowhere in the book.
  - Chapter 35's caption credit says the U.S. Government has "reuse rights", while the image itself says "certain rights". Chapter 33 includes a photograph of identifiable children whose permissions couldn't be confirmed. Both are left for the reviewer.
  - Auto mode blocked one fetch that disguised itself as a browser to get past a website's protections; it used plain requests instead.
  - A VS Code tab open in the editor gets passed to Claude Code as context, so before each blind step I close every tab, so the captions can't leak in.
- **What Claude or others contributed (accepted / changed / rejected):** Claude Code ran each step and updated the workbook script for each chapter's citation style, checking every change against the chapters already built. I declined its suggestions to reword captions, crop images, or restore lost figures, since I don't change the textbook.
- **Understand now / still unresolved:** Figures are lost through merges, ordinary commits and renames, and some survive in other chapters. Still open: the update pass for Chapters 1, 2, 5, 7, 11 and 25, Chapter 3, and the professor's decisions on lost figures and image permissions.
- **Files:** each `ChapterNN/` folder holds that chapter's inventory, and for chapters with figures also the blind descriptions, report, JSON, v2 review workbook and images checked.