# Frictional log — Never More Than Twice

## 2026-12-06 — Ring all-reduce, measured

- **Video:** not yet published
- **Drive:** [Medhavy_Kehinde / STEM Topic / never-more-than-twice](https://drive.google.com/drive/folders/1mWoL1LnLlGTkZ1crMTQ7V6ESD9Sdy9Vl?usp=drive_link)
- **Report:** [REPORT.md](REPORT.md)
- **Source project:** github.com/Kenny0bi/gradmesh
- **Paired report:** [Fact-Checking Chapters 29, 3 and 4](../2026-12-06-chapters-29-3-4-review/)

**What I was working on.**

The STEM explainer for week 13, built on my own project: why each worker in ring all-reduce
sends under twice its gradient.

**What I tried, and what I expected.**

I reran the repo's own tests rather than copying the README. The byte counts matched
2D(N-1)/N at 2, 3, 4, 5 and 8 workers to within two bytes, the four workers ended bit for bit identical after
60 steps, and the largest difference from one process training alone was 2.98e-08.

**Where it resisted, and what I did next.**

Two of my README's numbers needed a closer look. "138,412 of 203,530 parameters exactly
equal" did not reproduce: I get 140,635, the same on three runs, because the count depends
on the NumPy and BLAS build. "67 values disagreed" did reproduce, but only as the count
beyond a relative tolerance of 1e-5, which the README never said. Neither number is in the
video, and I corrected the README for both.

My first script said the ring matched the formula "to the byte" at every worker count.
At three workers it does not: the formula gives 5,333,333.3 bytes and the ring sends
5,333,332, because a chunk holds whole numbers. The narration and the closing card now
say "to within two bytes" and "matched the formula". Exact at four workers is still exact.

My RingDance animation had a caption sitting on top of the "Ayo" label and another running
past the edge of the frame, plus an em dash. I moved the captions and wrote a portrait
version of the same scene for the 9:16 instead of cropping it.

**What Claude contributed, and what I did with it.**
- Mine: the project, the ring and its tests, the animation, and the choice of idea.
- Claude's: running the evidence script, drafting the script, the portrait layout and the render.
- Accepted: the measured numbers in `evidence.json`, reproducible with `evidence_run.py`.
- Rejected/changed: any number that did not come from running the code.
- Evidence: `FACTCHECK.md`, `evidence_run.py` and `evidence.json` in this folder.

**What I understand now, and what I still do not.**
- Understood: an exact count like 138,412 can depend on the build, so my README should say which.
- Not understood: why this BLAS build gives 140,635 equal values and the August one gave 138,412.
- Open: nothing.
