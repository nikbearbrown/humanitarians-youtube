# Frictional log — Optimus week 8

## 2026-12-28

**What I tried and expected.** To pick the next item off Part 5's Next list and start it, the way
I have started every other week since November.

**Where it resisted.** I read the list and could not justify any of the first four items. A third
model family, a weaker model, more repositories, a typed language — each one is a few days of work
that makes a result I already have slightly harder to argue with. None of them answers a question
I actually have. That is not a blocked week, it is a list that has run out, and it took me a few
days to say so rather than pick one and look busy.

**What I did next.** Went back to the plan the project was written around and asked which step is
genuinely open. Step 2 is done and the premise survived: systems do not already name their gaps.
Step 3 cannot be built on the stratum where the answer matters, because a gap named zero percent
of the time gives nothing to act on. That is a real finding and it is also a dead end for the step
as written.

**What I got wrong.** Treating the Next list as the plan. It was a list of things that would make
the last result sturdier, written at the end of a week when I was close to the work. Sturdier was
not what the project needed.

**The thing I nearly did.** Started the third model family, because it was on the list, the harness
already supports it, and it would have produced a clean-looking week. It would also have cost a
budget request and produced a third zero.

**What is now understood, and what is open.** Understood: the two conditions I have been comparing
are the ends of a dial, and everything interesting is likely in between — that is the measurement
worth running, and I had not seen it for five parts because the two ends were there from the
start and I never questioned the gap between them. Open: whether the second provider's usage limit
clears, and whether the write-up or the videos should come first. The videos are further behind,
so they go first.

## 2026-12-30

Filed under the week of 22 December, written on the 30th. The work belongs to that week's plan;
the date it was done is the date on this entry.

**What I tried and expected.** To add the graded stratum, build three levels, score them with the
static resolver, and have a curve by the end of the day. The task code already computes the
referrers it throws away, so leaving some of them in looked like a flag rather than a change.

**Where it resisted.** The flag was easy. Checking it was not. For the series to mean anything the
same seed has to withhold the same target at every level, and it did not: one of 145 at first, then
28, then 12, depending on what I changed. Each time I fixed a cause I found another underneath it.

**What I did next.** Three rounds. The target was being drawn from the shared rng, so the number of
candidate groups an earlier seed happened to produce moved every later seed's pick — the same fault
Part 5 fixed across repositories, one level down inside one. Chose the target by hashing the
repository and seed instead. Then candidacy was being judged on the kept-back group, so the
candidate list itself changed with the level; judged it at zero instead and applied the dial after
choosing. Then the levels still disagreed, and that one is not an rng.

**What I got wrong, and it is the same shape as last time.** I assumed that after Part 5 the
builder was reproducible. Part 5 fixed what Part 5 found. I had never tested the thing underneath
it: that the same seed's closure is the same closure. It is not. 979 required definitions from a
fresh analyser, 980 once another has been built in the same process, and two identical runs on
black share 16 of 37 tasks. A warm-up pass over every definition, which I was confident would fix
it, did not.

**Where I nearly went wrong.** I had three graded levels built and could have scored them. The
numbers would have looked like a curve. They would have been measuring the builder moving under
me, and I would not have known, because the only reason I know now is that I checked alignment
first for an unrelated reason.

**What I stopped myself doing.** Guessing. After the disk cache and hash randomisation were both
ruled out I wanted to start changing jedi settings until something stuck. flask is stable and
black is not, which points at something bounded inside the inference, and that is a measurement to
run on one seed rather than a theory to act on.

**What is now understood, and what is open.** Understood: committing the task files is not good
practice, it is the only thing making Parts 4 and 5 repeatable, and Part 1's coverage figures carry
a run-to-run tolerance nobody has measured. Open: what actually bounds the inference, and the
graded scores, which wait on it.
