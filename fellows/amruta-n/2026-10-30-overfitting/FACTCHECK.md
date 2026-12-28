# FACTCHECK — overfitting

Status: **GATE F OPEN — pending author sign-off (2026-11-05).**

Verified by Claude against `beat_sheet.json` (verbatim props + narration). The reel's
numbers (99% → 50–60% / 55%) are an **illustrative scenario**, not a cited result. The
mechanism claims were checked **by execution**: a seeded simulation (numpy,
`default_rng(0)`, no network, nothing installed).

```
A) 2-D classification, curved true boundary, 20% label noise, 4,000 held-out points
model             n_train  train_acc  heldout_acc  gap
1-NN (memorizer)     40     1.000      0.660     +0.340
25-NN (smoother)     40     0.700      0.728     -0.028
1-NN (memorizer)    400     1.000      0.652     +0.348
25-NN (smoother)    400     0.770      0.760     +0.010
1-NN (memorizer)   2000     1.000      0.683     +0.317
25-NN (smoother)   2000     0.802      0.787     +0.016

B) polynomial regression, y = sin(2x) + N(0, 0.3); train R² mean / held-out R² median, 50 seeds
degree  n_train  train_R2  heldout_R2
   3      15     0.877      0.829
   3     200     0.868      0.870
  12      15     0.981   -37637.8      (catastrophic)
  12     200     0.879      0.864
```

## Verdict key

| Label | Meaning |
|---|---|
| ✅ VERIFIED-BY-EXECUTION | Claude **ran** the simulation above and observed this result. |
| ✅ VERIFIED | Standard, well-established ML definition or plainly true statement. |
| ⚠️ AUTHOR-ATTESTED | Illustrative scenario offered by the author; not a measured fact. |
| 📝 NOTE | Holds, with a caveat worth the author's attention. |

## Rows

| # | Beat | Claim (as spoken / shown) | Verdict | Basis |
|---|------|---------------------------|---------|-------|
| 1 | B00 | Greeting "Hello, this is Amruta" | ✅ VERIFIED | `metadata.hello` matches B00 `greeting` verbatim |
| 2 | B00 | "99% on training … falls to 50–60%" (on screen: 55%) | ⚠️ AUTHOR-ATTESTED · ✅ shape VERIFIED-BY-EXECUTION | Illustrative numbers. Sim A shows the same shape: memorizer 100% train → ~66% held-out. 📝 Narration says "fifty, sixty percent"; screen says 55% — consistent (55 is inside the range) |
| 3 | B00 / B01 / B02 | A model that memorizes scores perfectly on what it saw and poorly on new data | ✅ VERIFIED-BY-EXECUTION | Sim A: 1-NN is a pure memorizer — 1.000 train every time, 0.65–0.68 held-out |
| 4 | B01 | "Both score perfectly on the practice" | 📝 NOTE | Rhetorical. In Sim A the *generalizing* model scores lower on training (0.70–0.80) yet higher on held-out. The analogy (understanding vs. memorizing a test) holds; a viewer may notice the learner rarely scores perfectly on noisy training data |
| 5 | B02 | Student memorizing last year's answer key | ⚠️ AUTHOR-ATTESTED | Analogy, not a claim |
| 6 | B03 | Never judge a model on the data it trained on; hold out unseen data and test on that | ✅ VERIFIED | Standard practice (train/validation/test split; cf. Hastie, Tibshirani & Friedman, *Elements of Statistical Learning*, §7) |
| 7 | B03 | High on training, low on held-out = overfitting; close on both = it learned | ✅ VERIFIED-BY-EXECUTION · 📝 NOTE | Sim A: memorizer gap +0.32 to +0.35, smoother gap ≈ 0. 📝 "Close on both" rules out overfitting, but a model can be close on both and still poor (underfitting) — "it LEARNED" is slightly generous |
| 8 | B04 | More complex model + smaller data = easier to memorize | ✅ VERIFIED-BY-EXECUTION | Sim B: degree-12 on 15 points → train R² 0.98, held-out collapses; same model on 200 points → 0.86 held-out. Degree-3 is stable at both sizes |
| 9 | B04 / BVDT | A too-perfect training fit is a warning sign / red flag | ✅ VERIFIED-BY-EXECUTION · 📝 NOTE | Sim B row 3: highest train score, worst held-out. 📝 A warning sign, not proof — the reel says "can be" and "often", correctly hedged |
| 10 | BHTF | Ask whether accuracy was measured on seen or unseen data; no held-out score = you don't know | ✅ VERIFIED | Follows from row 6 |
| 11 | BOUT | Outro handle `@HumanitariansAI` | ✅ VERIFIED — **pattern changed** | Sheet named `ClaudeTitleOutro`, which hardcodes `@NikBearBrown` (OUTRO-LOCK.md). Swapped to `HaiTitleOutro` per the build request, as siblings `model-drift`, `data-leakage`, `accuracy-paradox` use |

## Copy changes (reel copy only — narration untouched)

- BOUT `pattern`: `ClaudeTitleOutro` → `HaiTitleOutro`.
- B03 `code`: leading `# ` removed from every line except the last (same text). The
  all-comment block renders grey and trips Gate V `low-contrast` (model-drift precedent).
- BVDT `artifactLines`: 4 → 6. Added "A perfect training score isn't a trophy — it can be
  a red flag." and "What you want: a model that does well on data it has never seen." —
  both restate the BVDT narration; no new claims. Prevents Gate V `underfill`.

Pending author approval (2026-11-05).
