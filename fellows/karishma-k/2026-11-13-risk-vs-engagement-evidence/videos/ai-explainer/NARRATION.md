# Narration — Data Leakage: When a Model Accidentally Sees the Answer

## B00 — OPEN
A machine-learning model can score brilliantly for the wrong reason. If information from the test set leaks into training, the evaluation stops measuring how well the model handles genuinely unseen data.

## B01 — THE PURPOSE OF A TEST SET
Training data teaches the model. Validation data helps tune choices. Test data should remain untouched until the end, when it provides an independent estimate of performance.

## B02 — DIRECT LEAKAGE
The clearest leakage happens when a target label, future information, or a feature derived from the answer is included among the model inputs. The model is effectively given part of the solution.

## B03 — DUPLICATE LEAKAGE
A subtler version happens when duplicate or nearly identical records appear in both training and test sets. The model may remember the example instead of learning a pattern that transfers.

## B04 — SHARED-SOURCE LEAKAGE
Even without exact duplicates, records from the same person, device, time window, or collection source can appear on both sides of a random split. That shared provenance can make the test set less independent than it looks.

## B05 — PREPROCESSING LEAKAGE
Leakage can also occur when scaling, imputation, feature selection, or data cleaning is fitted on the full dataset before the split. Information from the test distribution then influences training decisions.

## B06 — HOW TO PREVENT IT
Split first, group related records together, remove duplicates, and fit every learned preprocessing step only on the training data. Pipelines help apply the training transformation consistently without refitting on the test set.

## B07 — WHY EXTERNAL VALIDATION MATTERS
A separate dataset from a genuinely different source is a stronger test. It can reveal whether performance survives new collection methods, populations, time periods, and label practices.

## B08 — THE HUMAN CHECK
Code can detect exact duplicates and enforce split rules, but humans still need to document provenance and decide which records are meaningfully related. Leakage prevention is partly technical and partly research design.

## B09 — CLOSE
Before trusting an impressive metric, ask whether the test data was truly unseen. A clean split is not paperwork—it is what makes the result meaningful. I’m Karishma, with Humanitarians AI.
