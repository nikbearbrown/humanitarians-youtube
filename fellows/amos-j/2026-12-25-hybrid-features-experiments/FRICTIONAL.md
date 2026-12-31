# FRICTIONAL — Week15 · Running the hybrid-feature campaign: better together

Append-only. Add new dated entries at the bottom. Never rewrite an earlier one.

---

## Week ending 2026-12-25 · *written later, on 2026-12-31*

**Working on**
- Running the test plan for every untried hybrid feature F1–F14: a verdict of keep or reject for each, then stacking the kept ones (`report.md` L20–27).
- The plan, protocol and decision rules were written **before** any result was seen, and decisions were appended in order and never edited (L16).

**Tried / expected**
- Rules fixed in advance (L59–83):
  - keep a feature only if it adds at least +0.5 pp, helps on at least 2 of 3 seeds, and raises loss by no more than 0.01;
  - development seeds 1–3 decide everything; seeds 4 and 5 are held back for the final check;
  - any "improvement" claim needs the confirmation CI above 0.
- Stopping condition: a configuration beats the plain CNN on 5 seeds with a CI above 0, or every feature has a verdict and the final stack is confirmed (L24–27).
- Re-measured the baselines on the new runner first. It reproduces the canonical levels within seed noise: plain CNN 83.0, `fusion_fix` 73.6, `fusion` 64.5 (L103–121).

**Where it resisted → what I did next**
- **The decision metric broke at once (D1).** 5-fold CV on the fine-tune set kept rising with the LR up to a 100% clean fit, while test accuracy peaked and fell. All folds come from the same culture, so CV can't see the shift to new isolates, and it would have picked the most overfit setting (L123–132).
  - Checked the 2019-clinical transfer accuracy as a stand-in first: it is flat at about 73% for every arm, so it couldn't be used either (L134).
  - Split the test set once into test-dev (decisions) and test-holdout (1,500 spectra, final check only) (L136–147).
- **Four changes passed the rules** (L149–251):
  - F1, the hybrid's own phase-2 LR of 1e-3: +5.8 pp (the plain CNN keeps 1e-4);
  - F4, mean-pool read-out: +3.07 pp;
  - F7, the plain CNN's trained conv stack as a frozen tokeniser: +2.11 pp;
  - F12, distillation from the plain CNN at α 0.7: +1.16 pp.
- **Most ideas failed** (L193–248):
  - physics augmentation hurt in both phases (−1.56, −1.73);
  - the treatment auxiliary head cost 2.5–4.3 pp;
  - sinusoidal cm⁻¹ positions hurt (−3.76) and ALiBi diverged on every seed;
  - label smoothing, EMA, LP → FT and layer-wise LR decay all fell short of the +0.5 pp bar.
- **The rule held against the biggest gain.** F5 (AdamW, warm-up, clipping) added +3.38 pp on every seed, but dev loss rose by 0.014, just past the 0.01 limit. It was rejected and kept only as a declared exploratory arm (L228, L244).
- **Stacking taught a lesson (D6).** Dropping F2 and F3, which looked useless alone, made the stack worse once the frozen trunk was in, because they had only been tested with the old tokeniser. The stack that kept the original context (`s3_fixkd`) won and became the final hybrid H\* (L271–286).

**Claude / others**
- The log records that the D8 follow-up fairness check was added at my request after D7 (L339–341).
- Otherwise the report doesn't record who did which part. Nothing more is attributed here.

**Understand now / still don't**
- Now (D7, holdout, seeds 1–5) (L289–312):
  - the improved hybrid alone ties the plain CNN: 81.89 vs 82.55, −0.65 [−1.91, +0.60];
  - the plain CNN + hybrid ensemble beats it: 83.72%, +1.17 pp, Bonferroni 97.5% CI [+0.24, +2.11], higher on every seed. Stopping condition (a) is met;
  - the hybrid itself moved from 63.48 to 81.89%, +18.41 pp, and the gap to the plain CNN shrank from 19.1 to 0.7 pp.
- Now: when a change looks great, check whether the baseline got the same help. The exploratory AdamW stack reached 85.07%, +2.52 pp over the plain CNN, but the plain CNN never got AdamW (L310–312).
- Still don't (L333–353):
  - Whether the AdamW lead is the hybrid or the optimiser. D8 (seeds 6–10, plain CNN also given AdamW, claim only if the hybrid beats both) is planned but has no results yet.
  - How far it generalises. It rests on 5 seeds, one dataset and a test set from one culture batch.
  - The F1 choice saw the full test set before the dev/holdout split (L145, L335).

**Evidence:** [`report.md`](report.md) · runner, arms, orchestrator and summaries in `Amos/hybrid_features/` (`hyb.py`, `arms.py`, `run.py`, `summ.py`, `confirm.py`), results in `hybrid_features/results/` (RAMAN-Effect, branch `amosj`, uncommitted) (L5–14)

### Git Commits

- None yet. The log states the work is on branch `amosj`, uncommitted (L3). `main.py` and `src/model.py` are modified and `Amos/hybrid_features/` is untracked.
