# Frictional log: Chapters 33, 8, 20, 21 and 26

## 2026-12-08. The detector that was confidently wrong

- **Report:** [README.md](README.md)
- **Project repository:** `Medhavy/medhavi-cancer` (private), branch `text-edits`
- **Pull request:** [#58](https://github.com/Medhavy/medhavi-cancer/pull/58)

**What I was working on.**

Fact-checking Chapters 33, 8, 20, 21 and 26, then applying the corrections and extending
the pull request. 1,976 workbook rows across five workbooks and fifteen tabs, four
verification passes per chapter, then 136 text edits in 31 commits, one per subsection,
plus a separate encoding commit for each chapter that needed one.

**What I tried, and what I expected.**

I have a small script that finds mojibake. Mojibake is what you get when text saved as
UTF-8 is read back as if it were Windows cp1252: an em dash stops being an em dash and
turns into three visible garbage characters in the published page. The script looks for
the characters that start those broken sequences, decides whether the run really does
decode back to something sensible, and reports what it finds.

I wrote the list of starting characters by hand, months ago, from the examples I had in
front of me at the time. Dashes, accented letters, a quotation mark. It had been right on
every chapter I had used it on, including Chapter 21 earlier in the same week, where it
found 87 broken characters and I repaired all of them.

**Where it resisted, and what I did next.**

On Chapter 26 it reported 22. For a chapter that size, in that subject, 22 felt low, and
that feeling is the only reason any of this got caught. So I stopped and inventoried
every non-ASCII character in all ten files by hand instead of trusting the count.

The chapter had 60. The script had missed 38, and 36 of those were Greek letters. A Greek
letter in UTF-8 starts with a byte that my hand-written list simply did not include, so
every alpha, beta, gamma and kappa in the file was invisible to it. In an immunotherapy
chapter, which is wall to wall interferon alpha and interleukin receptors, that is the
single worst category to be blind to.

The fix was to stop hand-writing the list. UTF-8 lead bytes run from C2 to F4, and cp1252
maps each of those to a character I can test for directly, so the correct list is
derivable from the encodings rather than guessed from examples. I rewrote the detector
that way and re-ran it over the four chapters I had already finished this week, including
Chapter 21 with its 87 repairs. All four came back clean, so nothing shipped wrong. That
is the part I want to be careful not to take credit for. It came out clean because those
chapters happened not to have Greek letters in them, not because the old detector was
doing its job.

**What was accepted, changed, or rejected.**

Accepted: all 136 corrections, in 31 commits. Changed: the detector, and with it the
Chapter 26 encoding commit, which went from 22 repairs to 60. I also wrote the miss into
the chapter's Evidence Document and into the pull request rather than quietly shipping
the better number, because the corrected count is only meaningful next to the one it
replaced.

Rejected: two findings that turned out to be the book's own conventions rather than
defects. A prose checker I run over my own suggested replacements flagged 27 problems in
Chapter 26, and most of them were the en dash in "Grade 3-4", the registered-trademark
sign, and markdown list items not ending in a period. Those are the book's typography and
the book's list style. I relaxed the checker rather than push the textbook's own
conventions out of my corrections. Three genuine British spellings in my review comments
did need fixing, and a "programmes" that had crawled into a suggested replacement for a
chapter that uses American spelling throughout.

**What I checked afterwards.**

Every FIND string asserted present in its file exactly once before the edit and absent
after it. Every source URL in every suggested replacement opened and the specific fact
read on the page, including the ones the automated pass had supplied, because several of
those pointed at the wrong paper. The clearest case: three toxicity figures in Chapter 26
were checked against CheckMate 069 when every other number in the passage comes from
CheckMate 067. The chapter said 55.5 percent, CheckMate 069 says 54, and the right answer
is 55.0.
