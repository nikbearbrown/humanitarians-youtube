# Frictional log: Figure fact-check, week of 2026-12-07

## Entry written 2026-12-10: Chapter 26

- **Working on:** The figure fact-check for Chapter 26 (Cancer Immunotherapy, 6 figures), the next chapter in my priority order.
- **Tried / expected:** The same seven steps, with the workbook built directly in the approved one-row-per-figure layout.
- **Where it resisted / what I did next:**
  - The two checkpoint figures (26.2.2 and 26.2.3) repeat the drawing errors from Chapter 16's checkpoint figures: antibodies attached by the base of the Y, and CD28 and B7-1 touching in the wrong panel.
  - Two caption/image conflicts: the CTLA-4 figure draws CD28 and B7-1 apart in its "Active" panel, and the melanoma biopsy caption says "no viable tumor" over an image of densely packed cells.
  - After a Claude Code update, auto mode kept switching back on. I decided to keep it on for most steps, since the source audit checks every search afterwards. I first thought starting the blind session inside images/ would protect the captions, but Claude Code's own notice showed auto mode allows reads outside the starting folder. So I turn auto mode off for the blind step only.
- **What Claude or others contributed (accepted / changed / rejected):** Claude Code ran each step and updated the workbook script for this chapter's citation style, without changing any earlier chapter. I kept the antibody drawing error at Level 1, consistent with Chapter 16.
- **Understand now / still unresolved:** The same AI drawing errors recur across chapters. Still open: whether NCI Visuals Online records can ever be reached to confirm image credits.
- **Files:** `Chapter26/` holds the inventory, blind descriptions, report, JSON, the v2 review workbook, and the images checked.



## Entry written 2026-12-10: Chapters 23, 30 and 31

- **Working on:** The figure fact-check for Chapters 23 (Chemotherapy, 7 figures), 30 (10 figures) and 31 (12 figures), continuing in priority order.
- **Tried / expected:** The same seven steps for each chapter, with the inventory now checking every merge and ordinary commit for lost figures.
- **Where it resisted / what I did next:**
  - Chapter 23: three figures were lost. The July merge dropped two hormone-therapy figures (which now belong with Chapter 24), and an ordinary audit commit deleted a radiopharmaceuticals figure even though the audit's own log says it was only flagged for review. Two claims are Contradicted, including the "ATR-Induced Damage" title. The workbook first tagged that title as an image issue; I asked for it to be corrected to a caption issue, since it's Level 1.
  - Chapter 30: no figures lost from this chapter, but the July merge dropped two figures from older pages that now belong to Chapter 17; I noted them for that chapter's check. In the cervical AI infographic, NCI's press release gives the numbers as accuracy (AUC) while the infographic labels them as sensitivity; it's left open which one has the metric wrong.
  - Chapter 31: Figure 31.4.2's image file is a 2-byte stub, left by a rename commit. I recovered the original from git history into my working folder, without changing the repository, checked it as the intended image, and recorded the broken file as its own issue. Three claims are Contradicted, including the caption's definition of the Gleason score. Overlay text on two clinical images (a date and the word "GROVER") is flagged for the reviewer, without guessing what it refers to. My computer went to sleep during the fact-check, so the source audit re-checked every quote; all 61 matched. Figure 31.9.1 passed (simplified), only the second figure in the project to pass.
- **What Claude or others contributed (accepted / changed / rejected):** Claude Code ran each step and the source audits, and updated the workbook script for each chapter's citation style; each change was checked against the chapters already built. I rejected suggestions to crop the overlay text or to rerun from another network, since I don't change the textbook and NCI Visuals Online is down everywhere.
- **Understand now / still unresolved:** Figures are lost in more ways than merges: ordinary commits and file renames too. The broken image was graded Level 2 here but Level 3 in Chapter 25, which the reviewer should make consistent. Still open: the professor's decisions on lost and broken figures.
- **Files:** `Chapter23/`, `Chapter30/` and `Chapter31/` each hold the inventory, blind descriptions, report, JSON, the v2 review workbook, and the images checked.