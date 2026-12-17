# Physics Engine — Week 03

## 2026-10-19 to 2026-10-25 — first checks, baseline and CI
*Written 2026-12-16 (reconstructed from my work log, pull requests, CI runs and chat history; not written during the week)*

Hours Worked: 32 (my stated weekly hours; not a logged figure) · Meetings: Mon 19 Oct, Thu 22 Oct

**What I worked on**
- Ran the engine's own checks (`ci_check.py`, all passing) and read the parser, scorer and benchmark code.
- Checked that CI runs on pull requests, and merged PR #4 (a `.gitignore` fix).
- 19 Oct: first baseline, a plain model (no tools) on the 16-problem golden set (strict score 3 of 16), and a first script to rescore it by value.
- Wrote an infrastructure-as-code research note (a Render Blueprint for the engine; Terraform for the rest).
- Found that `server.py` starts without `JWT_SECRET` or an API key, so `/health` stays ok while `/solve` returns 401, and listed gaps in CI: checks not required on `main`, a path filter that skips pull requests outside `physics-engine/`, and no run on a push to `main`.

**What I tried, and what I expected**
- Tried: the baseline run with the original scorer. The rescoring by value and by asked quantities only was finished on 26 Oct (week 04).
- Expected (from my plan of action): the first plain-LLM versus engine number, which had never been produced before; and CI running `ci_check.py` on every pull request.

**Where it resisted, and what I did next**
- The baseline scored 3 of 16 under the original scorer. Reading the outputs showed it rejected correct answers because of variable names. I wrote a script that ignores names. Its results (11 of 16 by value, 15 to 16 of 16 on asked quantities) and the caveat that the third rule was chosen after seeing the results are in week 04.
- Plan week 3 items (stratified sampling plan, parse-accuracy evaluation, monitoring, findings document) did not start this week. They were done 27 to 29 Oct (week 04). This week's work was the plan's week 1 and 2 items.
- A key and a token were pasted into a chat at some point between 19 and 27 Oct. The key was replaced and I stopped pasting secrets.

**What Claude or another person contributed — accepted, changed, rejected**
- Claude wrote the rescoring script and the research note from the output I pasted back. I ran everything and checked the numbers against the files.
- Nothing else was rejected or changed.

**What I understand now, and what I still don't**
- Understand: a low score can come from the scorer and not the system. The baseline was run on 19 Oct (work log).
- Still unsure: how much the plain-model baseline says about the parser on harder problems.

**Evidence**
- https://github.com/jashshah127/humanitariansai/pull/4 (CI on pull requests)
- https://github.com/jashshah127/humanitariansai/blob/feature-harsh/physics-engine/docs/baseline-methodology.md (version 3, updated 26 Oct)
- https://github.com/jashshah127/humanitariansai/blob/feature-harsh/physics-engine/docs/iac-research.md
