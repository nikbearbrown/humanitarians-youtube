# Frictional log — Dec 20, 2026

## Flip-TTA hip-label test and evaluation edge cases

What I tried:

- I ran `check_tta_hip_labels.py` to check left and right hip labels during flip test-time augmentation.
- I ran `check_evaluation_edge_cases.py` to check Dice, HD95, volume difference, and left/right accuracy on perfect, shifted, empty, and swapped synthetic masks.

What worked:

- No TTA kept the right centroid x at 3.5 and the left centroid x at 15.5, with Dice 1.000 for both labels.
- Flip TTA without label swap put the right centroid x at 15.5 and the left centroid x at 3.5, with Dice 0.000 for both labels.
- Flip TTA with label swap kept both sides correct, with Dice 1.000 for both labels.
- The perfect evaluation case gave Dice 1.000 and HD95 0.000.
- A one-voxel shift gave Dice 0.750 and HD95 1.000.
- An empty prediction gave Dice 0.000, and HD95 was undefined.
- Swapped left and right labels gave Dice 0.000, HD95 12.000, left/right accuracy 0.000, and volume difference 0.000%.

What I learned:

- Flipping a prediction back during TTA is not enough for left/right structures. The left and right label identities also need to be swapped.
- Volume difference alone cannot detect a left/right error because swapped labels can have the same total volume.
- Empty predictions need careful handling because HD95 is undefined when there is no predicted boundary.
- These were synthetic tests, not patient data.