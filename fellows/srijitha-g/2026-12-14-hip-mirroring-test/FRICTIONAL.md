# Frictional log — Dec 13, 2026

## Left/right hip mirroring test

What I tried:
- I ran `check_hip_mirroring.py`.
- I checked the original synthetic mask, a flip without swapping the left/right labels, and a flip with the labels swapped.

What worked:
- The script ran and printed the centroid values.
- Original: right centroid x 3.5, left centroid x 15.5, sides correct.
- Flip without label swap: right centroid x 15.5, left centroid x 3.5, sides not correct.
- Flip with label swap: right centroid x 3.5, left centroid x 15.5, sides correct.
- The script also wrote `hip_mirroring_test.md` and `hip_mirroring_test.csv`.

What I learned:
- Flipping the positions is not enough for left/right structures. The left and right label numbers also need to be swapped.
- This was only a synthetic test, not patient data.
