# Left/right hip mirroring test

I tested the mirroring logic on a simple synthetic mask. This was not patient data.

| Test | Right centroid x | Left centroid x | Sides correct |
|---|---:|---:|---|
| original | 3.5 | 15.5 | true |
| flip_without_label_swap | 15.5 | 3.5 | false |
| flip_with_label_swap | 3.5 | 15.5 | true |

Flipping without swapping the left/right labels put the labels on the wrong sides. Flipping and swapping the label numbers kept them correct.
