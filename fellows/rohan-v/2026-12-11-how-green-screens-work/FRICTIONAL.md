# FRICTIONAL — How Green Screens Work

The frictional log for this piece of work: short, dated, honest entries about what was tried, where it
resisted, what was done about it and what was learned, appended as the work goes and never rewritten. What an
entry contains, and why: <https://www.humanitarians.ai/fellows#frictional-logs>.

## 2026-12-11 — A shot where the answer is known, and the metrics that nearly told the wrong story

> Written during the build (11 Dec, for the week of 7–11 Dec).

**Working on.** This week's STEM explainer: how green screens work. I asked for options, picked this topic, and
asked for one more video on my weekly progress (the other film this week). Hours: 20 for the week (Rohan's own
figure, given 2026-12-11). The evidence is a made-up studio shot (a drawn figure with 70 hair strands and a
see-through veil) where the program knows the right alpha of every pixel, filmed through a simulated camera sensor,
then keyed two ways.

**Tried, and expected.**
- No prediction was written down before the build.
- What was tried: a hard yes-or-no key with its threshold swept against the truth (best 0.33); a colour-difference
  key, G − max(R, B), with its clip levels swept the same way; spill on a grey shirt's edges and the rule that green
  may never exceed the brighter of red and blue; the same shot on a blue screen and with a green scarf; and an
  unevenly lit screen (a corner 35% darker and a fold).

**Where it resisted, and what I did next.**
- The first run gave the colour-difference key no clip levels, so it lost to the hard key. A `tune()` sweep now
  finds each keyer's best settings against the truth, the best case for both.
- The first spill measurement was blind: a white shirt clipped, and skin is redder than green anyway. The shirt is
  now grey (0.80, 0.80, 0.78) and spill is measured on the 6,712 shirt-edge pixels: 24.5 levels, 0.0 after the fix.
- Hair strands that ran out of the frame piled up on the top row; out-of-frame points are now dropped.
- The whole-image composite error favoured the hard key (2.6 against 3.2), because sensor noise in the soft key
  spreads small errors everywhere. On the hair and veil, where keying is hard, the difference key halves the error
  (18.8 → 9.0). Both numbers are in FACTCHECK; the film speaks only about the hair and veil, and says so there.
- "Why green" came out mixed. The green channel was 29% less noisy, as the sensor layout predicts, but blue's key was
  slightly cleaner overall (3.1% of pixels off against 3.7%). B05 claims only the channel noise, then the scarf (99%
  keyed out on green, 0% on blue), which is the clear result.
- The research pass dropped two claims before the script: a film-era reason for blue screens (sources contradict)
  and "the earliest blue screen" (travelling-matte patents go back to 1927). The patent holders' names were later
  removed from the docs, the code comments and a scene id (fellows-repo rule).
- Snapshot review found the panes too small (cameras moved closer), a sensor tile that read as skewed (less
  rotation), pane labels ghosting during push-ins (faster fade), phone pane labels touching (shortened), and B01's
  three panes piling up at the end with their labels on top of each other (the shot now steps back and fades, the
  alpha takes its place, the composite comes in on the right).

**What Claude contributed, and what I accepted, changed or rejected.**
- Claude offered the topic options, researched the sources (the graded fact sheet), wrote the made-up shot, the
  sensor, both keyers and the docs, and built the three.js scenes and the HUD. I picked the topic and kept my phone
  rule and the no-surnames rule. Review of the 4K finals was pending at the time of writing.

**What I understand now, and what I still don't.**
- Now: keying gives every pixel an alpha, not a yes or no; a key that measures how much greener a pixel is keeps the
  hair and the veil; spill is light from the screen and has a one-line fix; green is cleaner on a sensor, but
  anything green vanishes with it; and uneven light defeats any keyer.
- Still don't: how a commercial keyer handles motion blur and compression; whether green's cleaner channel helps the
  key on real footage, since my test said not by much; and how much "stand well back" buys in a small room.

Evidence: [`evidence/run.log`](./evidence/run.log), [MEASUREMENTS](./MEASUREMENTS.txt).
