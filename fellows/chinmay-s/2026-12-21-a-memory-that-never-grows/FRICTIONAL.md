# Frictional log — A Memory That Never Grows

## 2026-12-21 — 4:20, 11 beats, Bella / Humanitarians AI

Evidence in this folder: `beat_sheet.json`, `PEDAGOGY.md`, `build_beat_sheet.py`, `KidSSM.tsx`. Master MP4 held outside Git per repository policy. (YouTube: TBD.)

> **Authorship.** This entry is a build record drafted by Claude Code from the session
> that produced the reel: what was attempted, where it resisted, and what was decided.
> It is not the fellow's own reflection. The *What I understand now* section is left
> open deliberately — that part is the fellow's to write.

**Subject.** A kid-friendly explainer of a from-scratch state space model notebook — an
LTI (S4-style) SSM, a selective (Mamba-style) SSM and a one-layer single-head attention
baseline, raced on the selective-copying task.

**The plan going in.** Explain the efficiency argument: attention is quadratic,
recurrence is linear, here is the memory curve, done.

**Where it resisted, and what changed.**

* *The efficiency argument is the payoff, not the subject.* Both SSMs have the same
  fixed-size state and the same efficiency story, and one of them scores 58.4% while the
  other scores 98.7%. A fixed box is only worth having if the model may choose what goes
  into it, so selectivity became the spine and the memory curve moved to B06 as the
  payoff.
* *The gate is plottable, which is rare and worth building a beat around.* The notebook
  records the learned step size by token type: **0.503** on a token that matters,
  **0.056** on a blank. Nobody wrote that rule; it fell out of the loss because the box
  is too small to hold everything. B04 puts those bars directly under the notebook's own
  printed example strip, so the heights sit beneath the real tokens rather than a
  schematic.
* *The chart flatters the subject, and the reel had to say so.* The selective SSM beats
  the attention baseline here (98.7% against 87.0%) — but that baseline is deliberately
  one layer and one head, and the notebook says a real Transformer would do better on
  this task. Leaving that out would have let the chart imply something false. The caveat
  is now in the narration (B05), in a terracotta note under the on-screen table, and as
  the last line of the verdict card.
* *The compression cost needed its own beat.* A box that never grows is a box that throws
  things away, and the reel was in danger of selling a fixed state as strictly better.
  B07 states the failure mode — exact recall far back — and lands on hybrids rather than
  on a winner.
* *The memory figures are arithmetic, not measurement.* They are computed in the notebook
  from D = 4096, N = 16 and fp16, for one layer and one sequence. The scene footer says
  "one layer, one reader — a real model stacks dozens of these" so 15,625 MB is not
  mistaken for a whole-model number, and the narration says "costs about" throughout.

* *A scare about frozen cards that turned out to be a bad measurement — and one real bug
  underneath it.* The first beat rendered in this batch looked pixel-identical at 30s, 40s
  and 53s, and a sweep with ffmpeg's `freezedetect` said 23 of 27 animated beats sat
  motionless for 9 to 32 seconds. That reading was wrong. Beats render supersampled at
  3840x2160, and `freezedetect` averages over the whole frame, so a speck riding across an
  arrow field — the entire point of that scene — registers as a freeze. Measuring the thing
  a viewer actually notices instead, the share of pixels that change from frame to frame,
  put the batch at a worst dead stretch of 12.6s against 16.5s and 22.4s in two reels that
  have already shipped. There was no regression. The lesson is cheap to state and was not
  cheap to learn: a metric that has never been run against known-good work is not evidence.

  Underneath the false alarm there was a real bug. Each beat was rendering at its
  *registered* composition length rather than its measured narration length, after which
  ffmpeg either freeze-padded the tail or **cut it off**. On the 21.6s board beat the footer
  and the closing line were scheduled past the end and never appeared at all. Fixed by
  giving all 25 compositions a `beatSeconds` prop read in `calculateMetadata`, with
  `remotion_scenes.py` filling it from the measured audio. The stream audit now also checks
  that each rendered beat's length matches its narration, so a recurrence fails loudly.

* *The scenes were then rebuilt to animate across the whole beat.* This is an improvement,
  not a bug fix, and it is recorded as one. `useRise` is a spring that settles in well under
  a second, so on a 30s beat the card did its four reveals and then waited. Four helpers in
  `IndexedOrInvisible.tsx` now size motion against the beat itself: `useGlide` for travel
  that should last (the speck riding the field, the pole going over, the tangle pulling
  apart), `useCycle` for ambient life, `useStagger` for sequences, and `useSpreadDelay`,
  which maps each authored `delay` onto the real beat so a board that deliberately recaps
  four familiar rows fast and then adds a fifth keeps that shape. On the beat it was tested
  against, the share of frames with visible change went from 3% to 97%. No narration was
  rewritten to accommodate any of it.

**Division of work.** Claude Code: the five cartoon scenes, the output parsing, the nine
assertions, and the beat sheet. Direction and scope: the fellow's. The decision to make
selectivity the spine rather than efficiency, and to carry the baseline caveat on screen
rather than only in the paperwork, were taken in session and should be confirmed or
overridden by the fellow before sign-off.

**Open questions for the fellow.**

* The reel makes no speed claim at all, because the NumPy implementation loops over time
  steps and is very slow — the real speed story needs a parallel-scan kernel this
  notebook does not implement. Memory and "what fits" carry the argument instead. Is that
  enough, or does a child come away thinking this is about speed anyway?
* The selective model is ~10% larger than the LTI one. The narration says "near enough
  the same number of parts" and the parameter counts are on screen so a viewer can check.
  Is that honest enough, or should the beat state the gap out loud?

**What I understand now, and what I still do not.**

_(for the fellow to complete before sign-off)_
