# Optimus Week 4: Part 3 — the verifier, and how much of the score it produces

- **Week:** 24–30 Nov 2026
- **Project:** Known Unknowns — Iacon Optimus Program
- **Project manager:** Shilpa V.
- **Code:** [Nenyax-AI/team-work → cognitive-architectures/known-unknowns](https://github.com/Nenyax-AI/team-work/blob/main/projects/cognitive-architectures/known-unknowns/README.md)
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)
- **Slides:** none presented to the PM this week

## Summary

Parts 1 and 2 refused to use the ground truth until its own error was known. The **grader** — the
thing that decides whether a model's wording names the right definition — had never been given the
same treatment. This week built the measuring apparatus and then measured the apparatus.

Two findings change what the rest of the project does.

**1. A task built the obvious way is solved outright by the dependency resolver that defines its
ground truth** — precision and recall **1.000**, and perfect stopping calibration. Not because the
resolver is clever, but because the call site that makes a gap findable is still sitting in the
context. So I built a stratum called `occluded` that withholds a definition **together with
everything that refers to it**. There, the resolver's recall on the withheld target drops to
**0.000 in all five repositories**. Either the call site is present and static resolution recovers
the gap outright, or it is absent and nothing lexical or syntactic recovers it. There is no setting
in between, and only `occluded` asks the question this project is actually about.

**2. No matching strictness both accepts how systems write and rejects wrong answers.** At the
strict tier the grader rejects every correct answer phrased in prose; at the loose tier it credits a
same-named definition the model was already handed, 100% of the time one exists — and one exists for
6.6% to 25.3% of items depending on the repository. **The same answers score F1 0.163 or 0.000 on
that unreported choice alone.**

## What I completed

- **`tools/task.py`** — turns a validated closure into a known-gap task by withholding `k`
  definitions, and reports what the construction leaks. Ships two non-reasoning baselines.
- **`tools/verify.py`** — the verifier: precision and recall of a stated gap against the withheld
  set, at four declared matching tiers, with each match's ambiguity carried alongside it.
- **`tools/matcher_eval.py`** — measures the verifier against statements of known correctness,
  generated mechanically from the repositories so no wording is hand-picked.
- Repositories pinned by commit this time; the census reproduces Part 2 exactly on the four
  unchanged ones.

## Two construction bugs, both handing the withheld evidence straight back

A class's source text contains its methods, so withholding a method and then rendering its class put
the method back — **13.3% of deep-stratum withholds leaked this way.** Fixed by eliding
separately-indexed nested definitions, marked and never named; the leak is now **0.000** in every
stratum and repository.

The second cannot be fixed. A class-level assignment and an instance attribute have no source of
their own, so they cannot be withheld at all, which costs **39% of each closure**. Part 1 added
those definitions because closures lost real edges without them; Part 2 found the bar keeps
attribute seeds at half the rate of methods; Part 3 finds attribute targets cannot become gaps. The
same narrowing, three times, in the same direction.

## What this changed

- Report the matching tier with every gap-fidelity number, or the number is not interpretable.
- **Constrain the response format** to dotted names instead of loosening the grader.
- `direct`, `deep` and `leaf` are not measurements of self-knowledge and must not be the headline.
- `occluded` is the real instrument — and it may be answerable by nothing, which is itself a result.

## Evidence

- [Part 3 results](https://github.com/Nenyax-AI/team-work/blob/main/projects/cognitive-architectures/known-unknowns/PART_3_RESULTS.md)
- [PR #35 — Part 3, the verifier, and how much of the score it produces](https://github.com/Nenyax-AI/team-work/pull/35) (merged 30 Nov)
- [Work log](https://github.com/Nenyax-AI/team-work/blob/main/projects/cognitive-architectures/known-unknowns/WORK_PROGRESS.md) — dated entry for 30 Nov

The `team-work` repository is private to the Nenyax organisation, so the figures above are repeated
here rather than left behind a link.
