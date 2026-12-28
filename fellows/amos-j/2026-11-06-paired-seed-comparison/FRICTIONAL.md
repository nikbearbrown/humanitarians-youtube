# FRICTIONAL — Week8 · Different mistakes: how to tell whether two models really differ

Append-only. Add new dated entries at the bottom. Never rewrite an earlier one.

---

## Week ending 2026-11-06 · *written later, on 2026-12-08*

**Working on**
- The paired, per-seed statistics behind the base vs small comparison of foundation model A: how two models were judged different or not (`report.md` L1–15).

**Tried / expected**
- Checked that pairing is valid: both models scored the same test spectra (the `y_test.npy` files are identical) (L11, L21).
- Ran two tests that ask different questions (L12, L23–24):
  - McNemar, per seed: do the two models' mistakes differ?
  - Bootstrap over seeds and spectra, 10,000 resamples: does one model get more right?
- A single-seed McNemar p-value of 1.2e-13 looked decisive (L44–46).

**Where it resisted → what I did next**
- **The two tests disagreed.** On T2 from scratch, McNemar gives p = 1.2e-13 on one seed. The 5-seed bootstrap CI for the accuracy gap is [−3.25, +0.47], which crosses 0 (L44–46).
- Worked out that both are true. The models get **different** spectra wrong, but the wins and losses roughly cancel, so neither makes **fewer** mistakes (L48).
- **Checked whether it was a one-off.** The same pattern shows up in T1 S, T2 LP and B1 (full fine-tune): small single-seed p-values next to CIs that cross 0 (L50–55).
- **Seed detail.** The one clear base win (T1, LoRA) comes from seed 1 (85.2 vs 82.0) and seed 5 (84.9 vs 81.3). The other three seeds are level (L57–62).
- Wrote down a recipe: the same test set, pair by example and seed, McNemar for "different", bootstrap for "better", and a winner only when the CI excludes 0 (L66–72).

**Claude / others**
- The report doesn't record who did which part this week. Nothing here is attributed beyond what the report states.

**Understand now / still don't**
- Now: different is not the same as better. A test of "do the mistakes differ" can say yes loudly while a test of "is one better" says no (L13, L48).
- Now: resampling seeds as well as spectra is what stops a lucky seed from looking like a real effect (L62).
- Still don't: these paired comparisons were computed afterwards and weren't among the pre-registered questions. They are a careful second look, not a pre-registered test (L76–78).

**Evidence:** [`report.md`](report.md) · `foundation/stats.py` (`bootstrap_diff`, `mcnemar`), per-seed predictions in `foundation/runs/{adapt,adapt_base}/final_test/` (branch `amosj`)

### Git Commits

- [`b4eef97`](https://github.com/hspgit/RAMAN-Effect/commit/b4eef9734f6de021ef267e2795860397e2791053) 2026-11-14 · foundation: base vs small model A comparison report, which holds the paired statistics. Committed after this week
- [`a85ba27`](https://github.com/hspgit/RAMAN-Effect/commit/a85ba27a4c1398c330bce596c8fe5d6f43bf8cbe) 2026-10-29 · the per-seed base predictions these statistics are computed from
