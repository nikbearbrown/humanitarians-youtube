# Frictional log — The Straight Road

## 2026-12-14 — 5:24, 14 beats, Bella / Humanitarians AI

Evidence in this folder: `beat_sheet.json`, `PEDAGOGY.md`, `build_beat_sheet.py`, `KidFlow.tsx`. Master MP4 held outside Git per repository policy. (YouTube: TBD.)

> **Authorship.** This entry is a build record drafted by Claude Code from the session
> that produced the reel: what was attempted, where it resisted, and what was decided.
> It is not the fellow's own reflection. The *What I understand now* section is left
> open deliberately — that part is the fellow's to write, and it is the part the
> fellowship actually asks for.

**Subject.** A kid-friendly explainer of a from-scratch flow matching notebook — two
interlocking moons and a ring in 2D, a velocity network, Euler sampling, and a reflow
pass that straightens the generated paths.

**The plan going in.** Explain the method: straight lines are the whole idea, straight
lines are why it is simpler than diffusion, here is a straight line.

**Where it resisted, and what changed.**

* *The straight lines are not the finding.* The notebook measures the generated paths
  and gets a straightness of **0.682**, where a ruler would be 1.0. Every training line
  is dead straight and the actual road bends. That contradiction displaced the method as
  the spine, and the reel reorganised around it: the bend (B04), what the bend costs
  (B05), then wanting it gone (B06).
* *Explaining the bend needed its own beat.* It is not a training failure. Many straight
  lines cross any given point, each with a different velocity, so the network learns
  their average — and at the start of a journey that average points at the middle of
  every possible destination at once. Straight in, bent out. Trying to carry the
  averaging and the bend in one beat did not work; B03 was added ahead of B04 to hold the
  averaging on its own.
* *An assertion caught a false claim.* The first draft of B08 said one straight step was
  **better** than sixteen bent ones. The build died on `assert RF[1] < FM[16]` with
  `(0.0027, 0.0026)`. It is not better — it is a tie, and the notebook's own wording is
  "about as good as". The narration was corrected to "level with" and both numbers now
  appear on screen. This is the second time in three batches that an assertion has caught
  a *claim* rather than a value.
* *A regex collision, caught immediately.* The straightness pattern matched the loss line
  (`first flow 1.5061, reflow 0.0007`), which has the same shape. `assert FM_STR < 0.75`
  failed with `1.5061` on the first run. The pattern was anchored on `^path straightness`.
* *The losing row was promoted rather than cut.* At 100 Euler steps the straightened flow
  is **worse** than the one it copied — 0.0018 against 0.0015 — because it learned to
  imitate a flow rather than the data. It is one row at the bottom of a table that nobody
  would have missed. It is now the last row of the on-screen board, the footer under that
  board, a board beat of its own (B09), a statement card after it (B10), and the
  reel's closing ask.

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

* *One beat was simply too long to be one beat.* The board beat measured 54.3 seconds of
  narration — nine decimal figures read aloud, at 2.45 words per second against the reel's
  3.3 average, because Kokoro says "zero point zero zero two seven" a digit at a time. It
  was split: B08 now carries the three rows where straightening wins, and B09 is a second
  pass at the same board that adds the hundred-step row where it loses. The split also
  exposed a gap — the narration cited the first road's sixteen-step score (0.0026) as the
  bar that one straightened step matches, and the table had no sixteen-step row to point
  at. There is one now, and `assert 16 in TABLE` keeps it there.

**Division of work.** Claude Code: the five cartoon scenes, the output parsing, the ten
assertions, the beat sheet, and flagging that the "better than sixteen steps" claim was
not what the data said. Direction and scope: the fellow's. The decision to lead with the
bend rather than the method, and to promote the one losing row to a beat, were taken in
session and should be confirmed or overridden by the fellow before sign-off.

**Open questions for the fellow.**

* MMD on a 2D toy is a weak proxy for "does this look right". The reel puts "lower is
  better" on screen without ever saying what 0.0027 *looks* like, so a child takes the
  ordering on trust. Is that acceptable, or does the step-count beat need a visual?
* The noise floor is **negative** (−0.0004), because the estimator is unbiased. It is
  asserted in the build and recorded in `PEDAGOGY.md` but kept off screen, on the
  judgement that explaining a negative distance to a ten-year-old costs more than it
  buys. That call is worth a second opinion.

**What I understand now, and what I still do not.**

_(for the fellow to complete before sign-off)_
