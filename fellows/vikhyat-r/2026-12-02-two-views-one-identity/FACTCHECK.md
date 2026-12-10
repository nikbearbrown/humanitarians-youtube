# FACTCHECK — Two Views, One Identity

Primary source: Chen et al. · ICML 2020. https://proceedings.mlr.press/v119/chen20j/chen20j.pdf

Primary text downloaded locally on 2026-12-02. Source-check waiver remains in effect: these are primary-text support notes, not independent replication or cross-source verification. Double-descent page references explicitly refer to the six-page author-hosted PNAS PDF, whose printed numbering is 1 of 6 through 6 of 6. No journal-page mapping is invented.

| Beat | Narration and visual claim | Verdict | Source |
|---|---|---|---|
| B00 | Can visual features be learned without category labels? In twenty twenty, researchers introduced a method that learns from different views of the same image. | Primary framing | PDF p. 1, title/abstract |
| B01 | Start with an unlabeled image. Make a pair of altered views. Their shared origin supplies the training relationship without category labels. Screen: unlabeled image; two altered views; shared original | Primary-supported qualitative explanation; drawing illustrative | p. 2, section 2.1; Figure 2 |
| B02 | Crop the picture and resize it. Change its colors, and sometimes blur it. The method combines transformations so matching the views requires more than comparing identical pixels. Screen: crop and resize; color and blur; combine changes | Primary-supported qualitative explanation; drawing illustrative | pp. 2–4, sections 2.1 and 3 |
| B03 | Send both views through one visual encoder. It converts each view into learned features. The encoder shares its weights across both paths. Screen: same encoder; feature vectors; shared weights | Primary-supported qualitative explanation; drawing illustrative | p. 2; Figure 2 |
| B04 | Add a projection network after the encoder. During training, paired projections are encouraged to agree, while contrasting them with views from other images. Screen: projection network; paired views agree; contrast other images | Primary-supported qualitative explanation; drawing illustrative | p. 2, section 2.1 |
| B05 | The positive pair shares an original image. Other images provide contrasts. These are not guaranteed to have different categories: pairing uses image origin. Screen: same original; other batch images; not category labels | Primary-supported qualitative explanation; drawing illustrative | p. 2, positive and negative pair definitions |
| B06 | The researchers compared transformations. Combining random crops with color distortion helped learn better representations. Their explanation is that crops alone leave an easy color shortcut. Screen: compare transformations; crop plus color; avoid color shortcut | Primary-supported qualitative explanation; drawing illustrative | p. 4, section 3.1; Figures 5–6 |
| B07 | After this training, discard the projection head. Keep the encoder for later tasks. The matching space and useful downstream representation are different parts of the system. Screen: discard projection; retain encoder; downstream features | Primary-supported qualitative explanation; drawing illustrative | pp. 2 and 6; Figure 2; section 4.2 |
| B08 | To evaluate the features, freeze the encoder. Train a linear classifier with labeled examples, then test unseen images. Labels still matter during evaluation. Screen: freeze encoder; labeled classifier; held-out evaluation | Primary-supported qualitative explanation; drawing illustrative | p. 3, section 2.3 |
| B09 | The result depends on design. The paper studies augmentation, architecture, batch size, and training length. Learning without labels does not mean learning without data or computation. Screen: training choices; controlled comparisons; data and computation | Primary-supported qualitative explanation; drawing illustrative | pp. 4–8, sections 3–6 |
| B10 | The key idea is a relationship: altered views share an original. Learning to recognize this relationship produces features whose usefulness is measured on a separate task. Screen: shared origin; learn representations; test downstream | Primary-supported qualitative explanation; drawing illustrative | pp. 2–3, sections 2.1–2.3 |

## Numbers and limits

Only the publication year (2020 or 2019) and conceptual counts (two views of one image; zero training error at interpolation) are used. SimCLR pairs: PDF p. 2, section 2.1 and Figure 2. Double descent: PDF p. 2: "zero empirical risk". No numerical test accuracy, speed, hardware, energy, dataset size or parameter count is asserted. All drawn curves and feature maps must say illustrative and have no invented measured axes. No copied figures.

## Cuts and decisions

Omit equations for general-audience clarity. Distinguish unsupervised pretraining from labeled evaluation. Positive-pair origin does not establish semantic category equivalence. Distinguish model-capacity double descent from training-time double descent. Increasing capacity is not a universal recommendation; retain optimization, regularization and selection-rule caveats.
