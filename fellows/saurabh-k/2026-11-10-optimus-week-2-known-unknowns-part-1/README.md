# Optimus Week 2: known-unknowns proposed and approved, and Part 1 — can the ground truth be computed?

- **Week:** 10–16 Nov 2026
- **Project:** Known Unknowns — Iacon Optimus Program
- **Project manager:** Shilpa V.
- **Approved by:** Dhruv (@dhruv0206), 13 Nov 2026
- **Vertical:** Cognitive Architectures, with overlap into Intelligence Measurement
- **Code:** [Nenyax-AI/team-work → cognitive-architectures/known-unknowns](https://github.com/Nenyax-AI/team-work/blob/main/projects/cognitive-architectures/known-unknowns/README.md)
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)
- **Slides:** none presented to the PM this week

## Summary

Proposed the project, had it approved on 13 Nov, and delivered Part 1 in the same week.

**The question.** Can a reasoning system hold an explicit, inspectable model of its own ignorance —
a named account of *which* evidence it is missing — instead of a confidence number? A scalar cannot
say what is absent, cannot be checked against the truth, and cannot be acted on. A named gap can be
all three.

**Why it is testable in code repositories.** For a question anchored on a function, the set of
evidence it genuinely required can be **computed** by dependency closure rather than hand-annotated.
That removes the labelling bottleneck that keeps comparable benchmarks small.

**Part 1 asked whether that is actually true**, and the answer is a qualified yes: the ground truth
can be computed for about a third of cases, and only because the tool measures and reports its own
shortfall, so the unusable closures can be discarded rather than silently corrupting the
measurement.

## What I completed

1. **Surveyed the prior work before building anything** — [`RELATED_WORK.md`](https://github.com/Nenyax-AI/team-work/blob/main/projects/cognitive-architectures/known-unknowns/RELATED_WORK.md) —
   to establish whether the direction was already occupied. It is partly occupied, and the survey
   records exactly where, including the strongest published evidence *against* my own hypothesis.
2. **Built the dependency-closure generator**, [`tools/closure.py`](https://github.com/Nenyax-AI/team-work/blob/main/projects/cognitive-architectures/known-unknowns/tools/closure.py): seed on a
   definition, take the transitive closure of the in-repo definitions it references.
3. **Caught my own tool overstating itself.** The first version reported 0.91 coverage while hiding
   two-thirds of its misses — it was discarding every `self.x` reference. The honest figure was
   **0.328**. A ground truth that overstates itself is worse than none, so the reporting rule now
   precedes every feature.
4. **Added type inference and fixed two correctness bugs** found by cross-checking two independent
   resolvers — a PEP 420 namespace-package collision and an instance-attribute naming mismatch.
   Neither raised an error; both cost real dependency edges.
5. **Measured coverage across five repositories**, raising in-repo reference coverage from
   **0.33 to 0.79–0.92** over 4,815 definitions.
6. **Hand-validated one closure line by line** against source: 47 definitions across 7 files at
   coverage 0.853.

| repo | definitions | syntactic | with inference |
|---|---:|---:|---:|
| flask | 627 | 0.469 | 0.790 |
| requests | 420 | 0.449 | 0.788 |
| click | 936 | 0.542 | **0.920** |
| jinja | 1,487 | 0.524 | 0.852 |
| black | 1,313 | 0.555 | 0.877 |

**The verdict, stated honestly:** we do not compute the ground truth. We compute it *where we can
verify we computed it* — one closure in three at the 0.85 bar. That is a low yield and a sufficient
one, since closures cost milliseconds and five repositories hold over a thousand gradeable
instances, more than the comparable expert-traced benchmark and without the annotation cost.

## Evidence

- [Part 1 results](https://github.com/Nenyax-AI/team-work/blob/main/projects/cognitive-architectures/known-unknowns/PART_1_RESULTS.md) — the full write-up
- [`tools/closure.py`](https://github.com/Nenyax-AI/team-work/blob/main/projects/cognitive-architectures/known-unknowns/tools/closure.py) — the generator
- [PR #21 — project folder and Part 1 results](https://github.com/Nenyax-AI/team-work/pull/21) (merged 15 Nov)
- [PR #20](https://github.com/Nenyax-AI/team-work/pull/20) (merged 14 Nov)
- [Work log](https://github.com/Nenyax-AI/team-work/blob/main/projects/cognitive-architectures/known-unknowns/WORK_PROGRESS.md) — dated entries for 14 and 15 Nov

The `team-work` repository is private to the Nenyax organisation, so the figures above are repeated
here rather than left behind a link.
