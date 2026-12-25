# Frictional log: weekly presentation, 2026-12-23

## 2026-12-23

**What was tried.** Prepare this week's report and `slides.html` from the work merged in
[nikbearbrown/humanitarians-youtube#667](https://github.com/nikbearbrown/humanitarians-youtube/pull/667):
Mycroft episode 18, the personal-spending explainer, and step 3 of the Retail Investor Anxiety
Index.

**Where it resisted.** Updating local `main` failed partway through. Upstream had renamed the
`fellows/dhrumil-s/` and `fellows/divyank-s/` folders, so they are no longer a problem. But a new
folder in `fellows/asheesh-n/` has a name ending in `?`, which Windows can't create. My
sparse-checkout list still excluded the old two and not the new one. The index also still held
directory entries from the earlier sparse-index setup, so the reset failed with
"unknown file mode".

**What was done.** Rebuilt the sparse-checkout list from `origin/main`, excluding only
`fellows/asheesh-n/`. Rebuilt the index from `HEAD` with `read-tree`, then reset to
`origin/main` with the same one-command `core.protectNTFS=false` flag as before. Built the deck
from the episode's beat sheet and the step-3 frictional log, in the same format as previous
weeks.

**What is understood now / still open.** The sparse-checkout list has to follow upstream: when
a fellow adds or renames a folder with a Windows-invalid name, it needs regenerating. Generating
it from `git ls-tree origin/main` each time is more reliable than editing it by hand.
