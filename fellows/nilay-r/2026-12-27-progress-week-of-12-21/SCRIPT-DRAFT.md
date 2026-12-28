# Script: progress update, week of 2026-12-21

Approved for recording by Nilay on 2026-12-27, subject to a fact review. The review changed B02, B03 and B04 (see FACTCHECK.md).

## B00 cold open
On screen: Progress update: week of Dec 21\nNilay R. · Humanitarians AI
Narration: Hi, I am Nilay and this video is about this week's progress: whether the scoring rule matters, and getting my label audit ready.

## B01 the question
On screen: Hallucination, or fine?
Narration: Benchmarks disagree about sentences that are true but not in the source. RAGTruth counts them as hallucinations. Others count them as fine. So does that choice change how hallucination checkers score?

## B02 result
On screen: The rule barely matters
Narration: On the training data, changing the rule moved each checker's score by at most 0.036. For question answering, shown here, the ranking of the checkers stayed the same.

## B03 the real gap
On screen: Checkers barely tell them apart
Narration: The bigger point is that none of the four checkers clearly separates these flagged sentences from other unsupported ones. They score between 0.56 and 0.66, where 0.5 is a coin flip.

## B04 the audit
On screen: 101 labels, checked by hand
Narration: So the next question is whether the labels are even right. There are 101 of them in the test set. The rules for judging them were fixed before any of them was judged.

## B05 next
On screen: Next: the ten-span pilot
Narration: AI-assisted predictions are committed too. Next I run a timed pilot of ten, then audit the rest. It was Christmas week, so progress was slower. Thanks for watching.
