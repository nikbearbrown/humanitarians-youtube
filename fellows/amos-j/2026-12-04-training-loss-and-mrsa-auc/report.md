# Week 12 update: §3.3 training-loss discussion and §3.4 MRSA comparison

## §3.3: Fig. 9

- The training loss in Fig. 9 was logged with dropout and augmentation switched on, so it can't show overfitting.
- Measured with them off, both models fit the training data equally well (loss about 0.20). The ResNet generalises worse from that fit (validation gap 0.062 vs 0.037) and converges more slowly. One ResNet seed stopped early at epoch 40.
- The gap therefore comes from how the ResNet trains, not from model size, so the V-A capacity argument and the IV-E "structural regularizer" sentence are wrong.
- Drafted replacement text for IV-E, V-A and the Fig. 9 caption, plus a new figure with one curve per seed.

## §3.4: MRSA vs MSSA

- Confirmed from Ho et al.'s paper that their 89.1 ± 0.1% accuracy and AUC 0.953 come from a separate binary model built only for this task.
- Our reported AUCs can't be reproduced. 0.971 (ResNet) matches only when MRSA is scored against all 3,000 test spectra, not the 500 *S. aureus* spectra the caption describes.
- Recomputed on the 500 *S. aureus* spectra, with a ± over 3 seeds:

| model | AUC | accuracy, species known | accuracy, paper's definition |
|---|---|---|---|
| Plain CNN | 0.969 ± 0.005 | 89.6 ± 1.1% | 84.2 ± 1.6% |
| ResNet | 0.933 ± 0.024 | 84.1 ± 4.2% | 79.3 ± 3.7% |

- Drafted a new Table IV that reports both metrics against Ho, plus revised IV-C, abstract and ROC figure text.

## Where it is

- Proposed text: [FEEDBACK_3_3_3_4.md](FEEDBACK_3_3_3_4.md). `main.tex` is unchanged.
- All work is committed and pushed to `amosj` (`acd032e`).

## Still open

- What the ± on Ho's 89.1% is taken over.
- How the original 0.983 AUC was computed.
- The final sentence of V-A, once runs 1 and 2 from teammates are in.
