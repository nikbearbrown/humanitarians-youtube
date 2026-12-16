# Optimus Week 4: Part 3, measuring the grader

- **Week:** 24–30 Nov 2026
- **Project:** Known Unknowns — Iacon Optimus Program
- **Project manager:** Shilpa V.
- **Code:** [Nenyax-AI/team-work → cognitive-architectures/known-unknowns](https://github.com/Nenyax-AI/team-work/blob/main/projects/cognitive-architectures/known-unknowns/README.md)
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)
- **Slides:** none presented to the PM this week

## Summary

In Parts 1 and 2 I refused to use the ground truth until I knew its own error. The grader, which
decides whether a model's wording names the right definition, had never had the same treatment.
This week I built the measuring setup and then measured the setup.

Two things came out of it that change what the rest of the project does.

### 1. A task built the obvious way is solved by the analyser that defines its own ground truth

Precision and recall 1.000, and it gets the stopping decision right every time. Not because the
analyser is clever. The call site that makes a gap findable is still sitting in the evidence. So I
built a condition called `occluded` that hides a definition **and everything that refers to it**.
There the analyser's recall on the hidden target drops to **0.000 in all five repositories**.

Either the call site is there and static analysis recovers the gap outright, or it is not there and
nothing lexical or syntactic recovers it. There is nothing in between, and only `occluded` asks the
question this project is about.

### 2. No matching strictness both accepts how systems write and rejects wrong answers

Strict, the grader rejects every correct answer written in prose. Loose, it credits a same-named
definition the model was already handed, every time one exists, and one exists for 6.6% to 25.3% of
items depending on the repository. **The same answers score F1 0.163 or 0.000 on that choice
alone**, and nobody reports which they used.

## Two construction bugs that handed the hidden evidence straight back

A class's source text contains its methods. So hiding a method and then printing its class put the
method back. That leaked **13.3% of deep-condition tasks** before I fixed it. The fix is to cut out
nested definitions that are indexed separately, marked and never named. The leak is now **0.000**
everywhere.

The second one cannot be fixed. A class-level assignment and an instance attribute have no source
of their own, so they cannot be hidden at all. That costs **39% of each closure**. Part 1 added
those definitions because closures lost real edges without them, Part 2 found the bar keeps them at
half the rate of methods, and now Part 3 finds they cannot be turned into gaps. Same narrowing,
three times, in the same direction.

## What this changed

- Report the matching strictness with every score, or the score cannot be read.
- Constrain the response format to dotted names instead of loosening the grader.
- `direct`, `deep` and `leaf` are not measurements of self-knowledge and must not be the headline.
- `occluded` is the real instrument, and it may turn out that nothing can answer it.

## Evidence

- [Part 3 results](https://github.com/Nenyax-AI/team-work/blob/main/projects/cognitive-architectures/known-unknowns/PART_3_RESULTS.md)
- [PR #35 — Part 3, the verifier, and how much of the score it produces](https://github.com/Nenyax-AI/team-work/pull/35) (merged 30 Nov)

The `team-work` repo is private to the Nenyax organisation, so I repeat the figures here rather
than leaving them behind a link.
