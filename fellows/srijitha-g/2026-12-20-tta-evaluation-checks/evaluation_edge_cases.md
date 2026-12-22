# Evaluation metric edge-case test

I used synthetic masks, not patient data, to check how the evaluation metrics behave before using them on held-out patients.

| Case | Mean Dice | Mean HD95 | Volume difference (%) | Left/right accuracy |
|---|---:|---:|---:|---:|
| Perfect prediction | 1.000 | 0.000 | 0.000 | 1.000 |
| Prediction shifted by 1 voxel | 0.750 | 1.000 | 0.000 | 1.000 |
| Empty prediction | 0.000 | undefined | 100.000 | 0.000 |
| Empty reference and prediction | 1.000 | 0.000 | 0.000 | undefined |
| Left and right labels swapped | 0.000 | 12.000 | 0.000 | 0.000 |

The perfect prediction gave Dice 1.000 and HD95 0.000. A one-voxel shift reduced Dice and increased HD95. An empty prediction gave Dice 0.000, and HD95 was undefined because there was no predicted boundary to measure. When both masks were empty, Dice was recorded as 1.000 by convention and HD95 as 0.000. Swapping left and right labels gave Dice 0.000 and left/right accuracy 0.000, even though the total volume was unchanged. This shows that volume alone cannot detect a left/right error, so left/right accuracy must be reported separately in the held-out evaluation.
