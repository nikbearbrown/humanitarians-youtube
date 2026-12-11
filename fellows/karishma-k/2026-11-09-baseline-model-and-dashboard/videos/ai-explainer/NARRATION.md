# Narration — Precision vs. Recall: Why Both Matter in Risk Detection

## B00 — OPEN

Imagine a system that flags suspicious accounts. It catches almost every risky case—but also sends many genuine accounts for review. Is that a good model? Accuracy alone cannot answer that. We need precision and recall.

## B01 — THE FOUR OUTCOMES

Every binary classifier produces four kinds of outcomes: a suspicious case caught, a genuine case cleared, a genuine case falsely flagged, or a suspicious case missed. Precision and recall focus on different parts of this table.

## B02 — PRECISION

Precision asks: of everything the model flagged as suspicious, how many flags were supported by the labels? High precision means reviewers spend less time investigating false alarms.

## B03 — RECALL

Recall asks: of all suspicious cases in the labeled test set, how many did the model catch? High recall means fewer suspicious examples slipped through undetected.

## B04 — THE TRADEOFF

Changing the decision threshold often moves these metrics in opposite directions. A lower threshold can catch more cases and raise recall, but may create more false alarms and reduce precision. A higher threshold can do the reverse.

## B05 — A REAL OFFLINE EXAMPLE

In our current offline benchmark, logistic regression reached zero point eight six five suspicious-class precision and zero point nine recall. Random forest reached zero point nine three three precision and zero point eight four recall.

## B06 — HOW TO CHOOSE

If missing a suspicious case is especially costly, recall may deserve more weight. If every flag triggers expensive human investigation, precision may matter more. The right balance comes from the real review workflow—not from choosing the largest number.

## B07 — F1 AND ROC AUC

F1 combines precision and recall into one summary, while ROC AUC measures ranking performance across thresholds. Both are useful comparisons, but neither removes the need to inspect confusion matrices and class-specific errors.

## B08 — VALIDATION BOUNDARY

Strong offline metrics do not guarantee real-world performance. New platforms, changing behavior, duplicate records, biased labels, or data from the same source can make a benchmark look stronger than deployment reality.

## B09 — CLOSE

So when someone says a risk model performs well, ask two questions: how many flags are right, and how many risky cases were caught? That is precision and recall. I’m Karishma, with Humanitarians AI.
