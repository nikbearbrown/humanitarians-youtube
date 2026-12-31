# PEDAGOGY.md — The Straight Road (GATE P)

**Reel:** `hai-the-straight-road` · 14 beats · Bella (`af_bella`) · Humanitarians AI
**Audience:** children / complete beginners.
**Source:** a from-scratch flow matching / rectified flow notebook — a 2D target
(two interlocking moons plus a ring), a velocity MLP, Euler sampling and a reflow
pass, NumPy only.

---

## 1. This reel teaches

Flow matching: the method behind Stable Diffusion 3 and Flux, which reduces to one
sentence — *draw a straight line from noise to data and learn the velocity along it*.

But the reel is not built around the method. It is built around the **paradox the
notebook measures**: every training line is dead straight, and the generated road
still bends. Straightness comes out at **0.682**, where 1.0 would be a ruler.

That bend is not a defect. It is the direct consequence of the thing that makes the
method work at all — the network learns the *average* of every line through a point,
and at the start of a journey that average points at the middle of every possible
destination. Straight lines going in, a bent road coming out.

The bend is also what makes the one-step shortcut fail, which is why beats B04–B06
run in that order: the bend, then its price, then the wish to remove it.

## 2. Provenance

Every on-screen figure is parsed from the notebook's **own recorded outputs** under
**10 assertions**, seven of which encode the argument rather than a value:

```python
assert FM_STR < 0.75                      # the generated road really does bend
assert RF_STR > 0.99                      # and straightening really straightens it
assert RF_LOSS < FM_LOSS / 100            # no averaging left to do
assert FM[1] > 100 * FM[8]                # one step on a bent road is a smear
assert RF[1] < FM[1] / 100                # straightening rescues the one-step case
assert RF[1] < FM[8]                      # one straight step beats eight bent ones
assert abs(RF[1] - FM[16]) / FM[16] < 0.10   # and lands LEVEL with sixteen
assert RF[100] > FM[100]                  # ← THE HONEST TRADE: worse given many steps
assert all(FM[a] >= FM[b] for a, b in zip(STEPS, STEPS[1:]))
assert FLOOR < RF[1]                      # the floor is below everything measured
```

The last-but-two assertion exists because of a mistake this build caught. The first
draft of B08 claimed one straight step was *better* than sixteen bent ones. It is
not: 0.0027 against 0.0026. The assertion failed, the narration was corrected to
"level with", and both numbers now appear on screen. That is the assertion doing its
job, and it is why they are written as claims rather than as range checks.

**Values on screen:** training loss first flow **1.5061** → reflow **0.0007** ·
straightness **0.682** → **0.998** · noise floor −0.0004 · MMD by Euler steps,
first flow **0.9449 / 0.0850 / 0.0237 / 0.0062 / 0.0026 / 0.0018 / 0.0015** at
1 / 2 / 4 / 8 / 16 / 32 / 100 steps · after reflow **0.0027 / 0.0022 / 0.0021 /
0.0019 / 0.0019 / 0.0018 / 0.0018**.

## 3. How the ideas are carried

| Real concept | What a child sees |
|---|---|
| a velocity field v(x, t) | every spot in the room has a little arrow in it |
| integrating the ODE | a speck reading the arrow under its feet, over and over |
| the flow matching objective | rule a straight line, stop somewhere on it, ask "which way, how fast?" |
| conditional paths vs the marginal field | many lines cross one spot, each shouting a different answer |
| the expectation in the loss | it settles on the average of everything it was told |
| curvature of the learned flow | the road bends even though every practice line was straight |
| why it curves | at the start the speck could still become anything, so it aims at the middle |
| Euler discretisation error | you march in a straight line between readings, so you fly off the curve |
| the one-step regime | a smear instead of a picture |
| reflow / rectified flow | train a second one on the pairs the first one chose for itself |
| distillation's fidelity cost | it copied a road, not the real pictures |

## 4. Honesty notes

- **The reel prints the row where its own subject loses.** At 100 Euler steps the
  reflowed model scores 0.0018 against the first flow's 0.0015. B09 is a whole board
  beat about that row, B10 is a statement card about it, and the verdict card repeats
  it. That row is the reason to believe the rest of the table.
- **MMD is not a perceptual score.** It is a distribution distance on a 2D toy, and
  "lower is better" only holds against a fixed reference set. The reel says "lower is
  better" and never translates a number into a claim about how a picture looks.
- **The noise floor is negative (−0.0004).** The estimator is unbiased, so two fresh
  real samples can score slightly below zero. The reel does not put the floor on a
  card, because explaining a negative distance to a child costs more than it buys; it
  is asserted in the build and recorded here instead.
- **This is a 2D toy, not an image model.** Nothing here is evidence about Stable
  Diffusion 3's quality. The reel names SD3 and Flux once, as where the method is
  used, and makes no measured claim about them.
- **"Dead straight" is about the training pairs, not the data.** The narration is
  careful that the straight thing is the line between a noise sample and a data
  sample; the learned field is what bends.
- **The arrow field in B01 is drawn, not plotted.** It is a schematic of what a
  velocity field is, with no numbers on it. Every scene that carries a figure
  (B04, B05, B08, B09, B11) is parsed.

## 5. Why this notebook was worth a reel

The method is fashionable and usually explained as "simpler than diffusion, and the
paths are straight". The notebook measures the paths, finds they are *not* straight,
explains why that follows from the maths rather than from a bug, fixes it, and then
publishes the case where the fix costs something. That full arc — claim, measurement
that complicates the claim, fix, price of the fix — is rare, and it is what B12 asks
the viewer to copy.

## 6. Verdict

```
VERDICT: PENDING — awaiting human sign-off.
```

Generated with `--no-gate`, on the record.
