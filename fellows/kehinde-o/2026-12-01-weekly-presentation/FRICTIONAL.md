# Frictional log — Chapters 29, 3 and 4

## 2026-12-03 — Three chapters, and the edits that were right on paper and wrong in the file

- **Report:** [README.md](README.md)
- **Project repository:** `Medhavy/medhavi-cancer` (private), branch `text-edits`
- **Pull request:** [#58](https://github.com/Medhavy/medhavi-cancer/pull/58)

**What I was working on.**

Fact-checking Chapters 29, 3 and 4, then applying the corrections and opening the pull
request. 144 flagged rows across the main, AI-only and editorial tabs of three workbooks,
four verification passes per chapter, then 77 text edits in 15 commits, one per
subsection.

**What I tried, and what I expected.**

I expected the fact-check to be the hard part and the edits to be mechanical: find the
sentence, paste the replacement, commit. That was wrong, and it was wrong in a way worth
writing down.

**Where it resisted, and what I did next.**

The Suggested Phrases were correct as corrections and still could not be pasted in as
they stood. Eleven of them were written as the whole replacement paragraph while the
sentence I had flagged was only part of that paragraph, so applying them literally would
have duplicated the sentences around them. Two carried their own bullet marker into a
line that already had one. Two ended with a note addressed to the editor, in brackets,
which would have been printed in the textbook as if it were part of the chapter.

One of those was not cosmetic. In Chapter 3 the row about the 415-carcinogen figure was
raised partly because the sentence after it read "we will likely never know", which is
the voice of the paper it was copied from and not something a textbook can say. If I had
replaced only the flagged sentence, the "we" would have survived the edit that existed
to remove it.

I also found that the replacements had picked up the spelling of the papers they were
drawn from. Chapter 4 uses American spelling almost without exception, 57 instances of
"tumor" against 2 of "tumour", and my drafts would have pushed British spellings into it
and made a book-wide inconsistency slightly worse. The same applied to citation style:
the book names its sources in prose and carries no reference lists, so the parenthetical
citations I had drafted did not belong either.

So before each commit I read the paragraph the edit landed in, not just the sentence,
and checked the file's own conventions rather than the book's average.

**What was accepted, changed, or rejected.**

Accepted: all 77 corrections, in 15 commits. Changed: the shape of nearly every edit, as
above, and ED9 in Chapter 3, where I took the open decision to move section 3.2 onto
GLOBOCAN 2024 throughout rather than leave it split between editions, which meant
reopening a row I had already marked Approved and pulling the 2024 sex-specific figures
from the paper before I could write it. Rejected: ED6 in Chapter 3, which flagged the
`&lt;` entity as an error when it is the book's own convention, used 52 times across 12
chapters.

**What I checked afterwards.**

Every FIND string asserted present in its file exactly once before the edit and absent
after it. Every non-ASCII character in all 17 files inventoried by hand, to confirm no
broken encoding survived anywhere, rather than searching only for the two sequences I
already knew about.
