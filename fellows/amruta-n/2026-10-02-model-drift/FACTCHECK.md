# FACTCHECK — model-drift

Status: **GATE F OPEN — pending author sign-off (2026-10-09).**

Verified by Claude against `beat_sheet.json` (verbatim props + narration). The reel
makes **no numeric claims** — its claims are conceptual (what drift is, its two
kinds, why monitoring misses it). The mechanism claims were checked **by execution**:
a seeded simulation (Python stdlib, `random.seed(0)`, 40,000 samples per condition)
of a fraud rule frozen at training time, scored against a world that drifts. No
network, no packages installed.

```
true rule (curved):   fraud if spend > 2 + 0.5*income^2
frozen model:         fraud if spend > 2.045   (linear fit, valid while income ~ N(0, 0.3))

train world                          acc=0.983
data drift    income mean 0.4        acc=0.961
data drift    income mean 0.8        acc=0.877
data drift    income mean 1.6        acc=0.634
concept drift rule shift +0.3        acc=0.881
concept drift rule shift +0.6        acc=0.778
concept drift rule shift +1.2        acc=0.628
```

A first run with a model whose rule was **exactly** right showed pure data drift
costing **no** accuracy (1.000 throughout). See row 6.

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
| 2 | B00 / B04 | A deployed model gets quietly worse with no code change; the decline is gradual, not a crash | ✅ VERIFIED-BY-EXECUTION | Frozen model, code untouched: accuracy slides 0.983 → 0.961 → 0.877 → 0.634 as the world moves. No step is a cliff |
| 3 | B00 | "Six months later" | ⚠️ AUTHOR-ATTESTED | Illustrative timescale. Drift speed is domain-dependent (days for ad click models, years for some medical models) — the reel does not claim it's universal |
| 4 | B01 | A model learns the world as it was at training time; the model is frozen, reality isn't | ✅ VERIFIED | Definition of a statically trained, deployed model |
| 5 | B02 | Data drift = the inputs change; concept drift = the input→output relationship changes | ✅ VERIFIED | Standard taxonomy: data/covariate drift is a shift in P(X); concept drift is a shift in P(Y\|X) (cf. Gama et al., *A Survey on Concept Drift Adaptation*, ACM CSUR 2014) |
| 6 | B02 / BVDT | Data drift makes the model worse | ✅ VERIFIED-BY-EXECUTION · 📝 NOTE | True in the realistic case — the model's rule is an approximation that held in the training range (sim: 0.983 → 0.634). 📝 Strictly, if a model had learned the *exact* true rule, pure input drift would cost nothing (first sim run: 1.000 throughout). Real models are never exact, so the reel's claim holds in practice; worth knowing if a viewer pushes back |
| 7 | B02 | Concept drift: what counts as fraud shifts between a boom and a recession | ✅ VERIFIED-BY-EXECUTION (mechanism) · ⚠️ AUTHOR-ATTESTED (example) | Sim: same inputs, shifted rule → 0.983 → 0.628. The boom/recession framing is an illustration, not a cited finding |
| 8 | B02 | "2019 shopping behavior vs. today's" / "pre-2020 shopping behavior" | ⚠️ AUTHOR-ATTESTED | Plainly the 2020 pandemic shift in consumer behaviour, a widely discussed drift event. Illustration, not a measured claim |
| 9 | B03 | Uptime / latency / error-rate monitoring cannot see whether predictions are correct | ✅ VERIFIED | Those metrics measure service health; none takes ground-truth labels as input. In the sim the model "answers" every query throughout — it never errors |
| 10 | B03 | To catch drift: monitor input distributions, prediction distributions/accuracy over time, performance vs. fresh ground truth | ✅ VERIFIED | Standard drift-monitoring practice. 📝 Input/prediction distributions can be watched without labels; accuracy needs fresh ground truth, which often arrives late (e.g. fraud chargebacks) — the reel lists both, correctly |
| 11 | BVDT | The world it learned will drift away "guaranteed" | 📝 NOTE | Strong word. Holds for any model of human behaviour, markets or language — the reel's whole domain. Not literally guaranteed for stationary physical processes. Author's call; not wrong for this audience |
| 12 | BVDT / BHTF | The fix is retraining on fresh data, not debugging the code | ✅ VERIFIED | Drift is a data problem, not a code defect (row 2: code untouched throughout). 📝 Retraining is the main remedy; some concept drift also needs new features or a re-designed model. The reel doesn't claim retraining is the only one |
| 13 | BOUT | Outro handle `@HumanitariansAI` | ✅ VERIFIED — **pattern changed** | Sheet named `ClaudeTitleOutro`, which hardcodes `@NikBearBrown` and ignores `handle`/`subline`. Swapped to `HaiTitleOutro`, as siblings `data-leakage` and `accuracy-paradox` use, so the card matches `metadata.channel` |

## Copy changes

- BOUT `pattern`: `ClaudeTitleOutro` → `HaiTitleOutro` (reel copy only; props untouched).
  Pending author approval (2026-10-09).
