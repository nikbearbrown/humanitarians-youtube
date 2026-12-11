# Narration — Cross-Validation vs External Validation: Why Both Matter

## B00 — OPEN
A model can score well in testing and still disappoint on new data. I’m Karishma, and in this Humanitarians AI explainer, we’ll separate two checks that answer different questions: cross-validation and external validation.

## B01 — ONE TEST SPLIT
A single train-test split gives one estimate of performance. But that estimate depends on which examples happened to land in the test set. A different split can make the same model look slightly better or worse.

## B02 — CROSS-VALIDATION
In five-fold cross-validation, the dataset is divided into five parts. The model trains on four parts and is evaluated on the fifth. This repeats five times so every part serves as validation data once.

## B03 — WHAT IT TELLS US
We then summarize the average and variation of metrics such as ROC-AUC, precision, recall, and F1. This gives a more stable view of performance within the available dataset and helps reveal whether one lucky split is driving the result.

## B04 — WHAT IT CANNOT TELL US
But cross-validation still reuses the same overall data source. The folds may share the same collection process, labeling rules, time period, and population. Strong cross-validation does not prove that the model will transfer to a different dataset.

## B05 — EXTERNAL VALIDATION
External validation keeps the trained model fixed and evaluates it on independently collected data. This tests a harder question: do the learned patterns still help when the source, population, or feature definitions change?

## B06 — RANKING VERSUS CUTOFFS
Different metrics can tell different stories. ROC-AUC measures how well scores rank positive examples above negative ones across many thresholds. Precision and recall describe decisions at one chosen cutoff.

## B07 — WHY BOTH CAN BE TRUE
So a model can have strong ROC-AUC but weak recall at the default threshold. It may order the examples reasonably well while the cutoff is poorly calibrated for the new dataset. Changing the threshold can improve recall, but usually changes precision too.

## B08 — GOOD PRACTICE
Use cross-validation to test internal stability. Use external validation to test transfer. Document feature mismatches, missing values, and population differences. Then select a threshold using representative labeled data and the real cost of false positives and false negatives.

## B09 — CLOSE
The lesson is simple: cross-validation asks whether the result is stable here. External validation asks whether it travels. A responsible model needs both questions. I’m Karishma, with Humanitarians AI.
