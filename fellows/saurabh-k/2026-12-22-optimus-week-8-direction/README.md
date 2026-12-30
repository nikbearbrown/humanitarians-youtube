# Optimus Week 8: the graded stratum, and two more order dependencies

- **Week:** 22–28 Dec 2026
- **Project:** Known Unknowns — Iacon Optimus Program
- **Project manager:** Shilpa V.
- **Code:** [Nenyax-AI/team-work → cognitive-architectures/known-unknowns](https://github.com/Nenyax-AI/team-work/blob/main/projects/cognitive-architectures/known-unknowns/README.md)
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)

## Summary

A slow start over the holiday and then one solid piece of work, reported late. Three things: the
last of Part 5 landed on `main`, I worked out where this project should go next because the honest
answer to "what is the next measurement" had stopped being obvious, and I built the one cheap
measurement that answer pointed at.

Building it is where the week turned. I set out to add a graded stratum and spent most of the work
on reproducibility instead, because checking that the new task sets lined up turned up two more
order dependencies on top of the one Part 5 fixed. The second of them is not fixed, and it means
the task builder does not produce the same benchmark twice on a large repository.

## What happened

[PR #57](https://github.com/Nenyax-AI/team-work/pull/57) was reviewed and merged on 24 December.
That puts the finished `k = 0` control arm and both tool fixes into the project folder on `main`.
With it, everything from Parts 1 to 5 is merged and nothing of mine is left outstanding in that
repository.

## The decision I had to make

Part 5's Next list has five items on it. Four of them are more of the same measurement: a third
model family, a weaker model, more repositories, a statically typed language. Each would take
days and each would harden a result I already have. None would tell me something I do not know.
Working through that list would look like progress and would not be any.

The fifth item is the real blocker. Step 3 of the plan is to act on the gap a system names —
fetch what is missing, verify what depends on it. On two model families the gap is named 0% of the
time, so there is nothing to act on. That step cannot be built as written, and no amount of extra
models changes it.

So the question for this week was not what to measure next. It was whether the project has a next
step at all.

## Where I landed

Three things are worth doing, in this order.

1. **One more measurement, and it is cheap.** My two conditions are the two ends of a dial I never
   turned. In the hard condition the missing definition and everything referring to it are
   removed; in the easy one a reference is sitting in plain sight. Nothing in between has been
   tested. Leaving one reference in, then two, then three, finds where the ability actually
   breaks. A cliff is a sharper result than the zero. A gradient means there is a middle ground
   with signal, and step 3 becomes buildable there. The task code already computes what this
   needs, so it is about a week plus the model calls.

2. **Write Parts 1 to 5 up properly.** As it stands this is a complete piece of work and it exists
   only as repository entries and four videos. A way to score what a system says it is missing
   against a known answer, measuring tools checked for their own error before being trusted, and a
   negative result with the controls that make it readable.

3. **Treat the tooling as a deliverable in its own right.** The part of this project most likely
   to be useful to anyone else is not the finding. It is the generator that computes what a
   question depends on and the scoring method that measures its own error. The project README said
   so before any of the measurements existed.

What I would drop: a third family, more repositories, and the second domain, until the graded
measurement says something.

## The graded stratum, and what building it found

`occluded` and `direct` are the two ends of a dial nobody has turned. `--keep-referrers N` now
leaves N of the hidden definition's call sites standing and withholds the rest with it, so the
series walks from one end to the other. Three levels built and lined up seed for seed.

One number worth having before anyone spends on model calls: the dial saturates fast. The hidden
target's name appears somewhere in the context for 27% of tasks at N=0, 64% at N=1 and effectively
all of them at N=2. The interesting region is between 0 and 1, not spread across 0 to 3.

Checking the alignment is what found the rest.

**The target was drawn from the shared rng.** A draw consumes it, so the number of candidate groups
an earlier seed produced moved every later seed's target. Rebuilding Part 5's occluded set from the
same commits returns 142 of 144 seeds and **91 of 144 targets**. It is the same fault Part 5 fixed,
one level down: Part 5's rng was threaded across repositories, this one across seeds inside a
repository. Fixed by choosing the target from a hash of the repository and seed, so nothing another
seed does can move it.

**Inference state carries between closures, and this one is open.** The same seed's closure is not
the same closure depending on what was resolved before it: `black.patched_main` reports 979
required definitions from a fresh analyser and 980 once another has been built in the same process.
Repeated calls inside one process agree; across processes they do not. A warm-up pass over every
definition did not fix it. **Two identical runs of the builder on black, in two fresh processes,
share 16 of 37 tasks.**

I ruled things out by measuring rather than reasoning: not the rng, which that path no longer
touches; not Python's hash randomisation, since three processes return a flask seed's candidate
list in identical order; not jedi's disk cache, since isolating it per run changes nothing; not the
census, which was held fixed. flask at 482 closures is stable across processes and black at 805 is
not, which points at something bounded inside the inference rather than at the inputs.

**I did not score the dial.** A measurement whose task set I cannot rebuild is the thing this
project exists to avoid, and publishing a curve built on a set that moves between runs would be the
exact error Parts 3 and 5 were written about. The dial ships with the finding beside it instead.

Nothing published moves. Every figure in Parts 1 to 5 came from committed task and response files
and re-scores exactly. What changes is the standing of the generator: a task set is evidence only
if it is committed, a graded series has to be built in one run, and Part 1's coverage figures carry
a run-to-run tolerance nobody has measured.

## Still outstanding

- **Two weeks of videos.** Part 5 has no reel and neither does the week 7 work. That is two
  progress reels and two explainers. This is the thing I am furthest behind on and it is next.
- **The unconstrained arm**, still 24 tasks of 46, still held at the second provider's usage
  limit. Retried on 20 and 21 December; one call through each time, then the same stop.
- **Supervisor verification** is not attached to any week of hours.

## Next week

1. Test what bounds the inference, directly, on one seed. If that is the cause, pin it and record
   it in every run's metadata beside the model and CLI versions.
2. Then build the graded series in one run, commit it, and score it.
3. The two backlogged video pairs.
4. Start the write-up of Parts 1 to 5.

## Evidence

- [PR #65 — the graded stratum, and two more order dependencies](https://github.com/Nenyax-AI/team-work/pull/65) (open). Filed late, after the reporting week closed.
- [PR #57 — the finished control arm and two tool fixes](https://github.com/Nenyax-AI/team-work/pull/57) (merged into `main`, 24 Dec)
- `REPRODUCIBILITY.md` in the project folder carries the measurements behind the second finding.
- A status document covering the whole Optimus period, sent to the PM separately.
