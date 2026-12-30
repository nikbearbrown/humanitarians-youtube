# READ-ALOUD: The Day Moves the Line (Week 36 work video, long film, 16:9), v1.2 SIGNED 2026-12-24 (Tanmay, "Gate P pass"); **v1.2: W08 gains a two-sentence test of the rule on other prices (added 2026-12-24 at the final PROOF review for the falsifiability criterion; re-read and approved 2026-12-24, "Approve both")**

Narration for Gate P. Numbers in words; no years. Every figure is from the measured sweep or the merged files of pull request one hundred twenty-three (see `FACTCHECK.md`). Angle A approved 2026-12-24 (`ANGLE.md`). Title: The Day Moves the Line (to confirm). Voice: `am_onyx`, to confirm. Structure (its own): ONE POSITION, ONE LINE: the line retreats as the day's move grows, flips the verdict, reads the same on the other side, then the check is handed over.

Risk notes held in view: say what the work gives before anything else; humble first-person register; the film says what the code does at a stated input and does not judge the design; invented data, not advice; nothing about anyone else's work; none of the audit's watch-words (see `ANGLE.md`).

## Say-it-right checklist (to confirm by ear)
| Word | Should sound like | Where |
|---|---|---|
| Tanmay Kulkarni | TAN-may Cool-car-knee (respelled in the audio script) | W01, W10 |
| Mycroft | My-croft | W01 |
| AMD | A-M-D, letters | W03 |
| stop-loss | stop-loss | W02 onward |
| figures | words: "one hundred ten dollars and forty cents", "five point six three"; no years | all |

## Where to listen hardest
- **W00**: the hook is an action and its result; do not oversell it.
- **W04**: the pause-and-guess hold is deliberate silence (about two and a half seconds).
- **W06**: the one-cent gap between the line and the price is the whole finding.

## The script

**W00 · THE SELL SIGNAL WENT AWAY** (~22 s), curious, flat

I made today's move bigger, and the sell signal went away. Same position, same price, same cost. The only thing I changed was how far the stock moved today. At a move of five, the rule says sell. At a move of five point six three, it says trim a quarter. This film is about why a bigger day gave a milder answer.

_On screen: one position card (AMD, sixty shares, cost one hundred twenty, price one hundred two). One field, "today's move", ticks from five to five point six three; the verdict band changes from SELL to TRIM 25%. Label: "Invented sample data."_

> ☐ reads cleanly   ☐ note: ______________________

**W01 · WHAT I ADDED THIS WEEK** (~42 s), friendly, plain

I'm Tanmay Kulkarni, in for Humanitarians AI. This week I added a recipe to the Mycroft repository: a risk-management agent that reads a portfolio and prices and recommends what to do with each position. The work is merged as pull request one hundred twenty-three. It is a hundred and thirty-six new files and no existing file changed. It has twelve sample sets, all six standard steps, a Python version of the workflow's three code nodes, and checks that the version matches the original on eight hundred twenty-four runs. All of it runs on invented sample data and makes no live call. The finding in this film came out of running that version.

_On screen: the pull request as four counters (136 files added, 12 sample sets, 6 steps, 824 runs matched), then the card "Invented sample data. Not investment advice."_

> ☐ reads cleanly   ☐ note: ______________________

**W02 · WHERE THE LINE COMES FROM** (~38 s), hands-on

Here is the rule, read straight from the code. The workflow measures how much the price moved today, divides by the price, and scales it up to a number it calls volatility. Then it builds a stop-loss line. Start from the cost you paid. Take off eight percent. Then widen that cut by the volatility. A bigger move today means a lower line. If the price is below the line, the answer is sell.

_On screen: three lines of the rule appear in order: "volatility = today's move / price, scaled up", "line = cost, less eight percent widened by volatility", "price below the line: SELL". The line is drawn on a price axis._

> ☐ reads cleanly   ☐ note: ______________________

**W03 · ONE POSITION, HELD FIXED** (~30 s), steady

I picked one row from the clean sample set: sixty shares of AMD, bought at one hundred twenty, now one hundred two. I kept all of that fixed. Only today's move will change. At a move of zero, the line sits at one hundred ten dollars and forty cents, well above the price of one hundred two. The rule says sell, with a risk score of one hundred five. At a move of two and a quarter, the line is a little lower, at one hundred seven. Still sell.

_On screen: the price axis with a marker at one hundred two, held; the stop-loss line at one hundred ten forty (move zero), then at one hundred seven (two and a quarter). Verdict band: SELL, score one hundred five._

> ☐ reads cleanly   ☐ note: ______________________

**W04 · PAUSE AND GUESS** (~12 s), plain, then a hold

Pause and guess: as I make today's move bigger, does the sell signal get stronger, stay put, or go away? [hold two and a half seconds] I expected it to get stronger. Let me show you.

_On screen: three labelled boxes, "stronger", "same", "gone", with a countdown ring while the hold plays; then the label "I expected: stronger"._

> ☐ reads cleanly   ☐ note: ______________________

**W05 · AT FIVE, STRONGER** (~22 s), plain

At a move of five, the line is lower, at one hundred two ninety-three, but still just above the price. The rule still says sell, and the risk score goes up to one hundred twenty-five. So far my guess is right: a bigger day, a louder signal. But look at how close the line is to the price now.

_On screen: the line slides down to one hundred two ninety-three, a hair above the marker. Score counter ticks to one hundred twenty-five. A zoom ring around the gap between the line and the price._

> ☐ reads cleanly   ☐ note: ______________________

**W06 · THE ONE-CENT CROSSING** (~34 s), measured, calm

Now I move it a little more. At five point six two, the line is at one hundred two dollars, level with the price to the cent, and the rule still says sell. At five point six three, the line is at one hundred one ninety-nine, one cent under the price. The price is no longer below the line. The verdict becomes trim a quarter, and the risk score drops from one hundred twenty-five to one hundred. A bigger day, a milder answer.

_On screen: the gap between the line and the price, magnified; at five point six two the two meet; at five point six three the line passes under the marker. The verdict band changes colour from SELL to TRIM 25%; the score counter falls from one hundred twenty-five to one hundred._

> ☐ reads cleanly   ☐ note: ______________________

**W07 · THE OTHER SIDE OF THE SAME LINE** (~24 s), plain

I also tried a fall of the same size. At minus five point six two, sell. At minus five point six three, trim a quarter. It is the same answer as for a rise, because the code only reads how big the move is, not which way it went. At a move of ten, the line is at ninety-five forty-six. At twenty, it is at eighty point five two, with a score of seventy-five.

_On screen: the move axis mirrored around zero; the verdict band is symmetric; two extra marks at ten and twenty show the line far below the price._

> ☐ reads cleanly   ☐ note: ______________________

**W08 · WHY THE LINE GETS OUT OF THE WAY** (~46 s), explaining

Here is the reason, step by step. To say sell, the rule needs the price to sit below the line. The line is the cost, less eight percent widened by volatility. With a cost of one hundred twenty and a price of one hundred two, the price is fifteen percent under the cost. So the line stays above the price only while the cut is under fifteen percent. That holds until volatility reaches eighty-seven and a half, which is a move of five point six two. The line is built from the very move it is judging, so past that point it retreats under the price. I also checked this rule on two other prices. At one hundred eight it predicts a flip at about one point seven, and the Python version flips at one point seven one. At ninety-six it predicts about nine point oh seven, and the Python version flips at nine point oh eight.

_On screen (W08 also shows, with the last sentences, a panel "tested on other prices": 108 predicts 1.70, flips at 1.71; 96 predicts 9.07, flips at 9.08): a worked line of arithmetic built step by step: "cut needed to stay above price: fifteen percent", "cut = eight percent widened by volatility", "volatility below eighty-seven and a half", "today's move below five point six two"; the crossing marked on the axis._

> ☐ reads cleanly   ☐ note: ______________________

**W09 · WHAT THIS DOES AND DOES NOT SAY** (~24 s), humble

Here is how far this goes. It is one rule, on one invented position, and a move of twenty on a price of one hundred two is a test input, not a forecast. A stop that widens with recent movement is a familiar idea. All I am saying is what this code does at these inputs. None of it is investment advice, and it says nothing about any real portfolio.

_On screen: three small cards: "one rule", "invented data", "not advice"._

> ☐ reads cleanly   ☐ note: ______________________

**W10 · YOUR CHECK** (~30 s), friendly, then closing

You can run this check on any rule that builds its threshold from the number it judges. Hold the case fixed. Move only that one input, a step at a time. And look for a place where a worse input gets a milder answer. A stop built from a recent range, a cut built from a spread, a cutoff built from a percentile, are all worth a look. I'm Tanmay Kulkarni, and this was The Day Moves the Line.

_On screen: the three-step check as three lines, then the title card; last frame returns to the opening position card, ready to loop to the hook._

> ☐ reads cleanly   ☐ note: ______________________

## Word count and estimate
See the foot of the file after the first audio pass (to be filled at the audio stage; Week 36's topic film measured about three point four words a second).
