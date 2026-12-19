# READ-ALOUD (Short): How Wide Is a Straight Line? (9:16), v1 (draft 3d), SIGNED 2026-12-13 (Tanmay, "Gate P pass")

Its own script, one continuous arc on one spectrum; not cut from the long film. **Draft 3 (Tanmay: the Short must give enough context for the long film):** a viewer who sees only the Short now gets everything the long film assumes: what a spectrum is, what the law claims and who made it, what a slope and a window are, what the Reynolds number means, the flatten-it test, and why a short range is the reason. The long film then adds the build, the checks, the full window sweep and the caveats on screen. Numbers in words. Pace about two point six words a second (voice speed 0.8). Drafts 3a and 3b were 504 and 458 words (3:13 and 2:56, too close to the three-minute Shorts limit); this cut (3d, after the proof review) keeps every piece of context at 451 words. Last week's Short measured 2.84 words a second (376 words in a 132 s file), so this one is about 2:39, 21 seconds under the three-minute limit; confirm from the audio and trim a beat if it runs over. Risk notes as in the long film: nothing from any other video; every claim is about our solver on finite cubes at three Reynolds numbers; the line is never said to be reached. Figures from `MEASUREMENTS.md`; textbook claims per `FACTCHECK.md` (VERIFY rows not yet checked).

## On-screen plan (script stage; phone rules from the Shorts rubric)
One continuous scene, state carried across beats, no hard cuts: a single plot panel that changes, never a new slide. Safe area: content between 12% and 75% of the height; nothing in the right rail; every figure and headline at least 30 px at 1080 wide; a muted-readable headline per phase (top of the safe area); something changes at least every 3 seconds; no silence of one second or more; last frame loops to the first (the plot with the first slope readout). Figures shown are the measured ones from `MEASUREMENTS.md`, drawn from our own data. The source card for Kolmogorov 1941 is held two seconds in S02.

**S01 · HOOK**
I fitted a straight line to a spectrum from my own turbulence simulation, and asked for its slope, and it said minus two point seven. Then I slid the window along the very same data, and it said minus six point six. How can one spectrum have two slopes?

_On screen, headline "One spectrum, two slopes": the 64-point spectrum on log axes; a short fit segment on the left with a large readout "-2.7"; the segment slides right and the readout changes to "-6.6"._

**S02 · WHAT THE LAW CLAIMS**
I'm Tanmay Kulkarni, in for Humanitarians AI. Stir a fluid and it fills with swirls of every size. A spectrum says how much energy sits in swirls of each size, big on the left, small on the right. Kolmogorov's theory says that in the middle, energy passes down from big swirls to small at a steady rate, so the spectrum there is a straight line on a log plot, with slope about minus one point seven.

_On screen, headline "The claim: slope -5/3". A swirl splitting into smaller swirls (3 s), then the spectrum with its straight middle stretch drawn in and the label "slope about -1.7". Source card, held 2 s: "Kolmogorov 1941 (Proc. R. Soc. A, 1991 translation)"._

**S03 · HOW I LOOKED FOR IT**
I built my own solver and tested it against known answers. To read a slope, I fit a line over a stretch of swirl sizes, and that stretch is the window. I ran three grids, thirty-two, sixty-four and ninety-six points a side. A bigger grid lets me afford a more violent flow, which the Reynolds number measures: how strongly the fluid moves against how thick it is. Mine came out at about seventeen, thirty-three and forty-seven.

_On screen, headline "Three grids, three Reynolds numbers". A wrap-around cube; three chips appear one at a time: "32 points, Re 17", "64 points, Re 33", "96 points, Re 47". A bracket labelled "window" appears over a stretch of the spectrum as it is defined._

**S04 · THE SMALLEST GRID**
On the smallest grid I fitted three windows: minus four point five, minus six point two, minus six point five, so no straight line there.

_On screen, headline "Smallest grid: no line". The 32-point spectrum with three fit segments in turn, readouts "-4.5", "-6.2", "-6.5"; a dashed line at -1.7 that none touches._

**S05 · SLIDING THE WINDOW**
On the middle grid, a window starting at a big swirl, wavenumber three, gave minus two point seven. Starting at ten, minus six point six. Four separate stretches of time agreed, so it was not noise. The slope depended on where I looked.

_On screen, headline "Same data, different window". The 64-point spectrum; the window slides from wavenumber 3 to 10, readout "-2.7" falling to "-6.6"; a small badge "4 time blocks agree"._

**S06 · THE FLATTEN TEST**
A cleaner test: multiply the spectrum by the wavenumber to the five thirds. Where the law holds, the line cancels and the plot goes flat. Mine never did, and instead rose to a hump where I push the fluid, then fell away.

_On screen, headline "The flatten test". The spectrum multiplied by k^(5/3) beside a flat target band labelled "flat if the law holds"; the measured curve rises to a hump and falls through the band. Side by side, held 2 s._

**S07 · GROWING THE GRID**
Now one window, wavenumbers three to six, on all three grids: minus four point five, minus two point seven, minus one point eight. It leans toward the law as the flow gets more violent. I won't call that arriving: the window is next to where I push the fluid, and the biggest run is my shortest.

_On screen, headline "Same window, bigger grid". The three curves on one plot with the window 3 to 6 marked; readouts "-4.5", "-2.7", "-1.8" in turn against a dashed -1.7; a note "shortest run, energy drifting"._

**S08 · WHY, AND WHAT TO ASK**
The reason is that the law holds only between the biggest swirls and the smallest. I measured that ratio: thirteen, twenty-one, twenty-nine. A clean line needs far more, so my grids have hardly any middle. A straight line is a claim about a range, so when you meet a power law, ask over what range it holds. That is my solver and three Reynolds numbers, not real flows. The long film, How Wide Is a Straight Line, builds the solver and shows every window.

_On screen, headline "How wide is the range?". Three bars from the biggest swirl to the smallest, lengths 13, 21, 29 with the middle shaded empty; then a card "Ask: over what range does the line hold?"; last, the title "How Wide Is a Straight Line?" and the long film's name, then the first frame again to loop._
