# Frictional log: Figure fact-check, Chapter 19

## Entry written 2026-12-06, describing work from the week of 2026-11-30

- **Working on:** The figure fact-check for Chapter 19 (5 figures), the first chapter built directly in the new one-row-per-figure workbook layout. The rebuild of the other chapters' workbooks this week is recorded in `../2026-11-30-weekly-report/FRICTIONAL.md`.
- **Tried / expected:** The same steps as earlier chapters, with the workbook built by the v2 script instead of the original one.
- **Where it resisted / what I did next:**
  - Figure 19.3.2 ("Incisional vs. Excisional Biopsy") was dropped from the chapter in a September merge (d69fbd8), not the July one. So the July merge isn't the only one that lost figures, and later chapter inventories now check every merge.
  - Two claims in the sentinel lymph node figure (19.3.1) are contradicted by NCI: the lymph nodes are drawn in the wrong place, and further dissection is shown as required when NCI says it's optional.
  - NCBI Bookshelf and the NCI image library couldn't be reached, so several claims stayed Not found. A possible NCI source for the circulating tumor cell image came only from a search summary, so I kept it out of the issues and recorded it as an unverified lead.
  - One cited review is classed as a review in PubMed but as a research article in PMC; I went by PubMed's classification and noted it, and neither claim depends on it alone.
  - After a Claude Code update, auto mode had switched itself back on, and a new prompt asked before reading files outside the session's folder. I turned auto mode off again and allowed only the reads the step needed.
- **What Claude or others contributed (accepted / changed / rejected):** Claude Code ran each step and updated the v2 script for this chapter's citation style. It kept one urgency call (the slice-count mismatch at Level 2) that went against the "choose the more urgent level" rule and flagged it openly, so I left it for the reviewer.
- **Understand now / still unresolved:** Later merges can drop figures too, so checking only the July merge isn't enough. Still open: whether the professor wants Figure 19.3.2 restored.
- **Files:** `Chapter19/` holds the inventory, blind descriptions, report, JSON, the v2 review workbook, and the images checked.