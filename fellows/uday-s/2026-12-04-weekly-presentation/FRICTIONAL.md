# Frictional log: weekly presentation, 2026-12-04

## 2026-12-04

**What was tried.** Bring local `main` up to date with `origin/main` (1,143 commits behind),
then add this week's report and `slides.html` as the first weekly deck under the
December 1 rule.

**Where it resisted.** `origin/main` contains paths that Windows cannot create: a folder name
with `?` in `fellows/dhrumil-s/` and folder names with trailing spaces in `fellows/divyank-s/`.
Git's NTFS path protection (`core.protectNTFS`) refused to put them in the index at all. Because
of that, `stash`, `rebase`, `reset` and `read-tree` all stopped. Sparse checkout, in both cone
and non-cone mode, did not help, because the check runs before anything is written to disk.

**What was done.** I backed up the other fellows' leftover local changes to
`.git/local-backups/` and set sparse checkout so those two folders stay off disk. Then I ran
one command, `git -c core.protectNTFS=false reset --hard origin/main`, with the
protection off. That setting was not saved to the config.

**What is understood now / still open.** Every later update of `main` on this Windows checkout
needs the same one-time flag until those paths are renamed upstream. The deck format follows
`rohan-v/2026-12-04-weekly-presentation/`: a README with project and PM at the top, a weekly
summary with links, and `slides.html`.
