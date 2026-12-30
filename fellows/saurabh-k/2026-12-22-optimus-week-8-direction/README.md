# Optimus Week 8: a pause, and a decision about direction

- **Week:** 22–28 Dec 2026
- **Project:** Known Unknowns — Iacon Optimus Program
- **Project manager:** Shilpa V.
- **Code:** [Nenyax-AI/team-work → cognitive-architectures/known-unknowns](https://github.com/Nenyax-AI/team-work/blob/main/projects/cognitive-architectures/known-unknowns/README.md)
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)

## Summary

A quiet week over the holiday, and I am recording it as one rather than padding it. No new
measurement, no new code. Two things happened that are worth writing down: the last of Part 5
landed on `main`, and I stopped to work out where this project should go next, because the honest
answer to "what is the next measurement" had stopped being obvious.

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

## Still outstanding

- **Two weeks of videos.** Part 5 has no reel and neither does the week 7 work. That is two
  progress reels and two explainers. This is the thing I am furthest behind on and it is next.
- **The unconstrained arm**, still 24 tasks of 46, still held at the second provider's usage
  limit. Retried on 20 and 21 December; one call through each time, then the same stop.
- **Supervisor verification** is not attached to any week of hours.

## Next week

1. The two backlogged video pairs.
2. The graded measurement, if the usage limit clears or a small budget is approved.
3. Start the write-up of Parts 1 to 5.

## Evidence

- [PR #57 — the finished control arm and two tool fixes](https://github.com/Nenyax-AI/team-work/pull/57) (merged into `main`, 24 Dec)
- A status document covering the whole Optimus period, sent to the PM separately.
