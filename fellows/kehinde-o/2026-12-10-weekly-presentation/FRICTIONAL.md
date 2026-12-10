# Frictional log — weekly presentation, 10 December 2026

## Seven chapters would not fit the page

The one-pager has been a single landscape letter page since week 11, and five chapters fit
comfortably in two columns. Seven did not fit in any arrangement I tried.

My first assumption was density, so I shrank the type. It did not help, and that was the
useful signal: the constraint was `break-inside: avoid` on each chapter block. A chapter that
does not fit in the height remaining is pushed whole onto the next page, so page one ends
three-quarters empty and the document still runs to two pages. I then wrote two different
estimators to pick a better three-column split, one on character count and one modelling the
line wrap, and both chose splits that overflowed, because neither could see how the
before-and-after cells actually wrap against each other.

What worked was to stop estimating. `pick_split.py` renders all fifteen contiguous
three-column splits, counts the pages in each PDF, and returns the most even split that comes
back as one page. With the body type shaved and the mark strip's row pitch cut from 24 to
19.5, the answer is 2/2/3. The script stays in the toolchain, because the next batch of a
different size will hit this again.

## Two totals that looked like a contradiction

The first draft of the sheet opened by saying 123 corrections, while the seven chapter
headings below it summed to 188. Both were right: 123 is main-tab sentences needing a change,
188 is rows needing a change across the main, AI-Only and editorial tabs. Sitting next to each
other with no explanation, they read as an arithmetic error in my own work.

The lede now quotes 188, the same number the chapters sum to, and the sentence-level figure
appears only in the key under the mark strip where it is labelled as sentences. A sheet whose
own numbers appear to disagree is worse than one that reports less.

## A caption that had been wrong since last week

Checking the mark strip against the data showed that the marks were one per workbook row,
while the caption said one per sentence. A sentence can carry several evidence rows, so for
Chapter 22 the difference was 81 against 59. The strips were not wrong, the caption was.

I changed the marks to count distinct sentence IDs so the caption is literally true, which
makes this week's strips slightly shorter than last week's would have been for the same
chapters. That is a break in comparability across weeks, and the README says so rather than
leaving it to be noticed.

## The measurement I did not make

Week 13 reported 1,375 words copied from twelve uncited sources, from a shingle sweep over
sources I had already identified. I wanted the equivalent here and cannot defend one. In these
chapters I found the sources one row at a time while correcting them, so the population is
whatever I happened to be looking at, not a defined set. The sheet reports 65 rows and calls
it a floor.

## What Claude did

Claude pulled the row counts and decisions out of the REVIEWED workbooks, generated the sheet
and the talking notes, built the video brief from the filed reviewer comments, and diagnosed
the `break-inside` behaviour after I had put the layout problem down to density.

I accepted the counts, the layout fix and the sentence-level correction to the mark strip. I
rejected a first version of the sheet that led on copying for all seven chapters, since the
frame does not fit Chapters 34 and 35, and the lede and the talking notes now name those two
as the exception.
