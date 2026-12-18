# Weekly update — Dec 13, 2026

**Project:** AI-Assisted Prostate Radiotherapy
**Project Manager:** Professor Srinivas Sridhar
**GitHub:** [@Srijitha21](https://github.com/Srijitha21)
**Fellow:** Srijitha G.
**Date:** Dec 14, 2026

## Summary

I worked on the left/right hip mirroring problem. I ran a small test using a synthetic mask to check what happens when the mask is flipped.

In the original mask, the right centroid x was 3.5 and the left centroid x was 15.5. When I flipped the mask without swapping the left/right label numbers, the right centroid x became 15.5 and the left became 3.5, so the labels were on the wrong sides. When I flipped the mask and swapped the label numbers, the right centroid x was 3.5 and the left was 15.5 again, so the sides were correct.

This was a synthetic test, not patient data.

## Links to the work

- [Frictional log](FRICTIONAL.md)
- [Mirroring test script](check_hip_mirroring.py)
- [Test report](hip_mirroring_test.md)
- [Test results](hip_mirroring_test.csv)