# FRICTIONAL — Week12 · §3.3 training loss and §3.4 MRSA comparison: what the loss hid

Append-only. Add new dated entries at the bottom. Never rewrite an earlier one.

---

## Week ending 2026-12-04 · *written later, on 2026-12-08*

**Working on**
- §3.3: the training-loss discussion around Fig. 9 (`report.md` L3–8).
- §3.4: the MRSA vs MSSA comparison with Ho et al. (L10–21).

**Tried / expected**
- §3.3: Fig. 9 was being read as evidence of overfitting (L5).
- §3.4: checked whether our reported AUCs (0.983 / 0.971) could be reproduced, and what Ho et al.'s 89.1 ± 0.1% and AUC 0.953 actually measure (L12–13).

**Where it resisted → what I did next**
- **Fig. 9's training loss was logged with dropout and augmentation on**, so it can't show overfitting (L5).
  - Re-measured with them off. Both models fit the training data equally well (loss about 0.20).
  - The ResNet generalises worse from that fit (validation gap 0.062 vs 0.037) and converges more slowly. One ResNet seed stopped early at epoch 40 (L6).
- So the gap comes from how the ResNet trains, not from model size. The V-A capacity argument and the IV-E "structural regularizer" sentence are wrong. Drafted replacement text for IV-E, V-A and the Fig. 9 caption, plus a new figure with one curve per seed (L7–8).
- **Ho et al.'s 89.1% and AUC 0.953 come from a separate binary model** built only for this task. Confirmed from their paper (L12).
- **Our AUCs can't be reproduced as described.** 0.971 (ResNet) matches only when MRSA is scored against all 3,000 test spectra, not the 500 *S. aureus* spectra the caption describes (L13).
- Recomputed on the 500 *S. aureus* spectra, over 3 seeds (L14–19):
  - plain CNN: AUC 0.969 ± 0.005;
  - ResNet: AUC 0.933 ± 0.024.
- Drafted a new Table IV that reports both metrics against Ho, plus revised IV-C, abstract and ROC-figure text (L21).

**Claude / others**
- Teammates are running runs 1 and 2. The last sentence of V-A waits on them (L32).
- Otherwise, the report doesn't record who did which part. Nothing more is attributed here.

**Understand now / still don't**
- Now: a training loss logged with regularisation on can't be used to argue about overfitting. The real difference is optimisation, not capacity (L5–7).
- Still don't (L28–32):
  - What the ± on Ho's 89.1% is taken over.
  - How the original 0.983 AUC was computed.
  - The final sentence of V-A, until the teammates' runs 1 and 2 are in.
- `main.tex` is unchanged. Everything is proposed text so far (L25).

**Evidence:** [`report.md`](report.md) · proposed text [`Amos/FEEDBACK_3_3_3_4.md`](https://github.com/hspgit/RAMAN-Effect/blob/acd032e3d50b9cc088aa05d21c55b2d60100f260/Amos/FEEDBACK_3_3_3_4.md) · scripts `Amos/ablation_3_2/fig_3_3.py`, `mrsa.py` (branch `amosj`)

### Git Commits

- [`acd032e`](https://github.com/hspgit/RAMAN-Effect/commit/acd032e3d50b9cc088aa05d21c55b2d60100f260) 2026-11-27 · ablation 3.2: avg-pool ResNet and stride-3 plain CNN, 3.3/3.4 feedback drafts. The 3.3/3.4 work is in this commit, dated before this week; the report says it is pushed to `amosj` (L26)
