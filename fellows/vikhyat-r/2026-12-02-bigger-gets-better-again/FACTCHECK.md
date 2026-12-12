# FACTCHECK — When Bigger Gets Better Again

Primary source: Belkin et al. · PNAS 2019. https://www.cs.columbia.edu/~djhsu/papers/biasvariance-pnas.pdf

Primary text downloaded locally on 2026-12-02. Source-check waiver remains in effect: these are primary-text support notes, not independent replication or cross-source verification. Double-descent page references explicitly refer to the six-page author-hosted PNAS PDF, whose printed numbering is 1 of 6 through 6 of 6. No journal-page mapping is invented.

| Beat | Narration and visual claim | Verdict | Source |
|---|---|---|---|
| B00 | Can increasing model size hurt predictions before improving them? In twenty nineteen, researchers described a double-descent curve linking classical learning with behavior in larger models. | Primary framing | PDF p. 1, title/abstract |
| B01 | Begin with training examples and separate test data. Training error measures fit to familiar examples. Test error measures predictions on unseen examples from the same distribution. Screen: training examples; fit familiar data; test unseen data | Primary-supported qualitative explanation; drawing illustrative | PDF pp. 1–2, introduction |
| B02 | Start with a limited model. Increasing its capacity can help. In the classical picture, still more flexibility eventually raises test error as spurious patterns are fitted. Screen: underfit; better fit; overfit | Primary-supported qualitative explanation; drawing illustrative | PDF pp. 1–2; Figure 1A |
| B03 | The researchers extended this picture. As capacity grows, training examples can eventually be fitted exactly. Beyond that point, test error does not necessarily keep rising. Screen: extend capacity range; fit training exactly; look beyond peak | Primary-supported qualitative explanation; drawing illustrative | PDF p. 2; Figure 1B |
| B04 | That boundary is the interpolation threshold. Near it, a model may fit training data yet predict poorly. Perfect training performance does not establish good generalization. Screen: interpolation threshold; high test error; training is not testing | Primary-supported qualitative explanation; drawing illustrative | PDF pp. 2–3; Figures 1–2 |
| B05 | Increase capacity further in these experiments. Training error stays at zero, yet test error can fall again. This second downward stretch explains the name double descent. Screen: beyond threshold; zero training error; second descent | Primary-supported qualitative explanation; drawing illustrative | PDF pp. 2–3; Figures 1–2 |
| B06 | One experiment used digit images and fixed random features. Fit output coefficients. Increasing the number of features revealed double descent. Screen: MNIST digit task; fit output weights; vary feature count | Primary-supported qualitative explanation; drawing illustrative | PDF pp. 2–3; Figure 2 |
| B07 | Beyond the threshold, many predictors fit the training examples. The researchers favor smaller coefficient norms in this experiment. A larger choice can permit smoother solutions. Screen: many exact fits; minimum norm choice; smoother solution | Primary-supported qualitative explanation; drawing illustrative | PDF pp. 2–3, random Fourier features discussion |
| B08 | Capacity is one ingredient. Which fitting solution gets selected matters. The paper proposes selection preferences as a double-descent mechanism. Screen: model capacity; selection rule; proposed mechanism | Primary-supported qualitative explanation; drawing illustrative | PDF pp. 2–3 and 5, inductive bias |
| B09 | The curve is not universal. Optimization problems can obscure it; regularization can hide its peak. Different datasets and training procedures change what appears. Screen: not universal; optimization and regularization; setup matters | Primary-supported qualitative explanation; drawing illustrative | PDF pp. 4–5, historical absence and optimization |
| B10 | When comparing sizes, consider interpolation. Check unseen-data performance and fitting: parameter count alone does not explain generalization. Screen: capacity relative to threshold; test performance; fitting procedure | Primary-supported qualitative explanation; drawing illustrative | PDF pp. 2 and 4–5, concluding thoughts |

## Numbers and limits

Only the publication year (2020 or 2019) and conceptual counts (two views of one image; zero training error at interpolation) are used. SimCLR pairs: PDF p. 2, section 2.1 and Figure 2. Double descent: PDF p. 2: "zero empirical risk". No numerical test accuracy, speed, hardware, energy, dataset size or parameter count is asserted. All drawn curves and feature maps must say illustrative and have no invented measured axes. No copied figures.

## Cuts and decisions

Omit equations for general-audience clarity. Distinguish unsupervised pretraining from labeled evaluation. Positive-pair origin does not establish semantic category equivalence. Distinguish model-capacity double descent from training-time double descent. Increasing capacity is not a universal recommendation; retain optimization, regularization and selection-rule caveats.

The drawn digit 2 in B06 is an original schematic category icon for MNIST (author-hosted PDF p. 3, Figure 2), not a dataset sample, measured count or reported score. The alternative fitting paths in B07/B08 are qualitative illustrations of selection among exact fits, without experimental coordinates or numerical norm values.
