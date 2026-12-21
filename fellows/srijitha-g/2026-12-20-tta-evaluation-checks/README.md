# Weekly update — Dec 20, 2026

**Project:** AI-Assisted Prostate Radiotherapy
**Project Manager:** Professor Srinivas Sridhar
**GitHub:** [@Srijitha21](https://github.com/Srijitha21)
**Fellow:** Srijitha G.
**Date:** Dec 21, 2026

## Summary

I worked on two checks using synthetic masks. This was not patient data.

First, I checked left and right hip-joint labels during flip test-time augmentation. Without swapping the left and right label identities when flipping the prediction back, the right centroid x became 15.5 and the left centroid x became 3.5, so both labels were on the wrong sides and Dice was 0.000 for both. With the label identities swapped, the right centroid x stayed 3.5 and the left centroid x stayed 15.5, so both sides were correct and Dice was 1.000 for both. This shows that inference-time flipping needs the same left/right label handling as training-time mirroring.

Second, I checked evaluation metrics on perfect, shifted, empty, and left/right-swapped masks. The perfect prediction gave Dice 1.000 and HD95 0.000. A one-voxel shift gave Dice 0.750 and HD95 1.000. An empty prediction gave Dice 0.000, and HD95 was undefined because there was no predicted boundary. Swapping left and right labels gave Dice 0.000, HD95 12.000, and left/right accuracy 0.000, even though the volume difference was 0.000%. This shows that volume alone cannot detect a left/right error, so left/right accuracy should be reported separately in the held-out evaluation.

## Links to the work

- [Frictional log](FRICTIONAL.md)
- [Flip-TTA test script](check_tta_hip_labels.py)
- [Flip-TTA test report](tta_hip_test.md)
- [Flip-TTA test results](tta_hip_test.csv)
- [Evaluation edge-case script](check_evaluation_edge_cases.py)
- [Evaluation edge-case report](evaluation_edge_cases.md)
- [Evaluation edge-case results](evaluation_edge_cases.csv)