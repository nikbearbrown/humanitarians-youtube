# Frictional log — Learning by Falling Over

## 2026-12-16 — 5:22, 13 beats, Bella / Humanitarians AI

Evidence in this folder: `beat_sheet.json`, `PEDAGOGY.md`, `build_beat_sheet.py`, `KidRL.tsx`. Master MP4 held outside Git per repository policy. (YouTube: TBD.)

> **Authorship.** This entry is a build record drafted by Claude Code from the session
> that produced the reel: what was attempted, where it resisted, and what was decided.
> It is not the fellow's own reflection. The *What I understand now* section is left
> open deliberately — that part is the fellow's to write.

**Subject.** A kid-friendly explainer of a from-scratch reinforcement learning notebook
— CartPole built from its physics equations, then REINFORCE, actor-critic with GAE, and
PPO, each trained on three random seeds.

**The plan going in.** The standard arc: here is the problem, here are three methods in
increasing order of sophistication, the most sophisticated one wins, here is why.

**Where it resisted, and what changed.**

* *The ranking is wrong.* PPO is perfect on all three seeds, but REINFORCE — the oldest
  and crudest idea in the notebook — **beats** the actor-critic that is meant to improve
  on it. 500/500/314 against 217/394/356. The intended arc does not survive contact with
  the data, and pretending otherwise would have meant not showing the per-seed scores.
* *The notebook answers its own upset, and that became the spine.* It names its setup as
  the cause: REINFORCE was handed a 3× larger learning rate, and the actor-critic got one
  update per batch against PPO's six. The thing that came last was given the smallest
  steps and the fewest goes. That is beat B07, and the reel's claim became "look what it
  took to find out whether that comparison meant anything" rather than "PPO wins".
* *New provenance move: parsing the notebook's source, not only its outputs.* The
  learning rates, the update count and the 20% clip are configuration, not measurement,
  so they are not in any printed output. The build reads them out of the notebook's own
  code cells and asserts on them —
  `assert float(LR_RE) > 2.5 * float(LR_OTHER)` encodes "the race was not fair" as a
  check rather than as a sentence anybody can quietly edit later.
* *The real lesson turned out to be the spread, not the ranking.* The same method, same
  game, same budget, three times: 500, 500, 314. A 186-point gap with nothing different
  but the starting point. B08 was rewritten to be about that rather than about PPO, with
  `assert max(...) - min(...) > 150` pinning it.
* *The RLHF connection was kept deliberately thin.* This notebook measured nothing about
  language models, so B09 is a statement card with no figures on it, mapping the
  machinery across and stopping there.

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

**Division of work.** Claude Code: the five cartoon scenes, the output and source
parsing, the nine assertions, and the beat sheet. Direction and scope: the fellow's. The
decision to make the self-audit the spine rather than the result, and to close on seed
variance rather than on the winner, were taken in session and should be confirmed or
overridden by the fellow before sign-off.

**Open questions for the fellow.**

* Three seeds is the smallest honest number, not a sufficient one — it is what a CPU
  notebook can afford. The reel asks viewers to "run it more than once" while itself
  running it three times. Is that tension worth naming on screen, or does saying it in
  `PEDAGOGY.md` cover it?
* The reel never compares wall-clock or sample efficiency, only final score at equal
  experience. That is defensible but it leaves out the main practical reason people reach
  for PPO. Worth a beat, or correctly out of scope for a children's cut?

**What I understand now, and what I still do not.**

_(for the fellow to complete before sign-off)_
