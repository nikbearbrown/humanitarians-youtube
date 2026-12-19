# Narration — Why a Good Model Can Still Use the Wrong Threshold

## B00 — OPEN
A model can rank examples very well and still make poor yes-or-no decisions. The reason is often not the model itself, but the threshold used to turn a score into an action.

## B01 — SCORE VERSUS DECISION
Imagine a model returns a risk score from zero to one. The score describes relative confidence. A threshold—such as zero point five—creates the decision rule: scores above it are flagged, and scores below it are not.

## B02 — WHY ZERO POINT FIVE IS NOT UNIVERSAL
Zero point five may look neutral, but it is not automatically correct. Different datasets can shift the score distribution, and different users can place very different costs on a missed case versus an unnecessary review.

## B03 — PRECISION AND RECALL
Raise the threshold and the model usually flags fewer cases. Precision may improve, but recall can fall. Lower the threshold and the model catches more potential cases, but it may also send more genuine accounts to review.

## B04 — A VERISCOPE EXAMPLE
In VeriScope’s external benchmark test, the model’s ranking remained strong, but the default cutoff was too cautious. Its fake-account precision was about ninety-nine point nine percent, while recall was only thirty-four point eight percent.

## B05 — HOW CALIBRATION WORKS
Threshold calibration compares several cutoffs on representative labeled data. The team then selects an operating point based on the real goal—such as prioritizing recall for screening or precision when reviews are expensive.

## B06 — HUMAN POLICY, NOT JUST MATH
This is not only a technical choice. The threshold encodes a review policy. It should be documented, tested across relevant groups and edge cases, monitored for drift, and revisited when the data or consequences change.

## B07 — CLOSE
So a strong AUC does not guarantee a useful decision rule. Scores rank risk; thresholds turn that ranking into action. Choosing that action responsibly requires evidence, context, and human judgment. I’m Karishma, with Humanitarians AI.
