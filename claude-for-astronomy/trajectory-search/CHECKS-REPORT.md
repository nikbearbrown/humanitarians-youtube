# CHECKS-REPORT — Ep. 20, *trajectory-search*

Written **before the first slate compiles**, per the PROOF GATE.

---

## Beat classification

```
14 SHOW / 0 justified-HOLD / 0 PUNT-flagged
```

Every beat names its on-screen artifact in `shot.show`. No beat is a bare
CARD; no beat makes a factual claim the viewer cannot see being made.

| beat | class | the artifact it names |
|---|---|---|
| B00 | SHOW | composer types the ask; three output lines land in order |
| B01 | SHOW | name card; a card splits down a centre rule, halves fill |
| B02 | SHOW | three lines land, the third underlined in the accent |
| B03 | SHOW | `fuel.png`; two readouts arrive against the curve |
| B04 | SHOW | `assist.png`; both frames named, 30.7 becomes 37.7 |
| B05 | SHOW | `tree.png`; four decisions stack, the count arrives |
| B06 | SHOW | `land.png`; both panels captioned, the legend taught, 92% |
| B07 | SHOW | `descent.png`; the ring named, then where downhill stopped |
| B08 | SHOW | three bars grow to 13.66, 18.60 and past both to 32.0 |
| B09 | SHOW | a card splits; the floor rises and the cost follows it |
| B10 | SHOW | two claims struck through, one lands accented |
| B11 | SHOW | artifact page; five lines land in order |
| B12 | SHOW | the prompt types itself while the voice reads it aloud |
| B13 | SHOW | title restates poster-style, handle and subline land |

**The PPT test.** No beat is exportable as a static slide. The two that came
closest were B09 (a card) and B10 (type only); both were authored as motion
that *enacts* the sentence — a floor rising and dragging a cost up with it,
and two claims being struck through on the spoken "not physics".

## Teaching arc

```
FRAMEWORK ✓   WORKED EXAMPLE ✓   FALSIFIABILITY ✓
SCAFFOLDED TASK ✓   BOOKENDS ✓   NO-SOURCE-NO-VERDICT ✓
```

- **FRAMEWORK before examples** — B02 states the whole idea in one breath
  (fuel is exponential / the map is mostly holes / the winner spends your
  margin) before any specific lands.
- **WORKED EXAMPLE** — B05 → B08 is the episode worked end to end: the
  search space named, both landscapes computed, one optimiser run on them,
  and scored. 0 of 600, median 32.0 against a best of 13.66.
- **FALSIFIABILITY** — B09 attacks the episode's own result with the
  episode's own machinery: change one constraint, 13.66 becomes 15.17.
  B10 generalises it rather than explaining it away, and says plainly that
  the search did not cheat.
- **SCAFFOLDED TASK** — B12's prompt applies the lesson to the viewer's own
  work (what is my optimiser allowed to spend that I never wrote a limit
  for) and the narration reads it aloud, then says what to look for.
- **BOOKENDS** — cold open (B00) → BLUF (B02) → body → verdict (B11) →
  handoff (B12) → title outro (B13).
- **NO-SOURCE-NO-VERDICT** — every verdict line in B11 traces to FACTCHECK.

## Laws checked at authoring time

| law | state |
|---|---|
| COLD OPEN | B00 is `ClaudeComposerAsk` with its result lines ✓ |
| EXECUTIVE-SUMMARY (Beat 2 = BLUF) | B02, plain language, gist not teaser ✓ |
| ILLUSTRATE | the Claude UI appears only at B00, B11, B12, B13. Ten inner beats illustrate ✓ |
| SHOW-DON'T-TELL | every beat carries a `show` block authored before its narration ✓ |
| NARRATION BUDGET | body beats 29–36 words; bookends exempt ✓ |
| HANDOFF | B12's prompt is read aloud verbatim and discussed ✓ |
| OUTRO | B13 restates the episode title ✓ |
| LOGO | `@HumanitariansAI` chip on B00/B12 (set explicitly), corner bug on every Manim beat ✓ |
| ACCENT | one terracotta moment per beat ✓ (table in SHOTLIST) |
| DOODLE-BANNED | none emitted ✓ |
| REBUILD | no screenshots, no lifted figures; five generated plates ✓ |
| DOUBLE-CHECK | 12 corrections logged in SOURCES ✓ |

## Boundaries

- **Ep. 17 (`scheduling-the-night`)** — the other optimisation episode, and
  the one that needed the sharpest fence. It schedules observations in TIME
  against weather and moonlight with the telescope fixed on the ground; this
  designs a path through GRAVITY, where the decision variables are departure
  dates and flight times and the cost is Δv. No shared quantity, plate or
  source.
- **Ep. 08 (asteroid tracking)** — predicts where a natural body will go.
  Nothing here detects or tracks one.
- **Ep. 06 (rover autonomy)** — a path across a surface, not through a
  gravity field.
- **Ep. 11, Ep. 15** — hardware design and Earth-orbit debris. Untouched.
- **Ep. 18, Ep. 19** — calibration and representation. This is about the
  objective and its constraints: the axes and the algorithm are both right
  and the answer is still not the mission.

## Runtime

```
409 words
x 0.3831 s/word (Ep. 19 measured: 148.42 s / 409 w... see note) = 156.7 s  (2:37)
worst observed model error across Ep. 06-19, +10.4%             = 173.0 s  (2:53)
ceiling                                                           180.0 s  (3:00)
```

> Note: Ep. 19 measured 148.42 s over 398 words = 0.3729 s/word; Ep. 18 gave
> 0.3831. The slower of the two is used here, deliberately, so the estimate
> errs toward the ceiling rather than away from it.

Measured MP3 durations replace this estimate entirely at the audio stage —
the estimate is a planning tool, never the clock.

## Spend

```
$0.00
```

Kokoro `af_bella` local · Manim CE · Remotion · PIL · numpy. No key is read
by any step in this build. Fellow Tier throughout.

---

## STOP

**GATE P binds here.** `PEDAGOGY.md` is signed. Audio generation follows.

---

# Post-GATE-P — what ran after the signature

| stage | result |
|---|---|
| Audio (Kokoro `af_bella`) | 14 beats, **154.58 s** measured · $0.00 |
| Runtime prediction | 409 w × 0.3831 = 156.7 s; actual 154.58 s (**−1.4%**) |
| Pacing solve | RT 1.550 (capped) / HOLD 0.128–0.970; mean tail 0.45 s |
| `RT_PORTRAIT` | **none needed** — identical reveals in both aspects |
| GATE L (beat lint) | clean |
| GATE A | 10/10 clean |
| GATE W | 10/10 clean |
| GATE B (`--curve-strict`) | **20/20 clean**, both aspects — one portrait fix |
| Remotion prop audit | 4 beats × 2 aspects, 0 unknown props |
| compile 16:9 | 14/14 slots, no slates → 3840×2160 |
| compile 9:16 | 14/14 slots, no slates → 2160×3840 |
| GATE V | **0 BLOCKER, 0 MAJOR — clean on BOTH 4K masters** |

## The resolution defect, and what it was hiding

`compile.py --height` **defaults to 720**. Both cuts compiled clean,
reported 14/14 slots, and were **1280×720 and 404×720** — not the 4K the
brief requires. Nothing in the pipeline announces pixel dimensions; the
`ffprobe` line in the finalise step caught it.

It was also corrupting the gate above it. GATE V had been reporting 3 MAJOR
on 16:9 and 4 on 9:16, all `low-contrast`. Re-run against the real 4K
masters: **0 and 0**. At 720p a hairline ink stroke anti-aliases toward the
page and the measured ink/background separation drops under the 0.30 floor;
at native resolution it clears. The gate was grading a proxy.

**Grade the master you are delivering**, at the resolution you are
delivering it.

## Seven more defects no gate could see

1. **`fuel.png` taught the opposite of its beat** — an exponential drawn on
   a log axis is a straight line, which reads as *proportional*. Every
   number on it was right.
2. **`land.png`'s ramp made the answer and the void the same colour** —
   opacity rose with cost, so the cheapest routes came out near-white, and
   white in that plate means *no route exists*.
3. **The assisted optimum was a grid boundary**, sitting in the last
   departure column of too narrow a window.
4. **B03's readouts contradicted their own curve** — 13.66 labelled above
   18.60 while the plate puts 13.66 below — and its x-axis caption named
   the y-axis quantity.
5. **B04 ran the flyby backwards**, drawing *after* above *before*.
6. **The portrait artifact title truncated** to "…Your Marg" — the Ep. 17
   defect recurring at a longer title.
7. **Dead canvas in B02, B08 and B09**, each breaking no margin and
   colliding with nothing.

## And one the physics refused

The episode's original thesis — "the global optimum is a knife edge, prefer
a robust one" — was **discarded because the computation contradicted it**.
The Earth–Mars landscape is a broad bowl; the most slip-tolerant alternative
to its optimum saves 25 m/s. The episode was rebuilt around Mercury and
around what the search actually showed. The expected "direct is easy,
assisted is hard" contrast failed too: downhill fails on both.

**Nothing was passed with `--lenient`.** There was nothing to pass.
