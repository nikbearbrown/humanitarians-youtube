# Narration — Why Accuracy Can Mislead on Imbalanced Data

## B00 — OPEN

Imagine a classifier that scores almost eighty-three percent accuracy while catching zero suspicious accounts. That sounds impossible, but it can happen when one class is much larger than the other.

## B01 — THE DATA SPLIT

Our current benchmark table has one thousand one hundred sixty-five rows: nine hundred sixty-five labeled genuine and two hundred labeled suspicious or fake. The genuine class makes up about eighty-two point eight percent of the data.

## B02 — THE USELESS BASELINE

A classifier that predicts every account as genuine would therefore be correct on nine hundred sixty-five rows. Its accuracy would be about eighty-two point eight percent—but it would miss all two hundred suspicious-labeled examples.

## B03 — RECALL

Recall asks: of the suspicious examples in the benchmark, how many did the model catch? For the always-genuine baseline, suspicious-class recall is zero. This exposes the failure that overall accuracy hides.

## B04 — PRECISION

Precision asks: of the accounts the model flagged as suspicious, how many carried that benchmark label? High precision reduces unsupported accusations, but a model can achieve it by flagging very few cases and missing many others.

## B05 — FALSE POSITIVES

False-positive rate focuses on genuine-labeled accounts incorrectly flagged as suspicious. In an authenticity tool, that error matters because normal behavior can resemble suspicious patterns. The cost is not just mathematical; it affects how people are reviewed.

## B06 — F1 AND THE CONFUSION MATRIX

F1 combines precision and recall into one summary, while the confusion matrix keeps all four outcomes visible: genuine correctly cleared, suspicious correctly flagged, suspicious missed, and genuine incorrectly flagged.

## B07 — TEST THE RIGHT WAY

The evaluation split should preserve class proportions, prevent duplicate leakage, and remain separate from training. Metrics should be reported by class, alongside uncertainty and the limitations of the benchmark labels.

## B08 — YOUR TURN

Try this before training any classifier: calculate the majority-class accuracy, then ask what recall that baseline achieves for the smaller class. If the accuracy looks good but the smaller-class recall is zero, accuracy is not telling the useful story.

## B09 — CLOSE

On imbalanced data, a high score can hide a failed task. Measure the errors that matter. I’m Karishma, with Humanitarians AI.
