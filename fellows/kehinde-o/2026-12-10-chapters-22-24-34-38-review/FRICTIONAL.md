# Frictional log — Fact-Checking Chapters 22, 24 and 34 to 38

## The count I could not make honest

I wanted to report the share of Chapters 37 and 38 that is copied text, the way I measured
1,375 words in week 13 with a shingle sweep. I could not do it to the same standard here.
The week 13 figure came from running a sweep against sources I had already identified. In
these chapters I found the sources the other way round, one row at a time, while correcting
them, so the set is biased towards rows I was already looking at.

So the video says 65 rows and calls it a floor, rather than converting it into a word count
or a percentage that would look more impressive and mean less. That is the second time this
has come up on this project, and the rule I am keeping is that a number has to come from a
measurement I actually ran over a defined population, not from adding up what I happened to
notice.

## The row I closed as unsourced

Chapter 38, main row 170. I searched Europe PMC's full-text index for the exact phrasing,
searched the open web, and read the four National Academies volumes that the rest of that
section comes from. Nothing. The temptation at that point is to attach the most plausible
citation and move on, which is precisely the defect I had spent seven chapters removing. I
wrote in the workbook that I could not find the source and said what I had searched.

It is a weaker row than the others and it is in the video anyway, as B09, because what I do
when I cannot answer is part of the work.

## The sheet would not fit on one page

The weekly one-pager is a landscape letter page and has been since week 11. Five chapters
fit in two columns. Seven did not, in any arrangement.

I tried shrinking the type first, which did not help, and that was the clue: the problem was
not density but `break-inside: avoid` on each chapter block. A chapter that does not fit the
remaining height is pushed whole to the next page, so the first page ends three-quarters
empty and the page count still says two. Two different character-count estimators picked bad
column splits because they could not see how each before-and-after cell wraps.

In the end I stopped estimating and wrote `pick_split.py`, which renders all fifteen
contiguous three-column splits and reports the page count for each, then takes the most even
split that fits on one page. With the type shaved and the mark strip's row pitch reduced, 2/2/3
fits. The script is worth keeping, because this will happen again the moment a batch size
changes.

## What Claude did

Claude ran the source lookups I directed, drafted the reviewer comments and suggested
phrases, wrote the generators for the sheet and the talking notes, and found the
`break-inside` behaviour above after I had wrongly assumed the sheet was simply too dense.

I accepted the correction counts, the chapter-by-chapter breakdown and the layout fix. I
rejected the first framing of the batch, which led on copying for all seven chapters when it
only holds for five, and B01 now says which two are the exception. I also rejected an earlier
version of the one-pager whose opening line quoted 123 corrections while the chapter counts
below it summed to 188: the first was main-tab sentences, the second was all rows across all
tabs, and putting them next to each other without saying so would have read as an error.

## One carried-forward fix

Last week's build logged a skin warning: the palette is `claude` but the outro card was
`HaiTitleOutro`, and the outro law wants the matching card. B11 uses `ClaudeTitleOutro` here.
