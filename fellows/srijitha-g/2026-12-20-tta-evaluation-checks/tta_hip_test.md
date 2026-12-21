# Flip-TTA left/right hip-label test

I used a synthetic mask, not patient data, to check whether left and right hip-joint labels stay correct during flip test-time augmentation.

| Case | Right centroid x | Left centroid x | Right Dice | Left Dice | Sides correct |
|---|---:|---:|---:|---:|---|
| No TTA | 3.5 | 15.5 | 1.000 | 1.000 | true |
| Flip TTA without label swap | 15.5 | 3.5 | 0.000 | 0.000 | false |
| Flip TTA with label swap | 3.5 | 15.5 | 1.000 | 1.000 | true |

Flip TTA without swapping left and right identities put both labels on the wrong sides. Flip TTA with the identities swapped when flipping back kept both labels correct. This shows that inference-time flipping needs the same left/right label handling as training-time mirroring.
