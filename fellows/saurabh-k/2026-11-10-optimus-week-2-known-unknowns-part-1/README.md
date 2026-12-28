# Optimus Week 2: Known Unknowns proposed and approved, and Part 1

- **Week:** 10–16 Nov 2026
- **Project:** Known Unknowns — Iacon Optimus Program
- **Project manager:** Shilpa V.
- **Approved by:** Dhruv (@dhruv0206), 13 Nov 2026
- **Vertical:** Cognitive Architectures, with overlap into Intelligence Measurement
- **Code:** [Nenyax-AI/team-work → cognitive-architectures/known-unknowns](https://github.com/Nenyax-AI/team-work/blob/main/projects/cognitive-architectures/known-unknowns/README.md)
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)
- **Slides:** none presented to the PM this week

## Summary

I proposed the project, got it approved on 13 Nov, and delivered Part 1 in the same week.

**The question.** When a system does not have enough to answer, can it say what it is missing by
name, instead of giving a confidence score? A score cannot tell you what is absent, you cannot
check it against the truth, and you cannot act on it. A named gap gives you all three.

**Why code repositories.** For a question anchored on a function, the evidence it actually needed
can be computed by dependency closure instead of being labelled by hand. That removes the
annotation bottleneck that keeps benchmarks like this small.

**Part 1 asked whether that is true.** It is, with a qualification: the ground truth can be
computed for about a third of cases, and only because the tool measures and reports its own
shortfall, so I can throw the bad closures away instead of letting them quietly spoil the
measurement.

## What I finished

1. **Read the prior work before building anything** (`RELATED_WORK.md`) to find out whether the
   direction was already taken. It is partly taken, and the survey says exactly where, including
   the strongest published evidence against my own hypothesis.
2. **Built the dependency-closure generator**, `tools/closure.py`: start at a definition and take
   the transitive closure of the in-repo definitions it references.
3. **Caught my own tool overstating itself.** The first version reported 0.91 coverage while hiding
   two-thirds of its misses, because it was throwing away every `self.x` reference. The honest
   number was **0.328**. A ground truth that flatters itself is worse than none, so reporting now
   comes before any new feature.
4. **Added type inference, and fixed two correctness bugs** that it exposed: a PEP 420
   namespace-package collision and an instance-attribute naming mismatch. Neither threw an error.
   Both cost real dependency edges.
5. **Measured coverage across five repositories**, taking in-repo reference coverage from **0.33 to
   0.79–0.92** over 4,815 definitions.
6. **Hand-checked one closure line by line** against the source: 47 definitions across 7 files at
   coverage 0.853.

| repo | definitions | syntactic | with inference |
|---|---:|---:|---:|
| flask | 627 | 0.469 | 0.790 |
| requests | 420 | 0.449 | 0.788 |
| click | 936 | 0.542 | **0.920** |
| jinja | 1,487 | 0.524 | 0.852 |
| black | 1,313 | 0.555 | 0.877 |

So I do not compute the ground truth. I compute it where I can verify I computed it, which is one
closure in three at the 0.85 bar. That is a low yield and still enough: closures cost milliseconds,
and five repositories give over a thousand gradeable cases, more than the comparable
expert-traced benchmark and without the labelling cost.

## Evidence

- [Part 1 results](https://github.com/Nenyax-AI/team-work/blob/main/projects/cognitive-architectures/known-unknowns/PART_1_RESULTS.md)
- [PR #21 — project folder and Part 1 results](https://github.com/Nenyax-AI/team-work/pull/21) (merged 15 Nov)
- [PR #20](https://github.com/Nenyax-AI/team-work/pull/20) (merged 14 Nov)

The `team-work` repo is private to the Nenyax organisation, so I repeat the figures here rather
than leaving them behind a link.
