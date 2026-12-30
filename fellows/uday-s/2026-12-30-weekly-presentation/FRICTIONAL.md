# Frictional log: weekly presentation, 2026-12-30

## 2026-12-30

**What was tried.** Prepare this week's report and `slides.html` from the work merged in
[nikbearbrown/humanitarians-youtube#712](https://github.com/nikbearbrown/humanitarians-youtube/pull/712):
Mycroft episode 19, the video-encoding explainer, and step 4 of the Retail Investor Anxiety
Index.

**Where it resisted.** Very little this week. `fellows/asheesh-n/` still has a folder name ending
in `?`, which Windows can't create, so updating `main` still needs that folder excluded and the
one-command `core.protectNTFS=false` flag.

**What was done.** Regenerated the sparse-checkout list from `origin/main` before updating, which
is what last week's entry concluded. The update went through on the first try. Took the deck's
figures from the two beat sheets, their `SOURCES.md` files, the step-4 frictional log and the
commit message, and checked the list of step-4 defects against the fixture manifest.

**What is understood now / still open.** Regenerating the list first works, so it stays as the
routine. The report keeps what I checked separate from what only the commit records (the mutation
run and `npm run verify`).
