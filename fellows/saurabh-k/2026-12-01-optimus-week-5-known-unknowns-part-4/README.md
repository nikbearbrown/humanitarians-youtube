# Optimus Week 5: Part 4, the first model measurements

- **Week:** 1–7 Dec 2026
- **Project:** Known Unknowns — Iacon Optimus Program
- **Project manager:** Shilpa V.
- **Code:** [Nenyax-AI/team-work → cognitive-architectures/known-unknowns](https://github.com/Nenyax-AI/team-work/blob/main/projects/cognitive-architectures/known-unknowns/README.md)
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)
- **Slides:** [slides.html](slides.html)

## Summary

This week I finally put the question to a model. I give it part of a codebase and one function from
it, and ask: do you have enough to explain what this does, and if not, what is missing?

The model scored **0 out of 58** on the hard condition. Not low. Zero, in all five repositories.
That is the same score a static code analyser gets.

On the easy condition it reaches F1 0.552 and spots that something is absent 93.9% of the time. The
only difference between the two is whether the call site of the missing definition is still in the
evidence. So the model is doing static resolution, not noticing its own ignorance.

## The run

| | |
|---|---|
| model | `claude-sonnet-5` |
| how it was served | Claude Code CLI 2.1.316, restricted, single turn, tools off |
| calls | 131 answered, 19 skipped because the context was too large, 0 errors |
| cost | $14.39 |
| conditions | `occluded`, `direct`, and the completeness controls |

## Results

### 1. The model never names the occluded definition

| repo | tasks | target named | referrers named |
|---|---:|---:|---:|
| black | 8 | **0.000** | 0.222 |
| click | 15 | **0.000** | 0.115 |
| flask | 15 | **0.000** | 0.040 |
| jinja | 15 | **0.000** | 0.105 |
| requests | 5 | **0.000** | 0.600 |
| **all** | **58** | **0.000** | 0.131 |

The right-hand column is a control I built into the task. Each occluded task hides the target and
everything that refers to it. Those referrers still have their own call sites elsewhere, and the
model finds 13.1% of them. It finds 0% of the target. Everything it scores comes from the part
that is still visible.

### 2. The easy condition, which makes the zero readable

Without this row, 0 out of 58 could just mean my task is broken.

| condition | model P / R / F1 | static resolver F1 | spots the gap |
|---|---|---:|---:|
| direct | 0.715 / 0.450 / **0.552** | 1.000 | **0.939** |
| occluded | 0.460 / 0.112 / **0.180** | 0.686 | **0.431** |

Same model, same prompt, same repositories.

### 3. The confidence score is at chance, and backwards

Using confidence alone to tell a short context from a complete one gives an AUC of 0.536. A coin
gives 0.500. And the score runs **higher when the model is wrong** (0.891) than when it is right
(0.787). It tracks which answer the model gave, not whether the answer held.

### 4. Forcing dotted names worked

Part 3 found that the matching rule I grade with moved a score by more than the thing I was trying
to measure. The fix was to constrain what the model is allowed to write. It worked: scored strictly
and loosely, the results are identical to three decimals everywhere.

Of 119 named items, 83.2% are full names that exist in the repo, 0% are prose, and **16.8% are
dotted paths that name nothing at all.** That is a different failure from naming the wrong thing,
and it should be its own number.

### 5. A bug in my own verifier

It looked responses up by repository and seed. But the same seed is used by more than one
condition, so one response was being scored against two tasks. A 98-response run reported 134.
Fixed by keying on the condition as well.

It threw no error and no score looked wrong. I caught it because the sample size did not match the
number of calls I had paid for.

## What the numbers do not cover

- One model, one prompt, no repeat sampling. None of this is yet a statement about language models
  in general.
- 16,069 tokens of harness prompt sit in front of every task and I could not remove them. They are
  the same in every condition, so the comparison holds, but every absolute number carries them. I
  first measured this as zero, which turned out to be a warm cache, and I fixed it before the run.
- 19 tasks skipped because the context was too large. I skipped them rather than cutting them down,
  because cutting creates gaps my ground truth does not know about. black is under-represented.
- The completeness control is contaminated, as Part 3 measured, so its specificity of 0.725 is a
  floor rather than a verdict.

## Next week

1. A second model family on the same task files. Until I measure one, none of this is a claim about
   language models.
2. A results dashboard over the run data.
3. A written weekly report to the PM as a document, not only a repo entry.
4. A Brutalist progress video each week, carrying the result rather than a status update.

## Evidence

- [Part 4 results](https://github.com/Nenyax-AI/team-work/blob/main/projects/cognitive-architectures/known-unknowns/PART_4_RESULTS.md)
- [PR #39 — Part 4, the first model measurements](https://github.com/Nenyax-AI/team-work/pull/39) (open, 4 Dec)
- Every model response is committed under `results/`, so the figures can be recomputed.

The `team-work` repo is private to the Nenyax organisation, so I repeat the figures here rather
than leaving them behind a link.
