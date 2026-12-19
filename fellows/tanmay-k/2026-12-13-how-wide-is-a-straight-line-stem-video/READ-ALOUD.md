# READ-ALOUD: How Wide Is a Straight Line? (Week 35 topic video, long film, 16:9), v1, SIGNED 2026-12-13 (Tanmay, "Gate P pass")

Narration draft for Gate P. Numbers in words. Every figure comes from our own solver (`experiment/solver.py`; results and checks in `MEASUREMENTS.md`) or from a source in `FACTCHECK.md` (rows marked VERIFY are not yet checked against the primary source). Pace: last week's long film measured 3.4 words a second (920 words in 271 s of audio); this script, 826 words, is about 4:03. Working title; Tanmay may rename. Structure: ONE SPECTRUM THAT WIDENS (three grids, thirty-two, sixty-four, ninety-six points a side), the same solver at each size.

Risk notes held in view (Tanmay): **channel safety**, nothing here comes from any other video, only our solver and cited books; **physics scope**, every claim is about our solver on finite cubes at three Reynolds numbers; the line is never said to be reached; nothing about real flows; two-dimensional turbulence is named once as different.

## Say-it-right checklist (to confirm by ear)
| Word | Should sound like | Where |
|---|---|---|
| Kolmogorov | kol-moh-GOR-off (voice-only respelling "Kolmogoroff", text unchanged; the default voices it with the stress on the first syllable and ends "-ov"; confirm by ear) | B01, B07, B08 |
| Tanmay Kulkarni | TAN-may Cool-car-knee (respelled in the audio script) | B01, B10 |
| Reynolds | RENN-olds | B03 onward |
| k | "kay" (the letter) | B01 onward |
| five-thirds, minus five thirds | "minus five thirds", then "about minus one point seven" the first time | B01 |
| figures | every figure in words; years in words | all |

## The script

**B00 · ONE LINE, TWO ANSWERS** (~19 s) — curious, flat

I fitted a straight line to a spectrum from my own turbulence simulation, and asked for its slope. It said minus two point seven. Then I slid the window along the very same data and asked again, and it said minus six point six. One spectrum, one kind of line, two answers. This film is about why, and about how wide a straight line really is.

_On screen: a curve on log axes; a short line segment fitted at the left, label "slope: minus 2.7"; the segment slides right, label changes to "slope: minus 6.6". Label: "Same data, my own solver"._

**B01 · WHAT A SPECTRUM IS** (~34 s) — hands-on

I'm Tanmay Kulkarni, in for Humanitarians AI. This week's topic is Kolmogorov's turbulence law. Stir a fluid and it fills with swirls of every size. A spectrum says how much energy sits in swirls of each size, big swirls on the left, small ones on the right. Kolmogorov's theory says that in between, energy is handed down from big swirls to small ones at a steady rate, and that the energy at each size then falls off as the wavenumber k to the power minus five thirds. On a log plot that is a straight line with slope about minus one point seven. So the real question is over what range that line holds.

_On screen: a sketch of a big swirl splitting into smaller ones; a spectrum drawn with the left end (big), the right end (small), and the straight stretch between them labelled "claimed: slope minus five thirds". **As the claim is spoken, a second small panel slides in beside it: the same spectrum multiplied by k to the five thirds, with a flat target band labelled "if the line is real: flat" and the caption "the test I will use". This is the framework, on screen before the first example; B04 reuses the same panel.**_

**B02 · BUILDING THE FLUID** (~24 s) — plain

To look for that line I wrote my own solver. It fills a cube, with wrap-around sides, with a fluid, and pushes it steadily at the big scales so it keeps churning instead of dying out. I set the thickness of the fluid so the smallest swirls are just resolved. Before trusting it I ran it against known answers: it conserves energy the way it should, and a textbook starting flow begins with exactly the energy and the loss rate the formula gives.

_On screen: a cube with wrap-around arrows; an energy-in arrow at the large scales and a heat-out arrow at the small scales; a checklist of the tests ticking off._

**B03 · THE SMALLEST GRID** (~19 s) — measured

My first run has thirty-two points along each side, and a Reynolds number, measured at a middle scale, of about seventeen. I fitted the line over a few stretches of wavenumber and got minus four point five, then minus six point two, then minus six point five. Nowhere near minus one point seven. On this grid there is no straight line to measure.

_On screen: the thirty-two grid spectrum, three fit segments drawn in turn, each labelled with its slope; a dashed reference line at minus five thirds that none of them touches._

**B04 · FLATTENING IT** (~24 s) — plain

There is a better way to look. Multiply the spectrum by k to the five thirds. If the straight line is real, that cancels it, and the plot goes flat. I did that, and mine does not go flat. It rises to a hump at the big scales, where I push the fluid, and then falls away. The longest stretch that stays flat to within ten percent is at most two neighbouring wavenumbers wide, and it sits on the side of that hump.

_On screen: the same spectrum divided by the line; a flat band drawn as the target, with the actual curve rising then falling through it._

**B05 · SLIDING THE WINDOW** (~26 s) — measured

Now a bigger grid, sixty-four points a side, Reynolds number about thirty-three. Same question, but this time I slid the window. A fit over wavenumbers three to six gives minus two point seven. Starting at four, minus three point eight. At seven, minus five point three. At ten, minus six point six. I split the run into four time blocks, and the slope barely moved between them, so this is not noise. The slope is not a property of the spectrum. It is a property of where I looked.

_On screen: the sixty-four spectrum with a window sliding right; a plot of fitted slope against window start falling from minus 2.7 to minus 6.6, with the dashed minus five thirds line high above it._

**B06 · GROWING THE GRID** (~26 s) — measured, careful

Then a grid of ninety-six points a side, Reynolds number about forty-seven. Look at the same window, wavenumbers three to six, on all three grids. Minus four point five, minus two point seven, minus one point eight. It climbs toward minus one point seven. I should be cautious here. That window sits right next to where I push the fluid, and the ninety-six run is the shortest, with its energy still drifting. So I read this as the line leaning the right way, not as the line arriving.

_On screen: the three slope-against-window curves on one plot, shifting up and to the right as the grid grows; the three numbers at the left edge; a note: "shortest run, energy drifting"._

**B07 · HOW LONG IS THE RANGE** (~24 s) — explaining

Why would a bigger grid help? Because Kolmogorov's line only holds between two scales: the size of the biggest swirls and the size of the smallest. I measured that ratio: thirteen on the small grid, twenty-one, then twenty-nine. It grows with the Reynolds number the way the standard scaling says, within about ten percent. But a clean line needs that ratio to be far larger than twenty-nine. With twenty-nine, there is hardly room between the two ends for a middle.

_On screen: a bar of scales from the biggest swirl to the smallest, three lengths for the three grids; "13, 21, 29" labelled; the unused middle shaded empty._

**B08 · WHAT THIS DOES AND DOES NOT SAY** (~24 s) — measured

Here is what I am claiming. My solver, a cube with wrap-around sides, three dimensions, three Reynolds numbers. At those, I cannot see the line, and the slope I measure depends on the window. I am not saying Kolmogorov was wrong. His law is about much larger Reynolds numbers than my laptop can reach. A bigger grid, a hundred and twenty-eight points a side, I did not run. And this is not a statement about weather or any real flow.

_On screen: a short text card: "My solver. Three dimensions. Three Reynolds numbers. Not tested: larger grids, real flows." One line about two-dimensional turbulence being different, small._

**B09 · YOUR TURN** (~21 s) — handed over

So here is something to try. When a power law turns up with an exponent attached, ask over what range it holds. Plot the data divided by the line, and see whether it goes flat. Then slide the window and watch the exponent. A straight line is a claim about a range. The line is in the theory. What explained its absence from my data was asking how wide it should be.

_On screen: a generic log-log scatter with a fitted line; the window sliding; the compensated plot beside it. **A three-step card, each line appearing as it is spoken: "1. Over what range does the line hold?"  "2. Divide the data by the line: is it flat?"  "3. Slide the window: does the slope move?" Held until the sign-off. The card is the viewer's task, copyable from the freeze-frame.**_

**B10 · SIGN-OFF** (~2 s)

Tanmay Kulkarni, in for Humanitarians AI, signing off.
