# Weekly presentation — Chapters 29, 3 and 4

**Week:** 1 December 2026
**Type:** Weekly presentation

- **Video content brief:** [VIDEO-BRIEF.md](VIDEO-BRIEF.md), the verified source material for this week's videos
- **Talking notes:** [talking-notes.pdf](talking-notes.pdf) · [talking-notes.html](talking-notes.html)
- **One-page sheet:** [chapters-29-3-4.pdf](chapters-29-3-4.pdf) (landscape, one page) ·
  [chapters-29-3-4.png](chapters-29-3-4.png) · [chapters-29-3-4.html](chapters-29-3-4.html)
- **Project repository:** `Medhavy/medhavi-cancer` (private), branch `text-edits`
- **Pull request:** [#58](https://github.com/Medhavy/medhavi-cancer/pull/58), open since 2 December 2026

![Chapters 29, 3 and 4](chapters-29-3-4.png)

## What it covers

Three chapters fact-checked and corrected this week: 29 (Clinical Trials and Regulatory
Pathways), 3 (Cancer Epidemiology and Risk Factors) and 4 (Genetics and Genomic
Instability in Cancer). 144 flagged rows verified, 77 corrections made across 15 files,
plus 15 broken characters repaired in Chapter 29.

The sheet shows each chapter's workbook rows as a row of marks, one mark per sentence,
grey where the text was verified and correct and red where it needed a correction. That
is the quickest way to show how different the three chapters are from each other:
Chapter 29 needed 16 corrections out of 107 rows, Chapter 3 needed 69 out of 86.

Four findings carry the page:

- Chapter 29 said the Food, Drug, and Cosmetic Act of 1906 established the FDA. That
  conflates two statutes. 1906 is the Pure Food and Drugs Act, the agency was not called
  the FDA until 1930, and the FDCA is 1938.
- Chapter 3 announced "the latest GLOBOCAN 2022 estimates" and was then assembled from
  four editions, including a 2007 report built on 2002 data. The section is now on
  GLOBOCAN 2024 throughout.
- Chapter 3 also still spoke in six different papers' first person. The textbook said
  "based on our MEDLINE search". It never ran one.
- Chapter 4 named only two of the three 2015 Nobel laureates in Chemistry. Paul Modrich
  was missing, and his mismatch repair work was credited to Lindahl and Sancar.

## Why this, this week

These were the three chapters in the master workbook order, and PR #58 is the deliverable
they produced. The sheet is built to be read in about a minute, which is what a weekly
stand-up actually allows.

## Limits

The pull request is open, not merged, so none of these corrections are on the dev site
yet. One finding in Chapter 29 is deliberately left at Pending: fixing the Pivotal Trials
heading would renumber two sections, which is a decision for the project manager, not mine.
The "tumour" spelling appears in both Chapter 29 and Chapter 4 but 118 times across 18
chapters, so it needs one book-wide sweep rather than two isolated fixes here.
