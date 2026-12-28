# Physics Engine — Week 01

## 2026-10-05 to 2026-10-11 — getting up to speed and my own branch
*Written 2026-12-16 (reconstructed from my work log, pull requests, CI runs and chat history; not written during the week)*

Hours Worked: not recorded (no dated work record for this week) · Meetings: Mon 5 Oct, Thu 8 Oct

**What I worked on**
- Read through the project files to understand the engine: a physics problem solver where the model only reads the problem and Python does the maths.
- Made my own branch, `feature-harsh`, starting from Atharva's `feature-atharva`.
- Looked at what pushing to GitHub needs: a token, and Jash adding my account as a collaborator.

**What I tried, and what I expected**
- Tried: fetch the remote branches, create `feature-harsh` from `origin/feature-atharva`, and pull in Atharva's work in PyCharm.
- Expected (from my plan of action for this week): clone the repo, run `ci_check.py` and confirm all 12 checks pass, and read the parser and scorer code in full.

**Where it resisted, and what I did next**
- A pull command failed because it was missing the remote name `origin`. I corrected it.
- Pushing needs authentication (a classic personal access token with repo scope; fine-grained tokens often fail against another account's repository) and Jash adding my account as a collaborator. Pulling and local branching did not. The number of steps was frustrating for what felt like a simple task.
- Learned not to commit the `.idea` settings folder.
- The plan's week 1 checks, CI and staging tasks did not start this week. They were done from 19 Oct (weeks 03 and 04).

**What Claude or another person contributed — accepted, changed, rejected**
- Claude summarised the project files, listed inconsistencies between the docs (card counts, benchmark results, golden-set size, a wrongly labelled slide file) and explained the Git and GitHub steps.
- I ran the commands myself. Accepted: Claude's correction of the pull command. Nothing else was rejected or changed.

**What I understand now, and what I still don't**
- Understand: pulling and branching are local; pushing needs a token and collaborator access.
- Not yet done or understood: the engine's checks, CI and staging. The plan put them in this week; they began on 19 Oct.

**Evidence**
- Branch: https://github.com/jashshah127/humanitariansai/tree/feature-harsh
- No linkable file for this week. The only record is my Claude chat of 9 Oct, which is not shared.
