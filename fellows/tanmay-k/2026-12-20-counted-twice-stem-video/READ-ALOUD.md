# READ-ALOUD: Counted Twice (Week 36 topic video, long film, 16:9), v2 SIGNED 2026-12-24 (Tanmay, "Gate P pass") (PROOF punch list applied); **v2.2: B07 gains a pause-and-guess line (added 2026-12-24 on Tanmay's "Fix both"; re-read pending). v2.1: one line changed after the audio check (B06: "forty-two percent", "forty percent"), re-read and accepted 2026-12-24 ("Audio fine")**

Narration draft for Gate P. Numbers in words; no years appear. Every figure comes from our own script (`experiment/measure.py`; results and checks in `MEASUREMENTS.md`) or from a source in `FACTCHECK.md` (rows marked VERIFY are not yet checked against the primary source; none is quoted here). Pace: last week's long film measured 3.4 words a second; the word count and estimate are at the foot of this file. v2 changes (from `PROOF-REVIEW-READ-ALOUD.md`): framework stated in B01; correlation defined in B03 and "in my made-up cases" added; the effect named omitted-variable bias in B05; a new measured edge case B05B (negative correlation); spoken figures trimmed in B04 and B06; the Claude pointer replaced by a three-question scaffold in B10. Title: Counted Twice (confirmed final 2026-12-24). Voice: `am_onyx` (the Week 35 topic voice), to be confirmed. Structure: ONE CORRECTION THAT GROWS (one cause, then a second that travels with it, then a third, then the dial), ending on the fix.

Risk notes held in view (Tanmay): **channel safety**, nothing here comes from any other video, only our own simulation and cited textbooks; **model scope**, every claim is about a model whose causes and correlations I chose, never about a real forecaster, firm or deal; the "deal" is a made-up running example and nothing here is advice; claim 10 in FACTCHECK (the wrong answer gets more certain with more data) is said as measured, not as "steadier".

## Say-it-right checklist (to confirm by ear)
| Word | Should sound like | Where |
|---|---|---|
| Tanmay Kulkarni | TAN-may Cool-car-knee (respelled in the audio script) | B01, B10 |
| haircut | HAIR-cut (a cut taken off an estimate) | B00 onward |
| correlation | cor-reh-LAY-shun | B03 onward |
| figures | every figure in words, "point four one", "ninety-seven"; no years | all |

## Where to listen hardest
- **B00**: the two percentages land flat, side by side. Do not oversell the cold open.
- **B03**: the single sentence "the gap holds both causes" is the idea of the film; do not hurry it.
- **B05**: the rule is said once, in plain words, then proved by the dial.
- **B07**: "more data, more certainty in the wrong answer" is a measured result, said calmly.

## The script

**B00 · A FAIR DEAL, REJECTED** (~20 s) — curious, flat

I built a pretend deal worth ten percent more than its price, so a good rule should say yes. Then I corrected its estimate with three haircuts, one for each reason estimates run high, and each one measured honestly from past cases. The rule accepted forty-two percent of deals like it. The right correction accepts ninety-seven. This film is about how I counted the same thing more than once.

_On screen: a single price tag with a value bar above it ten percent taller; three small haircut chips slide down onto the bar; the bar sinks below the price. Labels: "Simulated deal", "accepted: 42%", "right correction: 97%"._

> ☐ reads cleanly   ☐ note: ______________________

**B01 · WHAT THIS IS** (~40 s) — friendly, plain

I'm Tanmay Kulkarni, in for Humanitarians AI. This week's topic starts from a short film about correcting a forecast for several biases, one after another. That left me with a plain question: can you add the corrections up? Everything here is a small simulation I wrote myself. The deal, the reasons and the numbers are invented, and nothing here is advice about any real deal or forecast. Here is the idea I will test: a haircut learned from past cases is only right if the other reasons are equal in the cases with it and the cases without it.

_On screen: a list of three corrections with a plus sign between them and a question mark over the sum. Then the framework card, held while the last sentence is spoken: "A haircut = the gap between cases with a reason and cases without it. Right only if the other reasons are equal in both groups." Label: "Everything here is simulated. Not advice."_

> ☐ reads cleanly   ☐ note: ______________________

**B02 · ONE CAUSE, ONE HONEST HAIRCUT** (~32 s) — hands-on

Start with one reason estimates run high. Say a team is overconfident, and that pushes the estimate up by about a tenth. You learn that from past cases: compare the estimates where the reason was present with the ones where it was absent, and the gap is your haircut. Here the gap comes out at a tenth, right on average. One reason, one haircut, no trouble.

_On screen: two columns of dots, "reason present" and "reason absent"; a gap between their averages drawn as a bracket; label "haircut: about one tenth". A three-line snippet beside it, held two seconds: `with = mean(estimate where reason present)`, `without = mean(estimate where reason absent)`, `haircut = with - without`. The deal margin is drawn in one colour and each reason's effect in another, so the two tenths cannot be confused._

> ☐ reads cleanly   ☐ note: ______________________

**B03 · A SECOND CAUSE THAT TRAVELS WITH IT** (~42 s) — slow, plain

Now add a second reason, again worth about a tenth. In my made-up cases, the overconfident teams also plan too tightly, so the two reasons travel together. Correlation measures that: zero is not at all, and one is always together. I measure the first haircut the same way. But the cases with the first reason now also have the second, so the gap holds both: it reads as a tenth, and it is really more. The haircut was honest, and it still counted the other reason.

_On screen: the same two columns, now with a second colour mixed into the "present" dots; the bracket grows beyond one tenth; label "the gap holds both"._

> ☐ reads cleanly   ☐ note: ______________________

**B04 · STACK THEM** (~38 s) — measured

So I measured all three haircuts the same way and added them up. Three reasons, a tenth each, so the true correction is three tenths. With the reasons unrelated, the haircuts added up to three tenths, right on the money. At a correlation of point four one, about point five five. At point seven one, about point seven three.

_On screen: a bar for the true correction (point three); stacked-haircut bars at correlation zero, point one nine, point four one, point seven one grow past it, held side by side for two seconds, each figure printed over its bar. Evidence panel: `MEASUREMENTS.md`, E3._

> ☐ reads cleanly   ☐ note: ______________________

**B05 · THE DIAL** (~52 s) — curious, then certain

Is there a rule behind that? Econometrics knows this effect as omitted-variable bias. What I wanted was to see how big it gets. For reasons that vary smoothly, I varied how strongly they move together, and the number of reasons from two to six. The haircuts come out at one, plus the correlation once for every other reason, times the true correction. Three reasons at a correlation of point six give two point two times too much. At point nine, two point eight.

_On screen: a dial from zero to point nine under a growing bar; a small table of the measured values: one, one point six, two point two, two point eight for three reasons; "six reasons, point nine: five point five"; a note, held: "big or small reasons: same factor; algebra agrees". Source line, held two seconds: "Omitted-variable bias: Wooldridge, Introductory Econometrics, 8th ed., section 3-3b". Evidence panel: `MEASUREMENTS.md`, E1 and E2._

> ☐ reads cleanly   ☐ note: ______________________

**B05B · THE RULE CAN BREAK** (~24 s) — curious, then plain

Here is a test the rule could fail. If the reasons pull against each other, the rule says the haircuts add up to too little. Three reasons at a correlation of minus point four: the stacked haircuts come to point zero six, a fifth of the true point three. And that is what I measured.

_On screen: the dial runs below zero; the stacked bar shrinks under the true bar; labels "minus point four: point zero six" and "true: point three". Evidence panel: `MEASUREMENTS.md`, E6._

> ☐ reads cleanly   ☐ note: ______________________

**B06 · BACK TO THE DEAL** (~30 s) — measured

Here is what that did to the pretend deals. With the reasons unrelated, stacking cost nothing: ninety-seven percent of good deals accepted, the same as with the true correction. At a correlation of point four one, forty-two percent. At point seven one, forty percent. Deals worth ten percent more than their price, turned away, because I took the same thing off more than once.

_On screen: the price tag and value bar from the cold open, now with the acceptance share printed for each correlation: ninety-seven, seventy-two, forty-two, forty (all four held, side by side, two seconds; only three are spoken); a small note: "not a hundred because outcomes are noisy". Evidence panel: `MEASUREMENTS.md`, E4._

> ☐ reads cleanly   ☐ note: ______________________

**B07 · THE FIX, AND A TRAP** (~44 s) — plain, then dry

The fix is to measure the reasons together, in one fit, instead of one at a time. Fitted together, the total comes out right at every correlation I tried: point three, right on average. Pause and guess: as I add past cases, does the stacked total move toward the truth? [hold 2.4 s] It does not, and I did not expect that. For smoothly varying reasons at a correlation of point nine, the stacked total sits at point eight four, against a truth of point three, whether I use thirty past cases or three thousand. With more data its spread shrinks, from about three hundredths to three thousandths. More data, more certainty in the wrong answer.

_On screen: a bar for the true total (three tenths); a second bar for the joint fit sitting on it; a "Your guess" panel with three options while the question and the 2.4 s pause play (it fades out at the answer); a third bar for the stacked total at point eight four with a shrinking error band as the case count goes from thirty to three thousand. Evidence panel: `MEASUREMENTS.md`, E5._

> ☐ reads cleanly   ☐ note: ______________________

**B08 · REPORT THE TOTAL, NOT THE SPLIT** (~38 s) — measured

One more thing the joint fit shows. When the reasons travel together, it cannot tell them apart very well. At thirty past cases and a correlation of point nine, one reason's share wobbles from sample to sample about two point eight times as much as the total does. The split is soft. The total is firm. So report the total correction with its range, not a tidy list of haircuts.

_On screen: three wobbling share bars next to one steady total bar; label "the split wobbles; the total holds". Evidence panel: `MEASUREMENTS.md`, E5._

> ☐ reads cleanly   ☐ note: ______________________

**B09 · WHAT THIS DOES AND DOES NOT SAY** (~28 s) — measured, calm

All of this lives inside a model. The reasons add, the correlations are ones I chose, and the noise is made up. It says that if haircuts are measured one reason at a time from past cases, and the reasons move together, then adding them up counts things more than once. It does not say that any real forecaster does that, or how related real reasons are. And it says nothing about any real deal.

_On screen: a plain card: "In this model: ... Not shown: real forecasters, real causes, real deals."_

> ☐ reads cleanly   ☐ note: ______________________

**B10 · YOUR TURN** (~36 s) — handed over

Take any list of adjustments, haircuts or discounts you have been handed, and ask three things of each one. Which past cases was it measured from? Were the other reasons equal in the cases with it and without it? And do any two of them come from the same cases? Call each one independent, overlapping, or can't tell. You can paste the list to Claude with those three questions. The answer you want names the cases and says which ones overlap; "each one has a study behind it" is not that. That's all for this week. I'm Tanmay Kulkarni, for Humanitarians AI.

_On screen: the three questions as a card, then a two-line good-versus-bad example: "Good: names the cases, says which two overlap. Bad: \"each one has a study behind it\"." Closing card: "Counted Twice · Humanitarians AI"._

> ☐ reads cleanly   ☐ note: ______________________

---
Word count (spoken lines only): 926; at 3.4 words a second about 4:32. Week 35's long film was 3:54; v1 of this one was 4:22.
