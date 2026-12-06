# Frictional log — Making It Small

## 2026-12-04 — 5:16, 17 beats, Bella / Humanitarians AI

Evidence in this folder: `beat_sheet.json`, `PEDAGOGY.md`, `build_beat_sheet.py`, `KidSmall.tsx`. Master MP4 held outside Git per repository policy. (YouTube: TBD.)

**What I was working on.** A kid-friendly explainer of a from-scratch model-compression
notebook — quantisation, pruning and distillation on a 317,450-parameter model, NumPy
only.

**What I tried, and what I expected.** Three tricks, three beats, done. I expected this
to be the simplest of the five reels to build.

**Where it resisted, and what I did next.**
* It was the hardest, because the notebook runs every method *past* the point where it
  works. Eight bits is free (74.0% → 74.1%). Four bits costs almost nothing. Three bits
  starts to hurt. Two bits is **11.6%** — the floor falls out with no warning. The same
  shape appears in pruning: half the weights gone is fine at 73.4%, 98% gone is 25.6%.
  Every trick arrives with its own cliff, and a reel that showed only the flat part
  would be teaching children to walk off it.
* So the structure became three tricks and three cliffs, and the cliffs get equal
  screen time. That is more beats than I planned and the reel is longer for it.
* The best thing in the notebook is the reason for the 2-bit cliff, and it is genuinely
  lovely: **one** weight at 10.37 among neighbours around 0.76. Quantise per-tensor and
  that single giant sets the ruler for everyone — 10.0% accuracy. Give each channel its
  own ruler and it is 72.9%. Nothing about the model changed between those two numbers;
  only how you measured it. I rebuilt the middle of the reel around that, because "one
  outlier decided the scale for everybody" is a lesson that leaves the subject entirely.
* The distillation result is the one I double-checked hardest. The 3,434-parameter
  student reaches 39.5% on real labels and 70.5% on the teacher's soft answers. That
  reads like a typo. It is not — the near-misses in the teacher's output are the lesson,
  and the reel says exactly that. Pinned it with
  `assert float(S_HARD) > 1.5 * float(S_REAL)` so the closing claim cannot drift away
  from its evidence.
* Five dense scenes came in under the 13-second floor on the first pass. Lengthened all
  five with substance — what a bit actually buys you, what per-channel means, what a
  soft answer looks like — not with filler.

**What Claude contributed, and what I did with it.** Mine: the decision to give the
cliffs equal weight to the wins, and to rebuild the middle around the outlier rather
than treat per-channel scaling as an implementation detail. Claude's: five cartoon
scenes, the parsing, the nine assertions.

**What I understand now, and what I still do not.**
* Understood: a notebook that deliberately runs past the breaking point is worth more
  than one that stops at the good result. Three of the five reels in this batch got
  their spine from a failure the notebook chose to measure.
* Understood: "nothing about the model changed, only how you measured it" is the single
  most transferable sentence in this batch, and it took three rewrites to get it short
  enough for a child.
* Not resolved: "92× smaller" is a parameter count, not a file size and not a speed. I
  say parameters on screen. A viewer who wants to know how much faster it runs will not
  find that here, because the notebook does not measure it.
* Not resolved: the student does not beat the teacher (70.5% against 74.0%). The claim
  is narrower than it sounds — soft answers beat real labels *for the student* — and I
  am not certain a child takes away the narrow version rather than the wide one.
