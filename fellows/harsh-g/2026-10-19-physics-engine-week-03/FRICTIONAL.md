# Physics Engine — Week 03

## 2026-10-19 to 2026-10-25 — first checks, baseline and CI
*Written 2026-12-16 (reconstructed from my work log, pull requests, CI runs and chat history; not written during the week)*

Hours Worked: 32 (my stated weekly hours; not a logged figure) · Meetings: Mon 19 Oct, Thu 22 Oct

**What I worked on**
- Ran the engine's own checks (`ci_check.py`, all passing) and read the parser, scorer and benchmark code.
- Checked that CI runs on pull requests, and merged PR #4 (a `.gitignore` fix).
- First baseline: a plain model (no tools) on the 16-problem golden set.
- Wrote an infrastructure-as-code research note (a Render Blueprint for the engine; Terraform for the rest).
- Merged Atharva's branch into `feature-harsh` and pushed it (the date is not recorded).

**What I tried, and what I expected**
- Tried: the baseline run with the original scorer, then rescored by value and by asked quantities only.
- Expected (from my plan of action): the first plain-LLM versus engine number, which had never been produced before; and CI running `ci_check.py` on every pull request.

**Where it resisted, and what I did next**
- The baseline scored 3 of 16 under the original scorer. Reading the outputs showed it rejected correct answers over naming, intermediate quantities and units. Rescored: 11 of 16 by value, and 15 to 16 of 16 on asked quantities. The third rule was chosen after seeing the results, and the document says so.
- About 90 frontend files showed as modified after switching branches (line endings and a rebuilt `dist/`). I confirmed with `git diff --ignore-cr-at-eol` that nothing real had changed, then restored them.
- `git add .` would have staged `frontend/.env.local` on branches cut from `main`, so I stage files by name.
- A key and a token were pasted into a chat at some point between 19 and 27 Oct. The key was replaced and I stopped pasting secrets.

**What Claude or another person contributed — accepted, changed, rejected**
- Claude wrote the scoring and rescoring scripts, the methodology and the research notes from the output I pasted back. I ran everything and checked the numbers against the files.
- Claude pointed out that the third scoring rule was chosen after seeing results; I kept that caveat in the document.
- Nothing else was rejected or changed.

**What I understand now, and what I still don't**
- Understand: a low score can come from the scorer and not the system. The baseline run date (about 19 Oct) is inferred, not logged.
- Still unsure: how much the plain-model baseline says about the parser on harder problems.

**Evidence**
- https://github.com/jashshah127/humanitariansai/pull/4 (CI on pull requests)
- https://github.com/jashshah127/humanitariansai/blob/feature-harsh/physics-engine/docs/baseline-methodology.md (the final version is dated 28 Oct)
- https://github.com/jashshah127/humanitariansai/blob/feature-harsh/physics-engine/docs/iac-research.md
