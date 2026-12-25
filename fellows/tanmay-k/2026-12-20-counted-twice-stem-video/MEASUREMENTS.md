# Week 36 measurements (2026-12-24)

Source: `experiment/measure.py` (own code, seeded, numpy; 10.6 s on one core under `nice`), output `experiment/results.json`. Every figure below is read from that file. Model: log overstatement L = sum of (effect x exposure) + noise (sd 0.05). A **single-cause haircut** is the slope (continuous exposure) or the present-minus-absent difference (binary exposure) of L on that cause alone, measured from past cases. **Stacked** = the single-cause haircuts added. **Joint** = all causes fitted together. **Ratio** = stacked / true total effect. Claims are about this model only.

## Checks (all passed)
- Correlation 0 gives ratio 1: range 0.9996 to 1.0001 across k = 2 to 6.
- Closed form 1 + (k-1) r against simulation over the whole E1 grid: largest absolute deviation 0.0022; largest deviation 1.49 standard errors of the mean over 20 seeds.
- Two implementations of the single-cause slope (covariance over variance; `numpy.polyfit`) agree to 1.3e-15.
- A different seed family for k = 3, r = 0.5 gives 2.000 (sd 0.005), the same as the main grid.
- numpy printed spurious matmul warnings on this Mac; the script was re-run with the matrix products replaced by einsum / sums (no warnings) and every E1 ratio and E4 acceptance share matched (largest difference 4e-16).

## E1. Stacked / true, equal effects 0.10, continuous exposures (mean of 20 seeds x 100,000 cases; largest sd across seeds 0.0090)
| k \ correlation | 0.00 | 0.15 | 0.30 | 0.45 | 0.60 | 0.75 | 0.90 |
|---|---|---|---|---|---|---|---|
| 2 | 1.000 | 1.151 | 1.300 | 1.449 | 1.600 | 1.750 | 1.900 |
| 3 | 1.000 | 1.299 | 1.600 | 1.900 | 2.199 | 2.500 | 2.800 |
| 4 | 1.000 | 1.450 | 1.901 | 2.351 | 2.799 | 3.251 | 3.700 |
| 5 | 1.000 | 1.599 | 2.200 | 2.801 | 3.399 | 4.000 | 4.600 |
| 6 | 1.000 | 1.750 | 2.500 | 3.248 | 3.998 | 4.750 | 5.501 |

Theory 1 + (k-1) r: e.g. k = 3, r = 0.50 gives 2.000; measured 1.900 at r = 0.45 and 2.199 at r = 0.60 (theory 1.90, 2.20).

## E2. Unequal effects
| case | effects | correlation | measured ratio | formula |
|---|---|---|---|---|
| equal-correlation | [0.2, 0.1, 0.05] | 0.3 | 1.600 | 1.600 |
| equal-correlation | [0.2, 0.1, 0.05] | 0.6 | 2.199 | 2.200 |
| equal-correlation | [0.3, 0.02, 0.02, 0.01] | 0.3 | 1.900 | 1.900 |
| equal-correlation | [0.3, 0.02, 0.02, 0.01] | 0.6 | 2.800 | 2.800 |
| equal-correlation | [0.15, 0.15, 0.05, 0.05, 0.02] | 0.3 | 2.201 | 2.200 |
| equal-correlation | [0.15, 0.15, 0.05, 0.05, 0.02] | 0.6 | 3.401 | 3.400 |
| unequal-correlation-matrix | [0.2, 0.1, 0.05] | matrix | 1.915 | 1.914 |

Unequal effects do not change the factor when the correlation is equal; for an unequal correlation matrix the factor is 1'Ca / 1'a (printed in the last row), also confirmed.

## E3. Binary present/absent causes, k = 3, effects 0.10 (haircut = mean L present minus mean L absent)
| measured correlation between causes | measured ratio (sd) | 1 + (k-1) x measured correlation |
|---|---|---|
| -0.000 | 0.999 (0.003) | 0.999 |
| 0.195 | 1.389 (0.004) | 1.389 |
| 0.409 | 1.818 (0.005) | 1.818 |
| 0.713 | 2.427 (0.004) | 2.427 |

The factor holds for present/absent causes when the correlation is the measured one between the 0/1 variables.

## E4. Pricing consequence (binary causes, k = 3, 5,000 past cases to measure haircuts, 50,000 new deals, 200 repeats)
Every new deal is worth 10% more than its price, so a good rule accepts it. Share accepted after correcting the estimate:
| latent r (measured correlation) | no haircut | stacked single-cause | joint fit | true effects (oracle) |
|---|---|---|---|---|
| 0.0 (about -0.00) | 99.6% (sd 0.0) | 97.1% (sd 0.3) | 97.2% (sd 0.2) | 97.2% (sd 0.1) |
| 0.3 (about 0.19) | 99.4% (sd 0.0) | 71.8% (sd 2.0) | 97.2% (sd 0.1) | 97.2% (sd 0.1) |
| 0.6 (about 0.41) | 99.2% (sd 0.0) | 42.4% (sd 0.8) | 97.1% (sd 0.1) | 97.2% (sd 0.1) |
| 0.9 (about 0.71) | 98.9% (sd 0.0) | 40.0% (sd 0.2) | 97.2% (sd 0.1) | 97.2% (sd 0.1) |

At correlation 0 the stacked haircuts cost nothing against the joint fit (97.1% against 97.2%). As the causes move together the stacked rule throws away deals worth more than their price: 71.8% accepted at measured correlation about 0.19, 42.4% at 0.41, 40.0% at 0.71, while the joint fit holds 97.1% to 97.2% throughout. The 97% ceiling is the noise in outcomes, which the true effects also cannot beat.

## E5 (angle B). Joint fit: spread of one cause's estimate against spread of the total (k = 3, effects 0.10, continuous exposures, 1,000 repeats per cell)
| correlation | n past cases | sd of one cause (theory) | sd of total, joint (theory) | mean total, joint | mean total, stacked single | sd total, stacked single |
|---|---|---|---|---|---|---|
| 0.0 | 30 | 0.0095 (0.0091) | 0.0172 (0.0158) | 0.300 | 0.301 | 0.0662 |
| 0.0 | 100 | 0.0051 (0.0050) | 0.0088 (0.0087) | 0.300 | 0.300 | 0.0343 |
| 0.0 | 300 | 0.0029 (0.0029) | 0.0050 (0.0050) | 0.300 | 0.299 | 0.0205 |
| 0.0 | 1000 | 0.0016 (0.0016) | 0.0027 (0.0027) | 0.300 | 0.300 | 0.0115 |
| 0.0 | 3000 | 0.0009 (0.0009) | 0.0016 (0.0016) | 0.300 | 0.300 | 0.0066 |
| 0.5 | 30 | 0.0122 (0.0112) | 0.0117 (0.0112) | 0.300 | 0.600 | 0.0687 |
| 0.5 | 100 | 0.0063 (0.0061) | 0.0063 (0.0061) | 0.300 | 0.601 | 0.0354 |
| 0.5 | 300 | 0.0036 (0.0035) | 0.0036 (0.0035) | 0.300 | 0.599 | 0.0211 |
| 0.5 | 1000 | 0.0019 (0.0019) | 0.0019 (0.0019) | 0.300 | 0.600 | 0.0116 |
| 0.5 | 3000 | 0.0011 (0.0011) | 0.0011 (0.0011) | 0.300 | 0.600 | 0.0066 |
| 0.9 | 30 | 0.0270 (0.0238) | 0.0098 (0.0094) | 0.300 | 0.841 | 0.0321 |
| 0.9 | 100 | 0.0133 (0.0130) | 0.0054 (0.0052) | 0.300 | 0.840 | 0.0173 |
| 0.9 | 300 | 0.0076 (0.0075) | 0.0030 (0.0030) | 0.300 | 0.840 | 0.0100 |
| 0.9 | 1000 | 0.0040 (0.0041) | 0.0017 (0.0016) | 0.300 | 0.840 | 0.0055 |
| 0.9 | 3000 | 0.0024 (0.0024) | 0.0010 (0.0009) | 0.300 | 0.840 | 0.0033 |

True total is 0.300. The joint fit is unbiased at every correlation (0.300). As correlation rises from 0 to 0.9 at n = 30, one cause's sd grows from 0.0095 to 0.0270 (2.8 times) while the total's sd falls from 0.0172 to 0.0098; at correlation 0.9 one cause wobbles 2.8 times as much as the total. Both match the formulas to within sampling error (rows agree to 2 to 3 digits, largest gap 13% at n = 30, correlation 0.9 for one cause, shrinking with n). The stacked single-cause total is wrong by a factor of 2.8 at correlation 0.9 (0.84 against 0.30) at every n from 30 to 3,000, while its spread shrinks from 0.032 to 0.003: more data makes the wrong answer more certain. (At n = 30 its spread, 0.032, is wider than the joint total's, 0.0098.)

## E6. Edge case: reasons that pull against each other (k = 3, effects 0.10, continuous; 20 seeds x 100,000 cases)
| correlation | measured ratio (sd) | 1 + (k-1) r |
|---|---|---|
| -0.45 | 0.100 (0.001) | 0.100 |
| -0.40 | 0.200 (0.001) | 0.200 |
| -0.25 | 0.499 (0.002) | 0.500 |
| -0.10 | 0.801 (0.004) | 0.800 |

Largest deviation from the formula 0.0006. With negatively related reasons stacking **undercorrects**: at correlation minus 0.40 the stacked haircuts come to 0.200 of the true total (0.06 against 0.30). The rule can therefore be wrong in the other direction, and it predicted it. (k = 3 requires correlation above minus 0.5.) Added after the PROOF review (`PROOF-REVIEW-READ-ALOUD.md`); no earlier experiment changed (results for E1 to E5 compared before and after: identical).

## What the film can say, and what it cannot
- **Can say (model):** negatively related reasons make stacking undercorrect (E6: 0.06 against 0.30 at minus 0.40); separately measured haircuts for correlated causes add up to 1 + (k-1) r times the true total (equal correlation; 1'Ca / 1'a in general); equal or unequal effects; continuous or present/absent causes; the factor was measured, not assumed. A joint fit recovers the total unbiased; each cause's share wobbles more as correlation rises while the total wobbles less; a stacked estimate stays wrong at every sample size tested while its spread shrinks (more data, more certainty in the wrong answer).
- **Cannot say:** that real haircuts are measured one cause at a time, that real causes are correlated by any amount, or anything about a real deal, firm or forecaster. The pricing table is a simulated rule on simulated deals.
- **Hook numbers (from the run of record, k = 3, effects 0.10):** continuous causes at correlation 0.50 stack to 2.00 times the true correction (measured 1.90 at 0.45 and 2.20 at 0.60 either side); present/absent causes at measured correlation 0.41: 42.4% of deals worth 10% above their price accepted, against 97.2% for the true effects. Fix the exact hook figure when the film's own script (one-file build) is final.
