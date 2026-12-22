# Frictional log: 2026-12-20 glaucoma ensemble paper

## 2026-12-20

**Tried and expected:** Write up the ensemble experiments as a short conference-style paper. I expected the story to be "ensembling does not help", because the first two experiments returned NOT SHOWN.

**Where it resisted:**
- After Prof. Bear pointed out that the first search only combined the CNN with two members, I ran the tool's full pipeline (profile, suggest, build, check, members, blend, verdict) with all six members on the CNN's own patient folds, holding out fold 3, which had never been scored as a holdout. That run returned KEEP: CNN + logistic regression 0.937 vs 0.906 AUC.
- The tool's comparator was logistic regression, not the CNN, because the CNN's pooled out-of-fold AUC is lowered by scores that differ in scale between folds. The paper states this as a limitation rather than claiming a gain over the CNN.
- The Fellows repo allows only a first name and last initial, so the author line here differs from my working draft.

**Contributed by Claude:** Claude drafted the paper from my results and the run outputs, looked up the dataset and model references, and wrote the script that ran the tool's pipeline with the CNN included. I ran the experiments, checked the numbers against the tool's output, and edited the draft.

**Still open:**
- Whether Prof. Sri and Prof. Bear should be listed as co-authors.
- Calibrating each fold's CNN scores before choosing a cutoff; formally comparing the ensemble with the CNN alone; confirming on new patients.
