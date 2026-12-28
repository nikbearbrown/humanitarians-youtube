# Every Group Improved. The Total Got Worse.

## Every group improved.

Every team improved. Every success rate went up. So why did the overall result collapse? In this synthetic example, easy cases improve, hard cases improve, and the total falls sharply. This is Liam, narrating for Deepa at Humanitarians AI. We will follow the counts, not just the arrows, to see how Simpson's paradox reverses the story.

## Start with the counts.

The previous period has ninety easy cases and ten hard cases. Eighty-one easy cases succeed, giving ninety percent. One hard case succeeds, giving ten percent. Add the successes: eighty-one plus one equals eighty-two. Divide by all one hundred cases. The overall success rate is eighty-two percent. These are invented teaching data, not measured performance from a real organization.

## Both groups get better.

Now consider the current period. Nineteen of twenty easy cases succeed: ninety-five percent. Sixteen of eighty hard cases succeed: twenty percent. Easy cases improve by five percentage points. Hard cases improve by ten. Both comparisons are correct within their groups. Notice, though, that the denominators changed. We now have many fewer easy cases and many more hard ones.

## The total reverses.

Combine the current successes: nineteen plus sixteen equals thirty-five. There are still one hundred cases, so the overall rate is thirty-five percent. The total fell from eighty-two to thirty-five percent even though both groups improved. This is an aggregate reversal. Nothing was secretly subtracted. The combined rate answers a different question because the mix of cases is different.

## Watch the mix change.

Watch the same one hundred case markers change composition. Previously, ninety were easy and ten were hard. Now, twenty are easy and eighty are hard. The lower-success group makes up much more of the current workload. These markers illustrate changing group counts, not individual people being followed over time. The case mix gives each group its weight in the overall rate.

## Rates multiplied by weights.

Here is the arithmetic. Previously, point nine times point nine, plus point one times point one, equals point eight two. Currently, point two times point nine five, plus point eight times point two, equals point three five. In each product, the first factor is the share of cases. The second is that group's success rate. Our Python script verifies both weighted averages exactly.

## Ask which question matters.

A responsible dashboard should show subgroup rates, counts, and the overall result together. If the question concerns success among all current cases, thirty-five percent is correct. If the question concerns within-group change, both groups improved. Neither view alone establishes why performance changed. An AI assistant summarizing only the total could miss this distinction, so ask it to inspect the denominators and case mix.

## Read rates and weights.

Simpson's paradox shows how a pattern within groups can disappear or reverse when observations are combined. Grouping is useful, but it does not automatically establish causation or tell us which adjustment is appropriate. Keep the context, counts, and assumptions visible. Both group rates improved; the overall rate fell because composition changed. The total wasn't lying. It was answering a different question.
