# Frictional log: weekly presentation, 2026-12-08

## 2026-12-08

**What was tried.** Prepare this week's report and `slides.html` from the work merged in
[nikbearbrown/humanitarians-youtube#554](https://github.com/nikbearbrown/humanitarians-youtube/pull/554):
Mycroft episode 16, the on-call explainer, and step 1 of the Retail Investor Anxiety Index.

**Where it resisted.** Local `main` was behind again, and updating it still needs
`git -c core.protectNTFS=false`, because `origin/main` still contains the two folders whose
names Windows can't create (in `fellows/dhrumil-s/` and `fellows/divyank-s/`). Before
updating, I checked that the local copies of this week's folders matched `origin/main`
byte for byte.

**What was done.** Built the deck from the episode's beat sheet, its `SOURCES.md` and the
frictional log, so every number on a slide can be traced back to the recorded run. I used
the same format as the 2026-12-04 deck.

**What is understood now / still open.** The deck's main point is that a headline number
that defaults to 50 can't show it's broken. The port needs a "no data" state, and that
belongs in step 6's design, not in a slide.
