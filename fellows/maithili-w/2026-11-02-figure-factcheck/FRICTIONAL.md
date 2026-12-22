# Frictional log: Figure fact-check, Chapters 2, 4, 5, 6, 7 and 8

## Entry written 2026-12-06, describing work from the week of 2026-11-02 (backfill)

- **Working on:** The figure fact-check for Chapters 2, 4, 5, 6, 7 and 8, after the Chapter 1 pilot. I also started Chapter 3 and found it had no figures on the main branch; the professor asked me to skip it for now.
- **Tried / expected:** The same steps for each chapter: inventory, caption-blind image descriptions, fact-check against approved sources only, a JSON file with urgency levels for every issue (as the professor requested), and a review workbook. I expected each chapter to go faster now that the process was set.
- **Where it resisted / what I did next:**
  - A July merge (dba47eb) had dropped figures from Chapters 3, 4 and 6, and a text section from Chapter 8; I recorded these as chapter notes and didn't change the textbook.
  - In Chapter 2, Claude Code ran in auto mode, so I asked it to list every site it fetched and every web search it ran. It found notes based on search summaries and its own knowledge, which were removed, and one verdict was corrected.
  - The same error recurred across chapters: a histone "octamer" drawn with the wrong number of subunits (Chapters 1, 6 and 7).
  - Two blind runs on the same image (Chapter 2's 2.1.3 and Chapter 4's 4.3.3) found different minor problems, so a single reading can miss things.
- **What Claude or others contributed (accepted / changed / rejected):** Claude Code ran each step. I checked counts and sources at each stage, turned off auto mode for later sessions, and asked for sources to be audited. I decided to stop checking for identical images across chapters and treat each chapter's images as its own. I left all scientific judgments to the reviewer.
- **Understand now / still unresolved:** The source audit catches real problems, so it stays in every chapter. Still open: whether the figures lost in the merges should be restored, which is the professor's decision.
- **Files:** each `ChapterN/` folder holds the inventory, blind descriptions, report, JSON, the original review workbook and the v2 workbook (rebuilt later in the layout the professor approved), plus the images checked.