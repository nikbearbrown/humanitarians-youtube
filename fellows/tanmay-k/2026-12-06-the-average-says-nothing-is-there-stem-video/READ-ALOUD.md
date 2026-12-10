# READ-ALOUD: The Average Says Nothing Is There (Week 34 topic video, long film, 16:9), draft 1, signed at Gate P 2026-12-06

Narration draft for Gate P. Numbers in words. Every figure comes from our own program (`experiment/ising.c`; results and their checks in `MEASUREMENTS.md`) or from a source listed in `FACTCHECK.md`. About three words a second. Working title; Tanmay may rename. Structure: ONE GRID THAT GROWS (four by four, then six, eight, ten, twelve, sixteen), the same program at each size.

Risk notes held in view (Tanmay): **channel safety**, nothing here comes from any other video, only our program and cited papers; **physics scope**, the model is said to be a model, not water, not a real magnet, nothing is claimed at the critical temperature, the flip trend is a trend not a law.

## Say-it-right checklist (to confirm by ear)
| Word | Should sound like | Where |
|---|---|---|
| Ising | EYE-sing (the voice's default is EYE-zing; voice-only respelling "Eye-sing") | B09 |
| Tanmay Kulkarni | TAN-may Cool-car-knee (respelled in the audio script) | B01, B11 |
| Onsager, Yang | ON-sah-ger (the voice's default is "ON-si-jer"; voice-only respelling "On-sah-ger"), YAHNG (default is right) | B07 |
| figures | every figure in words; "point nine one one" read digit by digit; no years appear | all |

## The script

**B00 · THE ZERO THAT WASN'T THERE** (~22 s) — curious, flat

I ran a tiny magnet on my computer for four hundred thousand steps, and asked for its average. The average was close to zero, as if nothing were there. Then I looked at one single moment. The magnet was almost completely lined up. Both of those are true, and the gap between them is this film.

_On screen: a four by four grid of up and down squares, flipping; a running average line settling near zero; then a freeze on one moment, nearly all squares the same colour. Label: "Sample run, my own program"._

**B01 · THE GRID AND THE SCORE** (~38 s) — hands-on

I'm Tanmay Kulkarni, in for Humanitarians AI. This week's topic is phase transitions and free energy, and I wanted to watch one happen. So I built a tiny simulation. It holds a grid of spins, each pointing up or down, and each one prefers to match its neighbours. Heat shakes them at random. I give the whole grid one score: the share pointing up, minus the share pointing down. Minus one means all down, plus one means all up, and zero means an even split.

_On screen: the grid; the rule drawn as one square and its four neighbours; a number line from minus one to plus one with the grid's score as a marker._

**B02 · THE AVERAGE AND THE MOMENT** (~34 s) — plain

One step, which I will call a sweep, gives every spin a chance to flip. I ran four hundred thousand sweeps at a temperature below the point where the magnet loses its order, and wrote down the score after each one. The average of all those scores was close to zero. But the average of the score, ignoring the sign, was point nine one nine, nearly the top of the scale. So the grid is nearly all one way at every moment, and the average says it is not.

_On screen: the score marker jumping between the two ends; two numbers: "average of the score: near zero" and "average ignoring sign: 0.92"._

**B03 · TWO HUMPS** (~38 s) — measured

So where is the grid, if not near zero? I counted how often each score showed up. There is no hump at zero. There are two, one at each end. Fewer than one sweep in a hundred landed anywhere near the middle. The average sits in the gap between the humps, the one place the grid almost never goes. An average can describe a place nobody visits.

_On screen: a histogram of the four by four run, two tall bars at the ends, a thin dip in the middle; the average drawn as a vertical line in the dip: "the average"._

**B04 · THE VALLEYS** (~46 s) — explaining, careful

Physicists call this a landscape of free energy. A system at a fixed temperature drifts toward lower free energy, which trades its energy against its disorder. Here is the useful part. Take the histogram and turn it upside down, using the logarithm of how often each score appears. That gives the free energy for each score, up to a constant. Two humps become two valleys. The grid sits in one valley and, now and then, hops over the hill to the other. Above the critical temperature there is only one valley, and I will show that later.

_On screen: the histogram flips into a curve with two valleys; a ball sits in one valley; label "free energy, from my measured counts"; source line: "Landau and Lifshitz, Statistical Physics"._

**B05 · THE HOP, COUNTED** (~32 s) — measured

How often does it hop? I counted how many times the sign of the score changed. On the four by four grid it changed two thousand one hundred twenty-six times in four hundred thousand sweeps, about once every hundred ninety sweeps. Over that long a run, the grid spends about as long in each valley, so the average cancels. That is all the average was doing.

_On screen: the score trace with each sign change marked; counter "2,126 hops in 400,000 sweeps"._

**B06 · GROW THE GRID** (~52 s) — building

Now I make the grid bigger, and change nothing else. A six by six grid hopped six hundred twenty-eight times, an eight by eight grid two hundred thirty, and a ten by ten grid eighty-five. A twelve by twelve grid hopped thirty-four times, and a sixteen by sixteen grid just three, and in some of my runs, none. Each time I add two rows, the hops get roughly three times rarer. I am calling that a trend, not a law, because the counts at the top are small. The average tells the story here. On a big grid the run barely crosses, so it mostly sits in one valley, and the average stops being zero.

_On screen: the grid grows in steps (4, 6, 8, 10, 12, 16) with the hop count beside each; the score trace on the largest grid stays on one side. Label: "five runs per size"._

**B07 · CHECKED AGAINST THE EXACT ANSWER** (~40 s) — careful

Was the simulation right, though? I checked it against an exact count. On the four by four grid I counted every possible arrangement, sixty-five thousand five hundred thirty-six of them, and computed the exact averages. They matched my runs to within four ten-thousandths. For big grids, there is a famous exact answer. Onsager found the critical temperature in nineteen forty-four, two point two six nine in these units, and Yang found the alignment below it in nineteen fifty-two. At my temperature his answer is point nine one one, and my grids from eight by eight up give point nine one one.

_On screen: two small tables: "4x4: exact vs run" and "alignment: exact 0.911, mine 0.911"; sources: "Onsager, Phys. Rev. 65 (1944)"; "Yang, Phys. Rev. 85 (1952)"._

**B08 · THE HOT SIDE** (~36 s) — contrast

Now raise the temperature above that critical point, to two point six. The grid is disordered, and the histogram on the big grid has one hump, at zero. Here the average is honest: it matches where the grid actually is. The alignment score ignoring the sign does not drop to zero on a small grid, though. It is point seven three on the four by four and point three on the sixteen by sixteen. A random grid still leaves a little leftover, and the bigger the grid, the smaller it is.

_On screen: the sixteen by sixteen histogram at the hot temperature, one hump; the average line sits on the hump; a small bar chart of alignment 0.73 to 0.30 across sizes._

**B09 · WHAT THIS IS NOT** (~40 s) — careful

Now the limits. What I measured is a model, the two-dimensional Ising model, a clean worked example of the free-energy picture. It is not water, because ice melting into water is another sort of transition, with a sudden jump, while this one is smooth. Nor is it a real magnet, and I draw no conclusion about any material. I made no claim right at the critical temperature. It is one update rule, square grids, and one length of run.

_On screen: a plain card with four lines: "a model, not water", "not a real magnet", "nothing claimed at the critical temperature", "one update rule, square grids"._

**B10 · YOUR TURN** (~34 s) — handed over

Your turn, then. Take any measurement you rely on, a daily number or a score, and plot how often each value shows up, not just its average. If it has two humps, the average describes a place nothing visits. Then ask how long you would have to wait for the average to mean something. The average said nothing was there. The picture said something always was.

_On screen: the viewer's template: a histogram with a mean line; the two prompts as short lines; the title card._

**B11 · SIGN-OFF** (~6 s)

Tanmay Kulkarni, in for Humanitarians AI, signing off.

---
Signed at Gate P 2026-12-06 (`PEDAGOGY.md`): mechanical and uniqueness pass, phoneme check, and `FACTCHECK.md` re-read of every figure and physics sentence (marked MODEL or TEXTBOOK). About 820 narration words (about four and a half minutes at three words a second).
