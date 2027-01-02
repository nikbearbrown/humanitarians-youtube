# Frictional log — More Ideas Than Room

## 2026-12-23 — 4:49, 11 beats, Bella / Humanitarians AI

Evidence in this folder: `beat_sheet.json`, `PEDAGOGY.md`, `build_beat_sheet.py`, `KidSuper.tsx`. Master MP4 held outside Git per repository policy. (YouTube: TBD.)

> **Authorship.** This entry is a build record drafted by Claude Code from the session
> that produced the reel: what was attempted, where it resisted, and what was decided.
> It is not the fellow's own reflection. The *What I understand now* section is left
> open deliberately — that part is the fellow's to write.

**Subject.** A kid-friendly explainer of a from-scratch reproduction of *Toy Models of
Superposition*, plus a sparse autoencoder trained on that toy model's own activations —
20 features squeezed into 5 hidden dimensions, a sparsity dial, a 40-entry dictionary
and an L1 sweep, NumPy only.

**The plan going in.** Explain that neurons are messy, show a sparse autoencoder tidying
them up, end on "it found all twenty".

**Where it resisted, and what changed.**

* *The planned ending was the part that had to go.* The SAE does recover 20 of 20 true
  features at cosine > 0.9, and that is a genuinely good result to end a children's video
  on. The λ sweep in the same notebook says what it cost: the setting that recovers 100%
  leaves **14.5%** of the variance unexplained, while the setting that leaves only
  **0.1%** unexplained recovers **30%**. The tidiest rebuild and the truest answer are
  different rows of the same table. B06 — the longest animated beat in the reel — exists
  only to put that table on screen, and the verdict card's last two lines are the trade
  rather than the win.
* *Which rows those are is derived, not typed.* `TIDIEST` is picked as the sweep row with
  the least unexplained variance and `TRUEST` as the row with the most features recovered,
  and the build then asserts they are **different rows** (`TIDIEST["found"] <
  TRUEST["found"] / 2`). Hard-coding λ = 0.003 and λ = 0.3 would have been easier and
  would have quietly survived a rerun that destroyed the reel's whole point. This way the
  build fails instead.
* *A claim about the top of the sweep was wrong on the first pass.* An early draft said
  the heaviest penalty "stops finding things at all". The recorded row says λ = 1.0
  recovers **95%**, not 0% — what collapses is the reconstruction, with 47.7% of the
  variance unexplained. The narration now says it "starts switching off things it needed"
  and reports the unexplained figure, which is what the data supports.
* *The messy-neuron grid is the notebook's own output, not a drawing.* Each terracotta
  square in B04 is a feature index the notebook printed as strongly driving that slot —
  12, 13, 10, 10 and 14 features across the five slots. The temptation was to draw a
  tidy schematic of "a neuron responding to several things"; a schematic would have been
  clearer and would have been the one scene in the reel carrying a figure nobody could
  check.
* *"All 20 recovered" needed a fence around it.* It is 20 of the 20 the toy model
  actually represents, which at 1% activity happens to be all of them. The build asserts
  `RECOVERED == REPRESENTED == N_FEAT` so those three numbers can never silently drift
  apart, because the sentence stops being true the moment they do.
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

**Division of work.** Claude Code: the five cartoon scenes, the output parsing, the twelve
assertions, and the beat sheet. Direction and scope: the fellow's. The decision to spend
the reel's longest beat undoing its own happy ending, and to derive the sweep's two
landmark rows rather than name them, were taken in session and should be confirmed or
overridden by the fellow before sign-off.

**Open questions for the fellow.**

* The reel asks a child to hold "the tidiest answer and the truest answer are not the
  same answer" — an idea most adults meet for the first time in a statistics course. The
  drawer metaphor carries it, but it is the one beat where a viewer could nod along
  without the idea landing.
* Recovery can be scored here only because the features were built on purpose. B07 says
  so, and says what researchers do instead. It is still the kind of caveat that a viewer
  remembers as "they can measure this" rather than "they cannot".
* Feature steering is described at the end as the test that replaces scoring. The
  notebook does not do it, so the reel asserts nothing about it — worth deciding whether
  naming an unmeasured technique belongs in a reel this strict about provenance.

**What I understand now, and what I still do not.**

_(for the fellow to complete before sign-off)_
