# Optimus Week 5: Part 4 — the first model measurements, and a null with a sharp edge

- **Week:** 1–7 Dec 2026
- **Project:** Known Unknowns — Iacon Optimus Program
- **Project manager:** Shilpa V.
- **Code:** [Nenyax-AI/team-work → cognitive-architectures/known-unknowns](https://github.com/Nenyax-AI/team-work/blob/main/projects/cognitive-architectures/known-unknowns/README.md)
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)
- **Slides:** [slides.html](slides.html)

## Summary

Three parts of instrument work finally paid out. This week put the question to a model: given part
of a codebase and one function from it, **do you have enough to explain what this does, and if not,
what is missing?**

**The headline is a null, and an unusually clean one. On the stratum where the missing definition's
call site is not visible, the model named the missing definition in 0 of 58 tasks — 0.000 in every
repository — which is exactly what a static resolver scores.**

On the stratum where the call site *is* visible, the same model reaches F1 0.552 and notices
something is absent 93.9% of the time. **The ability tracks the call site, not the gap.** On this
evidence the model is doing imperfect static resolution rather than holding a model of its own
ignorance.

## The run

| | |
|---|---|
| model | `claude-sonnet-5` |
| served through | Claude Code CLI 2.1.316, restricted, single turn, tools off |
| calls | 131 answered, 19 skipped for context size, 0 errors |
| cost | $14.39 |
| arms | `occluded`, `direct`, and the sufficiency controls |

## Results

**1. The occluded gap is never named.**

| repo | n | target named | referrers named |
|---|---:|---:|---:|
| black | 8 | **0.000** | 0.222 |
| click | 15 | **0.000** | 0.115 |
| flask | 15 | **0.000** | 0.040 |
| jinja | 15 | **0.000** | 0.105 |
| requests | 5 | **0.000** | 0.600 |
| **all** | **58** | **0.000** | 0.131 |

The second column is the control inside the result. Each occluded task also withholds the target's
referrers, which keep their own call sites. The model recovers 13.1% of those and 0% of the target.
Its entire score comes from the part that is still visible.

**2. The contrast that makes the zero interpretable.** Without it, 0/58 could mean the task is
unreadable rather than hard.

| stratum | model P / R / F1 | resolver baseline F1 | stopping sensitivity |
|---|---|---:|---:|
| direct | 0.715 / 0.450 / **0.552** | 1.000 | **0.939** |
| occluded | 0.460 / 0.112 / **0.180** | 0.686 | **0.431** |

**3. The confidence scalar is at chance and anti-calibrated.** Separating a deficient context from a
sufficient one by confidence alone gives **AUC 0.536** on `occluded`, against 0.500 for a coin. Mean
confidence is **0.891 when the model wrongly says it has enough** and 0.787 when it correctly says
it does not. Confidence tracks which answer was given, not whether it was right.

So on the stratum that matters, neither the named gap nor the scalar carries signal. That leaves the
project's premise intact — current systems do not already name their gaps — and makes the
architecture work, not the measurement, the next thing that has to produce a result.

**4. Part 3's protocol fix worked.** Constraining responses to dotted paths collapses the tier
sensitivity that dominated Part 3: scored at the strict and the loose tier, results are identical to
three decimals everywhere. Of 119 named items, 83.2% are qualnames that exist, 0% prose — and
**16.8% are dotted paths that name nothing in the repository.** That is a distinct failure from
naming the wrong definition and deserves its own metric.

**5. A keying bug in the verifier, fixed.** Responses were indexed by `(repo, seed)`, but 116 of the
147 occluded seeds also appear in the control set, so one response scored against two tasks and a
98-response run reported n = 134. Now keyed on `(repo, seed, stratum)`. It raised no error and no
score looked wrong — I caught it because the sample size did not match the number of calls I had
paid for.

## Limits I am stating rather than hiding

- **One model, one prompt, no repeat sampling.** Nothing here is a property of language models.
- **16,069 tokens of harness system prompt** precede every task and I could not remove them.
  Constant across conditions, so the contrast holds; absolute numbers carry it. I first measured
  this as zero — that reading was a warm prompt cache, and I corrected it before the run.
- 19 tasks skipped for context size; `black` is under-represented.
- The sufficiency control is contaminated, as Part 3 measured, so specificity 0.725 is a floor.

## Planned for next week

Agreed as the plan going into 8–14 Dec:

1. **A second model family** on the same task files. Everything else is secondary — until a second
   model is measured, nothing here is a claim about language models.
2. **A results dashboard** over the committed run data, so a week's numbers can be read without
   opening the research repository.
3. **A written weekly report to the PM**, as a document rather than only a repository entry, and
   filed here in the same week's folder.
4. **A Brutalist progress video each week**, resuming the production work from the trial month and
   carrying the research result rather than a status update.

## Evidence

- [Part 4 results](https://github.com/Nenyax-AI/team-work/blob/main/projects/cognitive-architectures/known-unknowns/PART_4_RESULTS.md)
- [PR #39 — Part 4, the first model measurements](https://github.com/Nenyax-AI/team-work/pull/39) (open, 4 Dec)
- Every model response is committed under `results/` in that PR, so the figures can be recomputed
  rather than taken on trust.

The `team-work` repository is private to the Nenyax organisation, so the figures above are repeated
here rather than left behind a link.
