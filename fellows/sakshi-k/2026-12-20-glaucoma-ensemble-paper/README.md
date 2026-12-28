# Glaucoma OCT: does ensembling help a small 3D CNN? (short paper)

**Project:** Development AI Agents for Ophthalmology Diagnostics
**Project manager:** Prof. Sri
**Fellow:** Sakshi K. · GitHub: [@SakshiKodre](https://github.com/SakshiKodre)

A short conference-style paper on the glaucoma detection work: [paper.md](paper.md).

**Result in one line:** under a pre-specified, patient-grouped protocol (Prof. Bear's [`ensemble`](https://github.com/nikbearbrown/ensemble) tool), an equal-weight average of the 3D CNN and logistic regression beat the best single member on a fresh holdout fold (AUC 0.937 vs 0.906, gain +0.031, 95% interval +0.004 to +0.062, verdict KEEP). A narrower two-member search on another fold could not show a gain (NOT SHOWN).

## Contents
- `paper.md`: the paper (abstract, data, methods, results, limitations, references)
- `FRICTIONAL.md`: how the work went

Data: public OCT dataset of Maetschke et al. (Zenodo, doi:10.5281/zenodo.1481223). No patient data is stored here.
