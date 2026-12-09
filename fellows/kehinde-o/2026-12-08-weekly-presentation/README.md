# Weekly presentation: Chapters 33, 8, 20, 21 and 26

**Week:** 8 December 2026
**Type:** Weekly presentation

- **Video content brief:** [VIDEO-BRIEF.md](VIDEO-BRIEF.md), the verified source material for this week's videos
- **Talking notes:** [talking-notes.pdf](talking-notes.pdf) · [talking-notes.html](talking-notes.html)
- **One-page sheet:** [chapters-33-8-20-21-26.pdf](chapters-33-8-20-21-26.pdf) (landscape, one page) ·
  [chapters-33-8-20-21-26.png](chapters-33-8-20-21-26.png) · [chapters-33-8-20-21-26.html](chapters-33-8-20-21-26.html)
- **Project repository:** `Medhavy/medhavi-cancer` (private), branch `text-edits`
- **Pull request:** [#58](https://github.com/Medhavy/medhavi-cancer/pull/58), open since 2 December 2026

![Chapters 33, 8, 20, 21 and 26](chapters-33-8-20-21-26.png)

## What it covers

Five chapters fact-checked and corrected this week: 33 (Hematologic Malignancies), 8
(Cancer Etiology and Carcinogenesis), 20 (Principles of Cancer Therapy), 21 (Surgical
Oncology) and 26 (Cancer Immunotherapy). 1,976 workbook rows across 15 tabs, 1,876
distinct claims, 193 of them needing a change. 136 text edits went in across 26 content
files in 31 commits, plus an encoding pass that repaired 157 broken characters and
stripped a byte-order mark from 23 files.

The sheet shows each chapter's main-tab rows as a row of marks, one mark per sentence
checked, in the order the sentences appear in the chapter. Grey where the book was right,
red where it was wrong. It is the quickest way to show how unlike each other these five
chapters are: Chapter 8 needed 23 corrections out of 104 rows, Chapter 20 needed 11 out
of 20.

Five findings carry the page:

- Chapter 26 announced breakthrough 2024 to 2025 results from "autophaga-targeting mRNA
  vaccines." There is no such vaccine class. The real pancreatic result it was reaching
  for is autogene cevumeran, where median recurrence-free survival was not reached in
  the eight patients with vaccine-induced T cells against 13.4 months in the eight
  without.
- Chapter 21 said several 3D-bioprinted constructs and stem cell therapies have received
  FDA and EMA approval. None has, for breast reconstruction or for anything else.
- Chapter 26 credited BNT122 with improved recurrence-free survival in melanoma. That
  result belongs to mRNA-4157, which the chapter names correctly one bullet later.
  BNT122's melanoma trial has a different endpoint in a different setting.
- Chapter 33 said soluble CD138 was elevated in 72% of TEAMM trial patients, confirming
  it as a biomarker of active disease. TEAMM was a trial of prophylactic levofloxacin in
  newly diagnosed myeloma. It measured no biomarker.
- Chapter 8 listed IARC Group 4 as a live classification. IARC retired it in 2019. One
  substance was ever placed in it.

Chapter 20 is the odd one out. 356 of the 892 words in section 20.4, just under 40
percent, are copied verbatim from a 2011 National Research Council report, a 2021
Manchester University Press book and a 2013 Institute of Medicine workshop summary, none
of them named. Most of that chapter's edits restore attribution rather than fix facts.

## Why this, this week

These were the next five chapters in the master workbook order, and PR #58 is the
deliverable they produced. The sheet is built to be read in about a minute, which is
what a weekly stand-up actually allows.

The mark strip is the one thing that is new this week. I described it in last week's
README and never actually built it. It comes out of looking at how The Pudding lays out
long sequences of discrete items so the texture carries the story rather than a summary
statistic, and from Dear Data's habit of shipping the key next to the marks instead of
in a caption somewhere else.

## Limits

The pull request is open, not merged, so none of these corrections are on the dev site
yet.

The 39.9 percent copying figure is section 20.4 of Chapter 20 measured against three
sources. It is not a figure for the chapter, for the week, or for the book, and it should
not be quoted as one.

Chapters 33 and 8 had no broken characters at all, so the encoding work this week is
entirely Chapters 20, 21 and 26. My own mojibake detector turned out to be missing a
whole class of broken character while I was working on Chapter 26, which is written up
in the frictional log.
