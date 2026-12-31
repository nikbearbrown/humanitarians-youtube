# Frictional log — A Map With No Holes

## 2026-12-28 — 5:01, 11 beats, Bella / Humanitarians AI

Evidence in this folder: `beat_sheet.json`, `PEDAGOGY.md`, `build_beat_sheet.py`, `KidVAE.tsx`. Master MP4 held outside Git per repository policy. (YouTube: TBD.)

> **Authorship.** This entry is a build record drafted by Claude Code from the session
> that produced the reel: what was attempted, where it resisted, and what was decided.
> It is not the fellow's own reflection. The *What I understand now* section is left
> open deliberately — that part is the fellow's to write.

**Subject.** A kid-friendly explainer of a from-scratch variational autoencoder notebook
— soft blobs on a 16 × 16 grid with exactly three hidden factors, a plain autoencoder
and a VAE given the same 8-number bottleneck, a 2D latent, and a β sweep.

**The plan going in.** Explain the architecture, then the reparameterisation trick, then
show some samples.

**Where it resisted, and what changed.**

* *The inversion is the story.* The plain autoencoder copies about three times more
  accurately (pixel error 0.0026 against 0.0086) and cannot invent anything: random codes
  land 0.072 from the nearest real picture, against the VAE's 0.023. Those two facts have
  one cause. The reel leads with the inversion and never presents blurriness as an
  apology.
* *The comparison had to be made fair out loud.* The notebook does not sample the plain
  autoencoder from N(0, I); it fits a Gaussian to that model's own codes and samples
  that. Without saying so the 0.072 reads as a straw man, so B02 says "and that is after
  giving the first one every advantage we can".
* *A provenance call was made against the most charming result.* The notebook's best line
  is that at β = 1 the VAE switched on **exactly 3 of its 8 dimensions**, one per true
  factor, unprompted. That number is computed inside a chart legend and stated in prose —
  it is **not** in any recorded stream output, so it cannot be parsed the way every other
  figure in this batch is. It was kept off screen entirely. The build asserts the claim
  is still present in the notebook's markdown and cross-checks it against the parsed
  factor count and bottleneck size, and the on-screen disentanglement story is built from
  the recorded β table instead, which carries the same argument with full provenance.
  This is documented in `PEDAGOGY.md` §2 rather than buried.
* *The dropped factor is asserted, not assumed.* `DROPPED` is computed as the factor
  whose correlation falls furthest from β = 4 to β = 8, then asserted to be `"size"`. If
  a rerun dropped a different factor, the build fails rather than the narration quietly
  becoming wrong.
* *Two different pixel-error figures appear, and that is deliberate.* B04 uses the
  head-to-head test errors (0.0026 / 0.0086) and B05 uses the β-sweep's own β = 1 error
  (0.0089, a separate run with a different seed). Both are recorded outputs; the reel
  never subtracts one from the other or treats them as one measurement.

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

**Division of work.** Claude Code: the five cartoon scenes, the output parsing, the ten
assertions, and the beat sheet. Direction and scope: the fellow's. The decision to lead
with the inversion, and to drop the "exactly 3 of 8" figure rather than lower the
provenance standard for it, were taken in session and should be confirmed or overridden
by the fellow before sign-off.

**Open questions for the fellow.**

* With only three β values the reel can say there is a cliff between 4 and 8 but not
  where it is. The narration says "it has a cliff on it" and never "the cliff is at
  seven". Is that distinction going to survive contact with a ten-year-old?
* Disentanglement here is unusually easy — three clean, independent, continuous factors.
  Published work shows it is fragile and seed-dependent. The reel presents β = 4 as what
  happened here rather than what happens, but a viewer may still generalise.

**What I understand now, and what I still do not.**

_(for the fellow to complete before sign-off)_
