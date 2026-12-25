# VISUAL-QC — Ep. 20, *trajectory-search*

A gate passing is not the frame being right — and this build added the
inverse: **a gate failing is not the frame being wrong.** GATE V reported
3 MAJOR on 16:9 and 4 on 9:16, and the frames were fine. Then the probe
found something the gates could not: the masters were not 4K.

**Final state: 3840×2160 and 2160×3840 · GATE V 0 BLOCKER, 0 MAJOR on both
cuts · nothing passed with `--lenient` — there was nothing to pass.**

---

## 1. The defect that every gate passed and the probe caught

`compile.py --height` **defaults to 720.** Both masters compiled, both
reported `14/14 slots filled`, GATE V graded them, GATE B had passed 20/20,
and the files were **1280×720 and 404×720** — a sixth of the delivered
resolution and the wrong deliverable entirely.

Nothing in the pipeline says so. The compile log prints duration and slot
count, not pixels. The only thing that caught it was `ffprobe` in the
finalise step, printing `WxH` next to the name it was about to deliver.

**And it was silently corrupting the QC above it.** Re-running GATE V
against the real 4K masters took it from 3 and 4 MAJOR to **0 and 0**. Every
low-contrast flag was an artefact of the downscale: at 720p a hairline ink
stroke is anti-aliased toward the page, so the measured ink/background
separation falls below the 0.30 floor. At native resolution the same stroke
is crisp and clears it.

So: **grade the master you are delivering.** Pass `--height 2160` for 16:9
and `--height 3840` for 9:16, and point GATE V at the dated file.

---

## 2. Defects no gate could see, found by reading frames (7)

### 2a. `fuel.png` taught the opposite of its beat

The plate's whole job is "a small saving in Δv is an enormous saving in
mass". It was drawn on a **log** y-axis — the natural choice for a quantity
spanning 1 to 400 — and on a log axis an exponential is a **straight line**.
A straight line says *proportional*. Every number on the plate was correct.
Linear axis, and the curve does what the rocket equation does: nothing for a
long time, then everything at once.

Its sibling: the curve was **clamped** to the top of the axis, drawing a
horizontal run along the ceiling. On a curve whose entire meaning is "it
never stops rising", that reads as levelling off. Now it stops instead.

### 2b. `land.png`'s ramp made the two things it exists to separate the same colour

Opacity rose with **cost**, so the cheapest routes rendered near-white — and
cream in that plate means *this itinerary does not exist*. The answer and
the void were within a few values of each other. Inverted: darkest ink is
cheapest, bare page is impossible. The floor later went from 0.28 to 0.38 so
the route/no-route boundary is a hard edge rather than a fade.

### 2c. The assisted "global optimum" was a grid boundary

The first search ran departures to mid-2028 and put its minimum in the
**very last departure column**. That is not a minimum, it is the edge of the
box. Widened to 2.5 years — more than one 584-day Earth–Venus synodic period
— and the optimum moved inside.

### 2d. B03's labels contradicted the curve they were labelling

18.60 sits **high** on the plate and 13.66 sits **low**. The readouts had
13.66 on top. An eye tracking the terracotta marker up to its label crossed
the ink one. Nothing overlapped; no gate can see a reading order.

Same beat: the caption under the plate read *"propellant, as a multiple of
dry mass"* — which is the **y** axis — while sitting exactly where an x-axis
label goes.

### 2e. B04 ran the flyby backwards

The right panel's *after* triangle was drawn above the *before* one, so
reading top-to-bottom gave the faster heliocentric velocity first. Every
vector was correct and the order was wrong.

### 2f. The portrait artifact title truncated — the Ep. 17 defect, again

The 9:16 card fits about 21 characters. Dropping the `- one page` tag got
*"The Search Spends Your Margin"* down to 29 and it still rendered as
**"The Search Spends Your Marg…"**. `shortsetup20.py` now substitutes a
shorter card name from `metadata.short_artifact_title`.

Note the direction: it only ever **shortens**. Ep. 19 shipped a portrait
line that was *longer* — it absorbed the line below while that line went on
rendering, so portrait stated one fact twice. The outro still restates the
full title, and it wraps rather than truncating (checked).

### 2g. Dead canvas in three beats

B02's card left the bottom quarter of the frame holding nothing but the
wordmark; B08's tracks stopped at x 1.70 and left the right quarter empty;
B09's card was 2.30 tall inside a 4.30 band, so a full unit of nothing sat
under the hairline. None breaks a margin, none collides with anything, so
none is visible to a gate.

---

## 3. A defect GATE B did catch

**B06, portrait — text-on-text at 62%.** The 92% stack had been pushed to
y −2.10, below `FIG_BOT`, and ran straight through the closing line. The
same beat's plate was also hanging 0.18 above `FIG_TOP` and 0.04 off the
hairline — *that* part GATE B did not catch, because a plate's frame is
still inside the safe area. Both came from budgeting the portrait band by
eye instead of from `FIG_TOP` downward.

---

## 4. What the physics refused to do

The episode's **original thesis was discarded** because the computation
contradicted it. The plan was "the global optimum is a knife edge; prefer a
robust one", tested on an Earth–Mars porkchop. That landscape is a broad
bowl: a ±10-day slip costs 183 m/s at the optimum, and the most
slip-tolerant alternative saves **25 m/s**. There was no knife edge.

The expected follow-up contrast — "direct is easy, assisted is hard" — also
failed. Local descent fails on **both** landscapes. And the direct
landscape's success rate moved 28/600 → 1/600 → 12/600 as the grid step
changed, so it is a property of the sampling as much as of the surface and
**is not spoken or shown**. Only the two grid-stable numbers are.

---

## 5. Verified NOT defects

Each checked by opening a rendered frame at native resolution.

- **The short underline under B02's third line** at the 85% sample is
  `Create` caught mid-draw, not a clipped rule. Complete at the beat's end.
- **B10's closing note missing** at 85% — same cause, a `FadeIn` ~20%
  through. Present at the end.
- **My own contrast probe flagged B02 (landscape) and B09 (portrait)** at
  2.0:1 and 1.7:1. Both are frames dominated by a **white card**, which the
  probe picks as "the page", making the cream *background* the measured
  ink. Pure ink on white in both. The probe's artifact, not the frame's.
- **Type contrast on every GATE-V-flagged frame**, measured against the
  modal page colour: **4.9 – 8.3 : 1**, against a 4.5:1 WCAG floor for body
  text, with 54–71% of the averaged "ink" being plate area.
- **Composer footer chip** — `@HumanitariansAI` on B00 and B12, both
  aspects. The schema default is `@NikBearBrown` and Ep. 17 shipped it by
  accident.
- **`Fable 5` in the composer's model chip** — left deliberately. It is the
  Claude app's own chrome and this is a FIDELITY brand ("do not retint it,
  theme it, or improve it"); every episode in the series carries it, and a
  substituted model name would be worse fidelity, not better. Flagged here
  because DOUBLE-CHECK LAW bans version numbers that date a video, and this
  is the one place the rule is deliberately not applied.
- **Pacing parity** — every Manim clip has an **identical frame count** in
  both cuts. No `RT_PORTRAIT` anywhere.
- **Masters carry no slates.** 14/14 filled in both cuts.
- **B13's title wraps in portrait**, so OUTRO LAW's restatement survives at
  9:16 even though the artifact card could not hold it.

---

## 6. What was looked at

- 16:9: B00, B02 (×3), B03 (×2), B04, B06 (×2), B07, B08 (×2), B09, B10 (×2),
  B11, B13
- 9:16: B03 (×2), B06 (×2), B09 (×2), B00, B11 (×2), B13
- All five plates, before any scene was written, and `fuel.png`,
  `assist.png` and `land.png` again after each redraw
- GATE B's annotated output for all 20 scene/aspect pairs
- One frame of the delivered 4K master, at 3840×2160, to confirm the
  resolution fix reached the file that carries the name
