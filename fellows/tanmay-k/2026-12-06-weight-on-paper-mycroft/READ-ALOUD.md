# READ-ALOUD: Gate P sheet (work video, long film)
*Weight on Paper* (working title) · structure: TEN STRIPS, one per input, lit one at a time · voice `am_onyx`
**Draft 3: B05 only changed (marked CHANGED, to lift the friction score).** Draft 2 is signed and kept as READ-ALOUD-draft2-signed.md. (Draft 2 was draft 1 with the PROOF stage-1 fixes.) Beats marked **CHANGED** need a fresh read; the others are unchanged except for beat numbers (draft 1's B02 is merged into B01, so draft 1's B03 to B12 are now B02 to B11). Reply **"Gate P PASS"** or list the beats that tripped you. No audio is generated before that.

## Say-it-right checklist (to confirm by ear)
| Word | Should sound like | Where |
|---|---|---|
| Mycroft | MY-croft (respelled "My-croft" in the script; captions keep "Mycroft") | B01 |
| Tanmay Kulkarni | TAN-may Cool-car-knee (the respelling Tanmay uses) | B01, B11 |
| price-to-earnings, debt-to-equity | spoken in full, never "P-E" or "D-E" | B04, B05, B08 |
| years and figures | every figure in words ("two point eight two"); no years appear | all |

## Where to listen hardest
- **B00**: three plain statements, then one question. Let "did not move" be the same flat line each time; the third is shorter.
- **B03**: the turn of the ramp into the flat line. "And then it stops." is quiet, not dramatic. **CHANGED** last line.
- **B05**: **CHANGED AGAIN.** "A fifth" against "nineteen" is the beat. Then a real question, "So why would a fifth of a score move the answer so rarely? Look at the three cuts on the ruler.", and a held 2.4 s pause (a real pause, with "why?" and the ruler on screen); only then the plain mechanism. Light, not a quiz.
- **B07**: **CHANGED.** The sorting rule is said once, evenly, as the film's own wording.
- **B08**: our own line, measured. Light and plain, a little amused, no apology and no flourish. **CHANGED** ("the four numbers that can", "I think").

## The script

### [0:00] B00 · COLD OPEN, the name does nothing
_Tone: curious, matter of fact; three flat statements, then the question_

I swapped in a different company name for a program that scores stocks. The answer did not move. I changed the price from one dollar to five thousand. The answer did not move. I changed the market value, the same. So I started to wonder: of the ten things I can tell this program, which ones does it actually listen to?

_On screen: ten empty horizontal strips, labelled company, ticker, growth, sentiment, risk appetite, horizon, price, P/E, debt/equity, market value. The "company" strip fills with a flat line, then "price", then "market value". Label: "Sample run · invented company"._

> ☐ reads cleanly   ☐ note: ______________________

### [0:20] B01 · WHAT THIS IS  ← CHANGED (draft 1's B01 and B02 merged)
_Tone: friendly, plain; a contribution, not a boast; the audit numbers steady, the pivot light_

Hi, this is Tanmay Kulkarni, in for Humanitarians AI. This week I added to My-croft, which pairs a book with a repository you can run, full of finance recipes. The recipe is the What-If Simulation Agent. You give it a company's growth, sentiment and a few more numbers, and it gives back a score out of five and a recommendation. Every company you will see is made up, and nothing here is investment advice. My first change, now merged, finished three steps and added an audit. It made one hundred and seventy comparisons: one hundred and thirteen agree, none differ, and the other fifty-seven are comparisons nobody ran, because those steps have no output for those sets. So the program does what the workflow says. That is not the same as knowing what the answer depends on. My second change, also merged, measures that.

_On screen: the Mycroft README line quoted with its source; the recipe name; two change labels, "change merged · nikbearbrown/mycroft #101" and "#102 · merged"; the audit summary table, five rows, with 170, 113, 0, 57 highlighted. Evidence panel: `data/verified/what-if-simulation-agent/run-audit-summary.md`. A line: "Every company and number in this video is invented. Not investment advice."_

> ☐ reads cleanly   ☐ note: ______________________

### [1:00] B02 · THE METHOD  ← CHANGED
_Tone: brisk, clear; the "can mislead" sentence is the honest turn_

The method is small. Start from a middle request. Change one input at a time, across the whole range the program accepts, not only the values I would think of. Count how many different answers come out. One middle request can mislead, because an input can sit still there and move the answer somewhere else. So I repeated it from three hundred random requests. Ten inputs, so ten strips.

_On screen: ten strips; on each, a moving marker, no request card. Caption: "one input at a time · whole accepted range · 300 random requests". Evidence panel: `data/verified/what-if-simulation-agent/sensitivity/input-sensitivity.md` (sections A and C)._

> ☐ reads cleanly   ☐ note: ______________________

### [1:25] B03 · GROWTH, A RAMP THAT STOPS  ← CHANGED (last line)
_Tone: interested; the flat part said plainly, not as a gotcha_

Growth first. I swept it from minus one hundred percent up to two thousand percent. Over two thousand values, three different recommendations, and a hundred and fifty-three different scores. It climbs. And then it stops. At growth of one hundred percent: four point one one, buy, ninety-one percent. At five hundred percent, the same. At two thousand percent, the same. Past a doubling, growth alone no longer changes the answer.

_On screen: the growth strip drawn as a ramp that goes flat at 1.0; three marker points at 1.0, 5.0 and 20.0 all reading "4.11 · BUY · 91%", held. Evidence panel: `input-sensitivity.md`, sections A and B (growth). Label: "Invented · other inputs at the middle request"._

> ☐ reads cleanly   ☐ note: ______________________

### [1:53] B04 · PRICE-TO-EARNINGS, ONE STEP
_Tone: even; the two numbers close together are the point_

Price-to-earnings, from zero to two thousand. Two answers in total. One step, at forty. At forty: hold, two point eight two. At forty point oh one: sell, two point four. Flat on both sides of it. Forty is a limit one of the simulators carries for a balanced investor, and the answer follows it exactly.

_On screen: the P/E strip drawn as a single step at 40, flat on both sides; two markers "40 · HOLD · 2.82" and "40.01 · SELL · 2.40", held. Evidence panel: `input-sensitivity.md`, section B (P/E); the limit `pe_max: 40` in `scripts/tools/what-if-simulation-agent-run-approved-tools.py`._

> ☐ reads cleanly   ☐ note: ______________________

### [2:13] B05 · DEBT-TO-EQUITY, A FIFTH ON PAPER  ← CHANGED AGAIN (draft 3: the viewer is asked, then answered)
_Tone: plain; say both numbers evenly; the "why" is a real question, said lightly, then a held pause of 2.4 s with the two numbers and the ruler on screen; then the mechanism calmly. No correction in the voice._

Debt-to-equity is the interesting one. In one of the simulators it is one of four criteria, worth a fifth of that simulator's fit score. That is the weight on paper. Now a different measure: how often it changed the final recommendation, over three hundred random requests. Nineteen. Growth changed it in all three hundred. So why would a fifth of a score move the answer so rarely? Look at the three cuts on the ruler. [hold 2.4 s] The fit score only changes band at fixed cuts, so a criterion worth a fifth changes the band only when the other three sit just short of one. A weight says how much a criterion counts when it counts. It does not say how often it counts.

_On screen: the debt-to-equity strip, mostly flat; two figures side by side, "0.20 of one simulator's fit score" and "19 of 300 requests"; at "So why" a large "why?" appears between them and the band ruler comes up at "Look at the three cuts", both held through the 2.4 s pause; the growth strip beside it labelled "300 of 300"; a small band ruler with cuts at 0.30, 0.55, 0.80. Evidence panel: `input-sensitivity.md`, sections C and E; the criterion weights in `scripts/tools/what-if-simulation-agent-run-approved-tools.py`._

> ☐ reads cleanly   ☐ note: ______________________

### [2:50] B06 · THE FIVE THE VERDICT NEVER MOVED WITH  ← CHANGED (opening line)
_Tone: matter of fact, slightly warm; they are not useless_

Now back to the strips from the start. Company, ticker, price and market value turn up in the code that reads the request, builds the briefing for the AI, saves the record and answers the caller. They do not turn up in any of the three simulators, or in the score. Zero of three hundred. The horizon is the fifth: it only scales the return estimates, never the verdict. They are not useless. They go into the briefing and the record. In sample mode nothing calls the AI, so what the briefing does with them is outside what I measured.

_On screen: the five flat strips lit together; a small code-map of the workflow's nodes with the four fields traced only to "read request", "briefing", "record", "answer". Evidence panel: `input-sensitivity.md`, sections C and D. Label: "Zero of 300"._

> ☐ reads cleanly   ☐ note: ______________________

### [3:20] B07 · ALL TEN STRIPS  ← CHANGED
_Tone: gathering up; the rule said once, evenly, as the film's own wording_

Here are all ten together. Growth moves the recommendation in all three hundred. Sentiment, two hundred and sixty. Price-to-earnings, one hundred and thirty. Risk appetite, a hundred and twenty-one. Debt-to-equity, nineteen. And the other five, none. I sort them three ways, in my own words. A dial gives ten or more different scores. A step gives fewer. Never means not once in three hundred.

_On screen: the ten strips side by side with their counts; the three groups appear with their rule, "dial: 10 or more scores · step: fewer · never: 0 of 300" and the caption "my grouping": dials (growth, sentiment), steps (P/E, risk appetite, debt-to-equity), never (five fields). Evidence panel: `input-sensitivity.md`, sections A and C ("the grouping is ours")._

> ☐ reads cleanly   ☐ note: ______________________

### [3:48] B08 · MY OWN LINE, MEASURED  ← CHANGED
_Tone: light and plain, a little amused; the measuring working, no apology_

Then I turned the map on my own work. In step four I wrote a check: if five or more of the ten fields are left out and supplied by the workflow, raise a flag. I labelled that line my judgment. The map shows what it does. A request that leaves out company, ticker, horizon, price and market value is flagged high, and not one of those five can move the verdict. A request that leaves out growth, sentiment, price-to-earnings and debt-to-equity, the four numbers that can, counts four, and raises nothing. Step four counts fields. I think it should weigh them. That is a follow-up, not something I have changed. This is what measuring is for.

_On screen: two requests side by side, each with the ten fields; the first has the five flat fields as chips and a red "flagged · high" tag; the second has the four number fields as chips and "4 of 10 · no flag". Evidence panel: `scripts/gigo/what-if-simulation-agent-transform-quality-check.py` (`DEFAULT_LINE = 5`) and `input-sensitivity.md`, section F._

> ☐ reads cleanly   ☐ note: ______________________

### [4:22] B09 · WHAT THIS IS NOT
_Tone: plain and honest, no flourish_

What this is not. Every request is invented. This is sample mode: nothing left this machine. The rules are the workflow's own, and I did not judge whether they suit investing. The three hundred requests are ones I chose ranges for, and I changed one input at a time, never two together. It is one recipe. No gate was cleared, and I did not edit the recipe.

_On screen: six short lines, one at a time; `mode: sample` and `live_calls: false` from the run envelope in the repository. Evidence panel: the "What this does not cover" list in `input-sensitivity.md`._

> ☐ reads cleanly   ☐ note: ______________________

### [4:42] B10 · YOUR TURN
_Tone: a real question, unhurried_

Take any score you rely on. Draw its ten strips. Change one input at a time across everything it accepts. Count the answers. Sort the inputs into dials, steps and never. Then read what the documentation says each one is worth. The gap between the two is what you came for. So which of your inputs has never once moved the answer?

_On screen: an empty set of strips with the viewer's labels blank; the three words "dial · step · never"._

> ☐ reads cleanly   ☐ note: ______________________

### [5:02] B11 · OUTRO
_Tone: warm, brief_

Tanmay Kulkarni, in for Humanitarians AI, signing off.

_On screen: title outro._

> ☐ reads cleanly   ☐ note: ______________________
