# FRICTIONAL — Week7 · Base vs small: does the bigger foundation model earn its cost?

Append-only. Add new dated entries at the bottom. Never rewrite an earlier one.

---

## Week ending 2026-10-30 · *written later, on 2026-12-08*

**Working on**
- Finished the full run of the **base** foundation model A (14.6 M parameters): pretraining, adaptation and the one-time test pass. Compared every stage with the **small** model A (5.0 M) (`report.md` L1–7).
- Only the model size changed. Corpus, pretraining and adaptation settings, LR grids, seeds and test sets were identical (L7).

**Tried / expected**
- Question: does the bigger model earn its cost?
- Pretraining: base scored slightly higher on the probe, 0.811 vs 0.796. That is inside the 0.03 margin the project treats as noise (L21).
- Adaptation: compared the sizes in 8 task/arm combinations, paired on the same test spectra, 5 seeds each (L22–24, L94–110).

**Where it resisted → what I did next**
- **The bigger model didn't win.** Base and small are statistically the same in 6 of 8 comparisons. The only two clear differences both involve LoRA and point in opposite directions: T1 +1.57, T2 −1.38 (L22–24, L112).
- **Even the one base win is fragile.** Two of five seeds carry it, and base is about twice as variable from seed to seed (L113, L177–193).
- **Validation pointed the wrong way.** On T1 validation, base looked 3.0 points worse on the linear probe. On test the gap all but vanished (−0.14). T1 validation has only 300 spectra and T2 validation is at ceiling, so only the test pass could tell the sizes apart (L158–162).
- **The pre-registered questions flip in base's favour** (Q1 all met, Q3 PASS), but that rests mostly on the single T1 LoRA gain, and the 1-point margin is about one seed's spread (L116–132).
- **The run wasn't gated on a trial.** Base was never run as a 50-epoch trial on the current stem (L207).
- **Decision:** keep small as the default model A. It gives the same accuracy with about a third of the storage, about 60% of the compute and half the seed variance. Use base only for LoRA on T1-like data (L195–200).

**Claude / others**
- The report doesn't record who did which part this week. Nothing here is attributed beyond what the report states.

**Understand now / still don't**
- Now: more parameters and a better pretraining probe didn't turn into better adaptation. RankMe went up a lot (187.5 vs 133.5) without improving linear-probe accuracy (L21, L42–72).
- Now: a bigger network trained **from scratch** does better with very little data (+2 points at 5–10 spectra per class). That is an effect of size, not of pretraining (L134–156, L200).
- Still don't (L202–207):
  - How much of the base–small difference comes from the single pretraining seed, not from size. Each size was pretrained only once.
  - Whether a finer LR sweep would change individual arms. The 3-value grids were picked on small or saturated validation sets, and could move results by about 1 point, the size of these effects.

**Evidence:** [`report.md`](report.md) · `foundation/results/base/adaptation.md`, configs `foundation/configs/pretrain_main_base.yaml`, `adapt_base.yaml` (branch `amosj`)

### Git Commits

- [`a85ba27`](https://github.com/hspgit/RAMAN-Effect/commit/a85ba27a4c1398c330bce596c8fe5d6f43bf8cbe) 2026-10-29 · foundation: base-size model A (pretrain, adaptation, single test pass) and final report
- [`b4eef97`](https://github.com/hspgit/RAMAN-Effect/commit/b4eef9734f6de021ef267e2795860397e2791053) 2026-11-14 · foundation: base vs small model A comparison report and pretraining curves. The report was compiled 2026-11-03 and committed later
