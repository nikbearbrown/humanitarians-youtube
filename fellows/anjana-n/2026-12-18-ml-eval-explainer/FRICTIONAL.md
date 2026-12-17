# Friction Log: How to Actually Evaluate a Model

**Week:** Week 25, December 13 – 19, 2026

## 1. Date and focus
A video on model evaluation:
- why accuracy can mislead
- precision and recall
- the confusion matrix
- calibration
- train/test splits

## 2. What was tried, and what was expected
- **Accuracy:** 99% accuracy can still miss every rare case.
- **Precision and recall:** raising one usually lowers the other.
- **Confusion matrix:** precision is read from one row and recall from one column.
- **Calibration:** a model that says 80% may only be right 60% of the time.
- **Splits:** a random split can leak future data into training.

## 3. Where things got stuck, and what was done next
- **A useful side result:** that same dataset scores 88% accuracy while still missing cases that mattered.
- **Calculated:** some numbers on screen is calculated using examples.

## 4. What Claude contributed, and what was kept or changed
- **Original work:** concept, brief and main narration.
- **Claude:**
  - assembled the video using the video generation tool created by Humanitarians AI
  - wrote the opening, summary, viewer prompt and outro
- **Accepted:** one shared dataset across scenes, and the calculated examples.
- **Kept as written:** all narration.

## 5. What is understood now, and what is still open
**Understood:**
- The concepts: the accuracy, precision, recall, the confusion matrix, calibration curves, and time-aware vs. random vs. stratified splits.
- High accuracy can hide a model that misses the cases that matter.

**Open:**
- None