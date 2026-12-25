#!/usr/bin/env python3
"""Week 36 topic video: stacked haircuts. Own model, own numbers, seeded.

Model: log overstatement  L = sum_i a_i * x_i + eps,  eps ~ N(0, 0.05^2).
A "haircut" for cause i is measured the way it is in practice: on its own,
from past cases, ignoring the other causes. Stacking = adding the single-cause
haircuts. The joint fit estimates all causes together.

Everything printed is written to results.json; MEASUREMENTS.md is built from it.
"""
import json
import sys
import numpy as np

SIG = 0.05                      # noise sd of log overstatement
OUT = sys.argv[1] if len(sys.argv) > 1 else "results.json"


def equicorr(k, r):
    C = np.full((k, k), float(r))
    np.fill_diagonal(C, 1.0)
    return C


def draw_continuous(rng, n, C):
    return rng.multivariate_normal(np.zeros(len(C)), C, size=n, method="cholesky")


def draw_binary(rng, n, C):
    """Present/absent exposures, prevalence 0.5, from a latent Gaussian."""
    Z = rng.multivariate_normal(np.zeros(len(C)), C, size=n, method="cholesky")
    return (Z > 0).astype(float)


def outcome(rng, X, a):
    return (X * a).sum(axis=1) + rng.normal(0.0, SIG, len(X))


def single_slopes(X, L):
    """Slope of L on each column alone (covariance / variance)."""
    Xc = X - X.mean(axis=0)
    Lc = L - L.mean()
    return (Xc * Lc[:, None]).mean(axis=0) / (Xc ** 2).mean(axis=0)


def single_slopes_polyfit(X, L):
    return np.array([np.polyfit(X[:, i], L, 1)[0] for i in range(X.shape[1])])


def joint_slopes(X, L):
    A = np.column_stack([X, np.ones(len(X))])
    beta = np.linalg.lstsq(A, L, rcond=None)[0]
    return beta[:-1]


def mean_offdiag(X):
    k = X.shape[1]
    R = np.corrcoef(X, rowvar=False)
    return (R.sum() - k) / (k * (k - 1))


res = {"sigma": SIG}

# ---------------------------------------------------------------- E1
# Equal effects 0.10, continuous exposures. Ratio = stacked / true total.
# Deal of interest: every cause at +1 sd (continuous), so true total = sum(a).
E1 = []
N1, SEEDS1 = 100_000, 20
for k in (2, 3, 4, 5, 6):
    a = np.full(k, 0.10)
    for r in (0.0, 0.15, 0.30, 0.45, 0.60, 0.75, 0.90):
        ratios = []
        for s in range(SEEDS1):
            rng = np.random.default_rng(1000 * k + int(r * 100) + 7919 * s)
            X = draw_continuous(rng, N1, equicorr(k, r))
            L = outcome(rng, X, a)
            ratios.append(single_slopes(X, L).sum() / a.sum())
        E1.append({"k": k, "r": r, "ratio_mean": float(np.mean(ratios)),
                   "ratio_sd": float(np.std(ratios, ddof=1)),
                   "theory": 1 + (k - 1) * r})
res["E1_equal_effects_continuous"] = E1

# ---------------------------------------------------------------- E2
# Unequal effects, equal correlation: same factor expected.
# And an unequal correlation matrix: ratio = 1' C a / 1' a.
E2 = []
for a in ([0.20, 0.10, 0.05], [0.30, 0.02, 0.02, 0.01], [0.15, 0.15, 0.05, 0.05, 0.02]):
    a = np.array(a)
    k = len(a)
    for r in (0.3, 0.6):
        ratios = []
        for s in range(SEEDS1):
            rng = np.random.default_rng(500 + 31 * s + k)
            X = draw_continuous(rng, N1, equicorr(k, r))
            L = outcome(rng, X, a)
            ratios.append(single_slopes(X, L).sum() / a.sum())
        E2.append({"kind": "equal-correlation", "effects": a.tolist(), "r": r,
                   "ratio_mean": float(np.mean(ratios)),
                   "ratio_sd": float(np.std(ratios, ddof=1)),
                   "theory": 1 + (k - 1) * r})
# unequal correlation matrix (fixed, positive definite)
Cu = np.array([[1.0, 0.7, 0.2],
               [0.7, 1.0, 0.4],
               [0.2, 0.4, 1.0]])
a = np.array([0.20, 0.10, 0.05])
ratios = []
for s in range(SEEDS1):
    rng = np.random.default_rng(900 + s)
    X = draw_continuous(rng, N1, Cu)
    L = outcome(rng, X, a)
    ratios.append(single_slopes(X, L).sum() / a.sum())
E2.append({"kind": "unequal-correlation-matrix", "effects": a.tolist(),
           "corr": Cu.tolist(), "ratio_mean": float(np.mean(ratios)),
           "ratio_sd": float(np.std(ratios, ddof=1)),
           "theory": float(np.ones(3) @ Cu @ a / a.sum())})
res["E2_unequal"] = E2

# ---------------------------------------------------------------- E3
# Binary present/absent exposures (prevalence 0.5), k = 3, equal effects.
# Single-cause haircut = mean L when present - mean L when absent.
# Deal of interest: all three present, true total = sum(a).
E3 = []
k, a = 3, np.full(3, 0.10)
for rl in (0.0, 0.3, 0.6, 0.9):
    ratios, rb = [], []
    for s in range(SEEDS1):
        rng = np.random.default_rng(3000 + int(rl * 100) + 17 * s)
        X = draw_binary(rng, N1, equicorr(k, rl))
        L = outcome(rng, X, a)
        ratios.append(single_slopes(X, L).sum() / a.sum())
        rb.append(mean_offdiag(X))
    rbm = float(np.mean(rb))
    E3.append({"latent_r": rl, "binary_r_measured": rbm,
               "ratio_mean": float(np.mean(ratios)),
               "ratio_sd": float(np.std(ratios, ddof=1)),
               "theory_from_measured_r": 1 + (k - 1) * rbm})
res["E3_binary"] = E3

# ---------------------------------------------------------------- E4
# Pricing consequence. Binary causes, k = 3, effects 0.10. Historical set of
# 5,000 past deals gives the haircuts. New deals: price = true value / 1.10
# (a deal worth 10% more than its price, so it SHOULD be accepted). The buyer
# sees estimate = value * exp(L) and divides by exp(haircut).
# Accept if corrected estimate >= price. Share of these good deals accepted.
E4 = []
HIST, NEW, SEEDS4 = 5_000, 50_000, 200
for rl in (0.0, 0.3, 0.6, 0.9):
    acc = {"no_haircut": [], "stacked": [], "joint": [], "oracle": []}
    for s in range(SEEDS4):
        rng = np.random.default_rng(7000 + int(rl * 100) + 13 * s)
        C = equicorr(k, rl)
        Xh = draw_binary(rng, HIST, C)
        Lh = outcome(rng, Xh, a)
        stk = single_slopes(Xh, Lh)
        jnt = joint_slopes(Xh, Lh)
        Xn = draw_binary(rng, NEW, C)
        Ln = outcome(rng, Xn, a)
        gain = np.log(1.10)             # log(value / price)
        # corrected log(estimate/price) = gain + Ln - haircut
        for name, hc in (("no_haircut", np.zeros(k)), ("stacked", stk),
                         ("joint", jnt), ("oracle", a)):
            acc[name].append(float(np.mean(gain + Ln - Xn @ hc >= 0.0)))
    E4.append({"latent_r": rl, **{n: [float(np.mean(v)), float(np.std(v, ddof=1))]
                                  for n, v in acc.items()}})
res["E4_pricing_binary"] = E4

# ---------------------------------------------------------------- E5 (B)
# Joint fit: spread of each cause's estimate vs spread of the sum.
# Continuous exposures, k = 3, equal effects; theory from sigma^2/n * C^-1.
E5 = []
k, a = 3, np.full(3, 0.10)
SEEDS5 = 1000
for r in (0.0, 0.5, 0.9):
    C = equicorr(k, r)
    Ci = np.linalg.inv(C)
    for n in (30, 100, 300, 1000, 3000):
        each, tot, stk = [], [], []
        for s in range(SEEDS5):
            rng = np.random.default_rng(11000 + int(r * 100) + 101 * n + s)
            X = draw_continuous(rng, n, C)
            L = outcome(rng, X, a)
            jb = joint_slopes(X, L)
            each.append(jb)
            tot.append(jb.sum())
            stk.append(single_slopes(X, L).sum())
        each = np.array(each)
        E5.append({"r": r, "n": n,
                   "sd_one_cause": float(each[:, 0].std(ddof=1)),
                   "sd_total_joint": float(np.std(tot, ddof=1)),
                   "sd_total_stacked_single": float(np.std(stk, ddof=1)),
                   "mean_total_joint": float(np.mean(tot)),
                   "mean_total_stacked_single": float(np.mean(stk)),
                   "theory_sd_one_cause": float(SIG * np.sqrt(Ci[0, 0] / n)),
                   "theory_sd_total_joint": float(SIG * np.sqrt(np.ones(k) @ Ci @ np.ones(k) / n))})
res["E5_joint_fit"] = E5

# ---------------------------------------------------------------- E6
# Edge case: causes that pull against each other (negative correlation).
# The rule 1 + (k-1) r predicts stacking UNDERcorrects (ratio below 1).
# k = 3, equal effects 0.10, continuous exposures. (k = 3 needs r > -0.5.)
E6 = []
k, a = 3, np.full(3, 0.10)
for r in (-0.45, -0.40, -0.25, -0.10):
    ratios = []
    for s in range(SEEDS1):
        rng = np.random.default_rng(15000 + int(abs(r) * 100) + 23 * s)
        X = draw_continuous(rng, N1, equicorr(k, r))
        L = outcome(rng, X, a)
        ratios.append(single_slopes(X, L).sum() / a.sum())
    E6.append({"r": r, "ratio_mean": float(np.mean(ratios)),
               "ratio_sd": float(np.std(ratios, ddof=1)),
               "theory": 1 + (k - 1) * r})
res["E6_negative_correlation"] = E6

# ---------------------------------------------------------------- checks
chk = {}
# 1. r = 0 gives ratio ~1 for every k
chk["r0_ratio_range"] = [min(e["ratio_mean"] for e in E1 if e["r"] == 0.0),
                         max(e["ratio_mean"] for e in E1 if e["r"] == 0.0)]
# 2. closed form agrees with simulation across the E1 grid
chk["E1_max_abs_dev_from_theory"] = max(abs(e["ratio_mean"] - e["theory"]) for e in E1)
chk["E6_max_abs_dev_from_theory"] = max(abs(e["ratio_mean"] - e["theory"]) for e in E6)
chk["E1_max_dev_in_sd_units"] = max(abs(e["ratio_mean"] - e["theory"]) /
                                    (e["ratio_sd"] / np.sqrt(SEEDS1)) for e in E1)
# 3. two independent implementations of the single-cause slope agree
rng = np.random.default_rng(42)
Xc = draw_continuous(rng, 20_000, equicorr(3, 0.5))
Lc = outcome(rng, Xc, np.full(3, 0.10))
chk["slope_impl_max_diff"] = float(np.abs(single_slopes(Xc, Lc) -
                                          single_slopes_polyfit(Xc, Lc)).max())
# 4. stability across seed sets: re-run one cell on a different seed family
alt = []
for s in range(SEEDS1):
    rng = np.random.default_rng(999_999 + s)
    X = draw_continuous(rng, N1, equicorr(3, 0.5))
    L = outcome(rng, X, np.full(3, 0.10))
    alt.append(single_slopes(X, L).sum() / 0.30)
chk["alt_seed_set_k3_r0.5"] = [float(np.mean(alt)), float(np.std(alt, ddof=1))]
res["checks"] = chk

with open(OUT, "w") as f:
    json.dump(res, f, indent=1)
print("wrote", OUT)
print(json.dumps(chk, indent=1))
