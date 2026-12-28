# FRICTIONAL — Week13 · The hybrid model: under-adapted, not badly designed

Append-only. Add new dated entries at the bottom. Never rewrite an earlier one.

---

## Week ending 2026-12-11 · *written later, on 2026-12-21*

**Working on**
- The hybrid model (FusionNet): a small CNN front-end turns each spectrum into 50 tokens and a 2-layer Transformer reasons over them. It is the weakest model in the comparison (`report.md` L7–13, L43–58).
- Three questions: where it stands, what has already been tried on it, and which untried features are likely to improve it (L9–11).

**Tried / expected**
- Under the paper's protocol it scores **66.5 ± 1.9%**, behind the plain CNN (83.9%), the ResNet (79.6%) and even the pure Transformer (72.8%) (L19–22, L60–68).
- Expected the architecture class might be the problem. The foundation project's larger CNN-stem + Transformer reached 80.9% on T1, so hybrids can work on this data (L23).
- Listed what was already researched: mixup hurt (−5.1 pp), and the Phase 2 flags were only ever tested on the plain CNN (L72–81).

**Where it resisted → what I did next**
- **Five warning signs in the diagnosis** (L97–107):
  - after fine-tuning it fits only 74.3% of its own fine-tune set (plain CNN 96.3%);
  - fine-tune epoch-1 accuracy is 43–45% (plain CNN 66–70%);
  - validation → test drop of about 19 pp (plain CNN about 10);
  - tokens start badly scaled (std 1.0 against content of s.d. 0.30);
  - pre-training is unstable, stopping early at epochs 27, 46 and 100.
- Read this as **under-adaptation, not overfitting**: phase 2 runs at LR 1e-4, about 10× too small for a Transformer to cross the 1 s → 2 s shift in 20 epochs (L24–26).
- **Ran a cheap pilot** that re-runs only phase 2 from the existing checkpoints (L135–148):
  - LR 1e-4 → 3e-4 → 1e-3 gives 66.4 → 74.0 → 77.8% test accuracy;
  - +11.4 pp at 1e-3, 95% CI [+6.8, +16.0], positive on every seed (+10.3, +13.5, +10.4).
- **The same change hurt the plain CNN** (83.8 → 81.0%), so the fine-tune LR has to be chosen per architecture (L30, L148).
- **Tested and dropped** (L130–133):
  - AdaBN collapsed accuracy to 41.3% (−25 pp);
  - plain augmentation in phase 2 was neutral at the matched LR.
- Ranked 14 features never tried on the hybrid (F1–F14). The cheapest four need no new data and under 20 lines each (L34–37, L109–128).

**Claude / others**
- The report doesn't record who did which part this week. Nothing here is attributed beyond what the report states.

**Understand now / still don't**
- Now: the main deficit was fine-tuning, not the design. The fixed hybrid (77.8%) beats the pure Transformer and the multiscale CNN, and is 1.7 pp behind the ResNet (L153).
- Now: the hybrid is right on 5.4% of test spectra the plain CNN gets wrong, and an oracle of the two would reach 89.2%. That makes it worth fixing as a partner even if it never wins alone (L31–33, L161).
- Still don't (L173–177):
  - Whether the gain is a final number. The pilot was chosen after reading the logs, and test accuracy was read for every arm.
  - How tight it is. Three seeds give df = 2, so the CIs are wide.
  - Exact reproducibility. cuDNN reload drift is up to 0.3 pp per seed.

**Evidence:** [`report.md`](report.md) · pilot script, `pilot_results.json`, test probabilities and logs in `Amos/hybrid_features/` (RAMAN-Effect, branch `amosj`, uncommitted)

### Git Commits

- None yet. The report states the work is on branch `amosj`, uncommitted (L3). `main.py` and `src/model.py` are modified and `Amos/hybrid_features/` is untracked.
