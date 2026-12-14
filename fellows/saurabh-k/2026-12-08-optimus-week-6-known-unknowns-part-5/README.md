# Optimus Week 6: Part 5, a second model family

- **Week:** 8–14 Dec 2026
- **Project:** Known Unknowns — Iacon Optimus Program
- **Project manager:** Shilpa V.
- **Code:** [Nenyax-AI/team-work → cognitive-architectures/known-unknowns](https://github.com/Nenyax-AI/team-work/blob/main/projects/cognitive-architectures/known-unknowns/README.md)
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)

## Summary

Last week's result was zero out of 58 on the hard condition, from one model. The obvious objection
is that it says something about that model and nothing about anything else. So this week I put a
second model from a different vendor on the same question.

It also scored zero. **`claude-sonnet-5` named the hidden definition in 0 of 55 tasks and
`gpt-6-luna` in 0 of 56**, on identical task files, graded the same way.

The part I did not expect: on the *easy* condition the two models are clearly different — F1 0.563
against 0.449 — and on the hard condition they are indistinguishable. They separate where ordinary
code resolution does the work, and sit together on the floor where it does not. So this is not a
case of one model being weaker. It is an ability that neither has.

The other piece of this week: the eight reels covering Parts 1 to 4 — four STEM AI explainers and
four weekly progress reels — are finished and on the shared Drive.

## What went wrong before any of that

I could not rebuild last week's tasks. I had published every model response but not the task files
themselves, and when I tried to regenerate them from the pinned repository commits, only **3 of 65**
of the hard-condition tasks came back identical.

The cause was in my own task builder. It takes a random seed, which makes it look like the task set
is pinned. But I created one random generator and passed it through the repositories in the order
they were given on the command line, so each repository's sample depended on what came before it.
I had not recorded that order, and it cannot be recovered from anything I published.

Fixed by seeding each repository separately from its own name, so adding or reordering repositories
cannot move anybody else's sample. I checked it: flask's tasks are now byte-identical whether flask
is built alone, first of three, or last of three. Every task file this week is committed. Gzipped
they are 580 KB, which is nothing, and the tools read them compressed.

That is the most useful thing I learned this week, and it is not about models.

## Results

### 1. The zero holds across two vendors

| model | tasks | hidden definition named | precision | recall |
|---|---:|---:|---:|---:|
| `claude-sonnet-5` | 55 | **0 (0.000)** | 0.408 | 0.109 |
| `gpt-6-luna` | 56 | **0 (0.000)** | 0.244 | 0.123 |

`gpt-6-luna` did name the target once. I pulled that task apart. The function I asked about was
`jinja2.nodes.Node.find` and the thing I had hidden was `jinja2.nodes.Node` — the class that owns
it. So the hidden name was sitting inside the question I handed the model. Nothing was worked out.

That shape occurs in 1 of 144 tasks and it produced **every** apparent hit across both models. The
task builder now refuses to construct it. I left the measured set alone rather than rebuilding the
benchmark after seeing the result.

### 2. Not a weaker model — a missing ability

| model | hard condition F1 | easy condition F1 | hard recall | easy recall |
|---|---:|---:|---:|---:|
| `claude-sonnet-5` | 0.172 | **0.563** | 0.109 | 0.472 |
| `gpt-6-luna` | 0.163 | **0.449** | 0.123 | 0.411 |

If I only reported the easy column, I would be showing a clean ranking of two models and measuring
the wrong thing entirely.

### 3. The control arm caught me out again

Read on its own, `gpt-6-luna` looks much better at noticing a context is incomplete: it says so
91.1% of the time against 47.3%. Then the control arm — tasks where nothing is missing — shows it
also flagged 49 of 56 complete contexts. It says "not enough" on 89.3% of everything put in front
of it.

Scored properly that is 0.518, where a coin is 0.500. The model that looked better is the worse of
the two. This is the third time the control arm has reversed a reading, and it is the reason I keep
building one.

### 4. Making the model answer in prose scores zero

I had been requiring answers as dotted names like `flask.sessions.SessionInterface.get_cookie_name`,
and assuming the constraint helped. This week I measured it by also asking in plain English.

Scored at the only strictness I trust, prose scores **0.000**. Not low — zero. And the answers are
good. One of them says "it does not include the definition of `STANDALONE_COMMENT`, which
`list_comments` uses to classify comments". That is correct, and it scores nothing, because it is a
sentence and my grader wants a path.

So the constraint is not a detail of the prompt. It is the thing that makes the grading work at
all, and any comparison between a system that answers in paths and one that answers in prose is
measuring formatting.

### 5. An error bar

Five separate runs of the same model on the same tasks: F1 0.435, give or take 0.014. The gap I am
trying to explain is about 0.29. So the difference between conditions is real and not run-to-run
noise.

### 6. Two more bugs, both found by counting

My scorer was treating a failed API call as an answer that named nothing. When a provider cut me
off mid-run, 31 calls failed and the score dropped without a single answer changing. And my runner
counted a failed call as work done, so resuming would have skipped every failure and quietly
produced a short run. Both fixed.

Neither threw an error. Neither made a score look wrong. Both showed up as a count that did not
match the number of calls I had made. That is now four bugs in this project found the same way.

## What the numbers do not cover

- Two models is enough to say the result is not one model's quirk. It is not enough to call it a
  property of language models generally.
- Two of my arms are short. The `claude` control arm is 14 tasks because I stopped that run early
  on cost, and the prose arm on the easy condition is 24 because the other provider hit its usage
  limit. Both are marked as indicative wherever they appear, and finishing them is first on next
  week's list.
- Harness prompt sits in front of every task in both arms and I cannot remove it — 16,069 tokens on
  one side, 13,101 on the other. I measured the second one by sending probes with increasing
  amounts of filler and reading off what was left at zero. It is constant within each arm, so the
  comparisons hold; the absolute figures carry it.
- One prompt wording. Repeat runs vary the sampling, not the question.

## The video series is on the Drive

The reels were built and mastered at the end of last week. This week they went up on the shared
Drive, so the research now has a watchable version alongside the repo entry. Eight reels, one pair
per research part: a STEM AI explainer teaching the idea that part turns on, and a weekly progress
reel reporting what that part found.

| Research part | STEM AI explainer | Weekly progress reel |
|---|---|---|
| Part 1 · the ground truth | Confidently Wrong — 2:50 | Known Unknowns, Week One — 2:04 |
| Part 2 · the selection bias | The Average That Lies — 2:46 | Known Unknowns, Week Two — 1:49 |
| Part 3 · the grader | Who Grades the Grader? — 2:44 | Known Unknowns, Week Three — 1:47 |
| Part 4 · the model measurements | What a Zero Means — 2:49 | Known Unknowns, Week Four — 1:50 |

Sixteen masters in all — a 4K landscape (3840×2160) and a 4K vertical (2160×3840) of each reel. The
vertical is a portrait build and not a crop: its cards are laid out again for a tall frame. All
sixteen are on the shared Drive:
<https://drive.google.com/drive/folders/1LEVPhkELBUQBtHTcdykCaaczGpYg38-q>

Every reel passed GATE V with no blockers and no majors, passed GATE T, and carries its export
receipt. Every figure on screen is my own measurement from this project, with the model responses
committed so any number in the videos can be recomputed rather than taken on trust. Narration is
Kokoro `am_onyx`, the series voice, disclosed in the metadata and said out loud in the first beat.

One thing is open before any of these go out publicly. Each explainer's FACTCHECK carries two or
three rows marked TEXTBOOK — standard definitions of calibration, AUC, Simpson's paradox and
experimental controls that I did not quote from a named reference. Those need a citation or a
softer phrasing first. Everything else in those files is VERIFIED-LOCAL.

## Next week

1. Finish the two short arms so every figure rests on the same number of tasks.
2. A third model family, and deliberately a weaker one — if a smaller model scores above zero on
   the hard condition, that tells me something about what the task is actually measuring.
3. Vary the prompt wording, which is the largest thing I have not tested.
4. Write the result up for the PM as a document rather than only a repo entry.
5. Clear the TEXTBOOK rows in the four explainer FACTCHECKs, so the reels can go out.

## Evidence

- [PR #52 — Part 5, a second model family, and the explainer videos](https://github.com/Nenyax-AI/team-work/pull/52) (open, 14 Dec). PR #46 carried the same work but was opened against the Part 4 branch rather than `main`, so it was merged there on 13 Dec and never reached the project folder on `main`. #52 targets `main` and adds the work-progress entry and the videos.
- [PR #39 — Part 4, the first model measurements](https://github.com/Nenyax-AI/team-work/pull/39) (merged into `main`, 13 Dec)
- Task files, every model response, and the reproduction commands are committed under
  `results/part5/`, so the figures can be recomputed rather than taken on trust.

The `team-work` repo is private to the Nenyax organisation, so I repeat the figures here rather
than leaving them behind a link.
