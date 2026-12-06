# FRICTIONAL — How QR Codes Work

The frictional log for this piece of work: short, dated, honest entries about what was tried, where it
resisted, what was done about it and what was learned, appended as the work goes and never rewritten. What an
entry contains, and why: <https://www.humanitarians.ai/fellows#frictional-logs>.

## 2026-12-03 — A QR encoder from scratch, damaged on purpose, and a phone column that would not fit

> Written during the build (2026-12-03), for the earlier week of 2026-11-23 to 2026-11-27: this is that week's
> late submission.

**Working on.** The tech explainer for the week of 2026-11-23 to 2026-11-27, made late: how QR codes work. I asked
for more variety in the topics offered and picked this one from the list, asked for HyperFrames again, as in weeks
12 and 13, asked to skip the weekly slides for now, and asked that the late week be made too. Hours: 20 for the week (Rohan's own figure, given 2026-12-03). The evidence is a QR encoder built from the standard's parts: it encodes the channel URL at all four
error-correction levels, scores all eight masks, has its codes read by an independent decoder (OpenCV), and then
destroys codewords at random and blanks the centre to see how much damage each level survives.

**Tried, and expected.**
- No prediction was written down before the build. What the fact sheet led us to expect: that level H can restore
  about 30% of codewords, and that the encoder keeps the mask with the lowest penalty. The second held (mask 0, 509).
  The first held only as a best case: my level-H code's Reed-Solomon limit is 32 of 100 codewords if the damage is
  spread evenly over its four blocks, but with random damage it always decoded only up to 13 destroyed, and half the
  time up to 26, because each block of 25 fixes only 8.
- Expected: that the decoder would fail where the per-block maths said it would. It did, in 99.7% to 100% of trials
  at each level; the 8 disagreements in 4,980 trials were all the decoder failing where the maths said it could
  repair.

**Where it resisted, and what I did next.**
- The fact check held four lines: "Everything else is data" (127 other modules are not data), "fix about a third of
  the code" (codewords, not area; the standard says 30%), "holds the patent" (the US counterpart is listed as
  expired) and the apply card's "Spare bytes turn damage into nothing" (damage beyond the limit always failed). All
  four were re-worded as proposed and re-voiced (BUILD-LOG §2).
- The phone HUD ran past the 0.86 H safe band. B01 phone dropped the 29 × 29 stat and put the size into the panel
  heading ("29 × 29 = 841 MODULES"); B02 phone uses the short "+ A SHORT HEADER"; B03 phone shows the mask scores as a
  3×3 chip grid and drops the winner stat. In landscape, B03's bars were made compact and B04's error-correction
  levels panel was removed (it ran past the spark line), keeping the share bar, 32% and the 99.7% agreement. Each was
  checked with `_kit/inkfloor.py` until it reported OVER 0 (BUILD-LOG §5).
- Python replace scripts failed on strings containing `\n` inside f-strings, so later edits were made with the Edit
  tool or with separate small fix scripts.
- The clip gate (`week-14/hfgate.py`) first reported size and overlap FAIL on almost every frame. The cause was the
  toolkit, not the clips: this week's composition names were not yet in GATE T's data-image exemption list
  (`type_check.py` `DIEGETIC_PALETTE_PATTERNS`). The 22 week-14/15 names were added locally (that toolkit commit is not
  pushed upstream), and then every clip passed.
- Remotion's B00 landscape render timed out connecting to the browser while two HyperFrames renders shared the GPU;
  it was re-rendered alone with `--only B00` and passed.

**What Claude contributed, and what I accepted, changed or rejected.**
- Claude researched the history, the structure, error correction, masks and the patent (the graded fact sheet),
  wrote the encoder and the damage and logo tests, the three.js scenes, the HUD and the docs, and ran an independent
  fact-check pass. I picked the topic from the list, asked for HyperFrames, asked to skip the slides for now and to
  make the late week, kept my week-11 phone rule, and kept the fellows-repo rule that no surnames appear, so the
  code's designer is not named. Review of the 4K finals was pending at the time of writing.

**What I understand now, and what I still don't.**
- Now: most of a QR code is data, but the corner squares, timing stripes, alignment square and format strips each
  have a job; the bytes are laid in two columns at a time from the bottom right; a mask exists only to break up
  patterns that look like a corner square; and "30% error correction" is a best case in codewords, not a share of
  the area you can scratch off anywhere.
- Still don't: how much of this survives a real camera, print, blur and tilt (the run reads only clean images);
  whether the Japanese patent has also expired (the fact sheet only infers it); and whether viewers notice that the
  code grows from 29 × 29 to 33 × 33 between B03 and B04. The last is open in FEEDBACK.

Evidence: [`evidence/run.log`](./evidence/run.log), [BUILD-LOG](./BUILD-LOG.md).
