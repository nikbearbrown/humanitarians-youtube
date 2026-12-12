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