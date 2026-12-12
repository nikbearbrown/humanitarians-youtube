# Weekly presentation: Chapters 22, 24 and 34 to 38

**Week:** 10 December 2026
**Type:** Weekly presentation

- **Video content brief:** [VIDEO-BRIEF.md](VIDEO-BRIEF.md), the verified source material for this week's videos
- **Talking notes:** [talking-notes.pdf](talking-notes.pdf) · [talking-notes.html](talking-notes.html)
- **One-page sheet:** [chapters-22-24-34-38.pdf](chapters-22-24-34-38.pdf) (landscape, one page) ·
  [chapters-22-24-34-38.png](chapters-22-24-34-38.png) · [chapters-22-24-34-38.html](chapters-22-24-34-38.html)
- **Project repository:** `Medhavy/medhavi-cancer` (private), branch `text-edits`
- **Pull request:** [#58](https://github.com/Medhavy/medhavi-cancer/pull/58), open since 3 December 2026

![Chapters 22, 24 and 34 to 38](chapters-22-24-34-38.png)

## What it covers

The last seven chapters of the textbook: 22 (Radiation Therapy), 24 (Hormonal Therapy), 34
(Pediatric Solid Tumors), 35 (Rare and Miscellaneous Cancers), 36 (Palliative and Supportive
Care), 37 (Survivorship) and 38 (Global and Economic Burden). 1,594 workbook rows across 21
review tabs, 524 distinct main-tab sentences, 123 of them needing a change. 188 corrections
in total went in as 160 text edits across 41 content files in 40 commits, plus 58 broken
characters repaired and a byte-order mark stripped from 19 files in Chapters 22 and 24.

With this batch the whole book is done: 36 of the 38 chapters, which is every chapter that
was issued to me as a workbook. Chapters 17 and 18 never were.

The sheet shows each chapter's checked sentences as a row of marks, one per sentence, in the
order they appear in the chapter. Grey where the book was right, red where it was wrong. The
strips make the point that these seven chapters are not alike: Chapter 24 needed 12
corrections in 122 sentences, Chapter 38 needed 22 in 61.

Five findings carry the page:

- Chapter 38 carries the bare word "RECOMMENDATION." in the middle of a paragraph, with no
  list under it and no heading above it. It is a fragment of a heading from the Institute of
  Medicine's 2013 workshop summary on affordable cancer care, carried across with the copied
  text. No author writes that, which is what makes it the clearest evidence in the batch.
- Chapter 38 says that in the catastrophic phase of Medicare Part D, enrollees pay 5 percent
  coinsurance. That was true when it was written. The Inflation Reduction Act removed it in
  2024, so the sentence is now false rather than merely dated.
- Chapter 34 gives the residual-disease threshold for average-risk medulloblastoma as less
  than 1.5 cm. It is 1.5 cm squared. The threshold is an area, not a length, and NCI's PDQ
  states it as an area four separate times.
- Chapter 34 breaks a survival figure into three age bands of 44, 23 and 12 percent. Those
  sum to 79, so a fifth of the cohort is unaccounted for, and none of the three figures has a
  source.
- Chapter 22 quotes Harold Johns, the pioneer of Cobalt-60 therapy, as saying "if you can't
  see it, you can't hit it, and if you can't cure it, you can't cure it." The line is a
  three-step chain and its middle step has been dropped, which leaves a tautology.

Chapters 37 and 38 are the odd ones out, and in the same direction. 65 of the 188 corrected
rows trace to sources the book does not name, and 46 of those sit in those two chapters: 30
in Chapter 38 and 16 in Chapter 37. In Chapter 37 one copied sentence keeps both of its
source's numbers and rewords the clause joining them, so the sentence now reports the
opposite of what the study found. That is the argument for treating uncited copying as a
factual problem and not only a citation problem.

## Why this, this week

These were the last seven chapters in the master workbook order, and PR #58 is what they
produced. The sheet is built to be read in about a minute, which is what a weekly stand-up
actually allows.

The form is the same mark strip introduced on 8 December, kept deliberately rather than
replaced, because a series that changes its chart every week stops being comparable. The one
change is that the marks now count distinct sentences rather than workbook rows. Last week's
caption said "one mark per sentence" while the marks were actually rows, and a sentence can
carry several evidence rows, so the two were not the same number. Counting distinct IDs makes
the caption true.

## Limits

The pull request is open, not merged, so none of these corrections are on the dev site yet.

188 counts workbook rows needing a change. It is not a count of wrong sentences and not a
count of words.

65 is a floor, not a total. I traced sources only for rows I was already correcting, so the
real amount of uncited text in these chapters is higher and I have not measured it. I had a
proper word-level figure for week 13 and I do not have one here, which is written up in the
frictional log.

One Chapter 38 sentence is filed as unsourced rather than corrected. I searched Europe PMC's
full text, the open web and the four National Academies volumes the surrounding section comes
from, and did not find it.
