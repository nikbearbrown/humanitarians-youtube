#!/usr/bin/env python3
"""hidden_drivers.py -- "Can AI Find a Market's Hidden Drivers?" (Boopesh M.).
Backfill: week covered 20-26 Dec 2026 (week 11); built 28 Dec 2026, New York time.

SYNTHETIC MARKET. Not real data. numpy only (seed-locked, single-threaded BLAS).

Question: stock returns move together because a few hidden forces push many stocks at once.
Can principal component analysis (PCA), an unsupervised method that sees only the returns,
find those hidden drivers? And is what it finds useful out of sample?

Market (daily returns in percent): N = 50 stocks, 10 years of 252 days, three hidden drivers
    r_it = b_i1 f_1t + b_i2 f_2t + b_i3 f_3t + e_it
  driver 1 "the whole market":  sd 1.0% a day, loadings b_i1 ~ 1.0 + 0.3 z  (all stocks, mostly ~1)
  driver 2 "a sector":          sd 0.7% a day, loadings +0.8 for stocks 1-25, -0.8 for stocks 26-50,
                                plus 0.2 z (one group gains when the other loses)
  driver 3 "interest rates":    sd 0.5% a day, loadings 0.6 z (some stocks gain, some lose)
  own noise e_it:               sd uniform between 1.0% and 2.0% a day, per stock
Drivers and noise are independent normal draws. Because we built it, the true drivers and
every stock's true exposure to them are known.

First 5 years = learning half, last 5 years = test half. PCA is fitted on the learning half
only (covariance of demeaned returns; components ranked by the variance they explain).

Measures:
  1. share of day-to-day movement (total variance) explained by the top components, learning
     half, against the true share implied by the model; and the share the learned top three
     capture on the test half;
  2. on the test half: correlation of each learned component's daily score with each true driver
     (sign ignored), and how well the top three together rebuild each driver (a linear mix fitted
     on the learning half, scored on the test half);
  3. a practical use: a portfolio of 10 stocks (stocks 1-10, all in the same sector group), equal
     weights. Risk = standard deviation of its daily return on the test half. Hedges, all set up on
     the learning half: none; market-only (short beta x the equal-weight index of all 50, beta
     by least squares); PCA (remove the portfolio's exposure to the top k learned components,
     k = 1..10: w_h = w - V_k V_k' w); and, for reference, the same projection hedge with the TRUE
     exposures (w - B (B'B)^-1 B' w), which needs the truth. Note: a projection hedge also trims the
     held stocks' weights, so hedging with more components keeps shrinking the position; the k > 3
     numbers are not a test of "more drivers" (see run.log);
  4. limits: shorter learning windows (21, 63, 126, 252 and 1,260 days, the days just before the
     test half); twice the noise; components beyond the third (share, test-half stability,
     hedging with 4, 5 or 10);
  5. the same on 200 more markets (seeds SEED+1 .. SEED+200: new exposures, noise levels and days).

Writes code/results.json and code/run.log (no timestamps, so two runs are identical).
"""
import os

os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"

import json  # noqa: E402
import platform  # noqa: E402
import sys  # noqa: E402
from pathlib import Path  # noqa: E402

import numpy as np  # noqa: E402

HERE = Path(__file__).resolve().parent
SEED = 20261228
N = 50
YEAR = 252
LEARN_Y, TEST_Y = 5, 5
K = 3
DRIVERS = ["the whole market", "a sector", "interest rates"]
FACTOR_SD = np.array([1.0, 0.7, 0.5])
NOISE_LO, NOISE_HI = 1.0, 2.0
PORT = list(range(10))                     # stocks 1-10 (0-based 0..9), equal weights
WINDOWS = [21, 63, 126, 252, LEARN_Y * YEAR]
KMAX = 10
MARKETS = 200
LOG = []


def log(s=""):
    print(s)
    LOG.append(s)


def r4(x):
    return float(round(float(x), 4))


def r6(x):
    return float(round(float(x), 6))


# ---------------------------------------------------------------- the market
def build(seed, noise_mult=1.0):
    rng = np.random.default_rng(seed)
    B = np.empty((N, K))
    B[:, 0] = 1.0 + 0.3 * rng.standard_normal(N)
    B[:, 1] = np.where(np.arange(N) < N // 2, 0.8, -0.8) + 0.2 * rng.standard_normal(N)
    B[:, 2] = 0.6 * rng.standard_normal(N)
    noise_sd = rng.uniform(NOISE_LO, NOISE_HI, N) * noise_mult
    T = (LEARN_Y + TEST_Y) * YEAR
    F = rng.standard_normal((T, K)) * FACTOR_SD
    E = rng.standard_normal((T, N)) * noise_sd
    R = F @ B.T + E
    return {"B": B, "noise_sd": noise_sd, "F": F, "E": E, "R": R}


def true_share(B, noise_sd):
    sysv = float(np.trace(B @ np.diag(FACTOR_SD ** 2) @ B.T))
    return sysv / (sysv + float(np.sum(noise_sd ** 2)))


# ---------------------------------------------------------------- PCA
def pca(X):
    """Eigenvectors (columns) and eigenvalues of the covariance of X, largest first.
    Sign: each component's loadings sum to a positive number (the largest-|loading| entry
    positive if the sum is ~0), so the output does not depend on the solver's sign."""
    Xc = X - X.mean(0)
    S = Xc.T @ Xc / (len(X) - 1)
    w, V = np.linalg.eigh(S)
    o = np.argsort(w)[::-1]
    w, V = w[o], V[:, o]
    for k in range(V.shape[1]):
        s = V[:, k].sum()
        if abs(s) < 1e-9:
            s = V[np.argmax(np.abs(V[:, k])), k]
        if s < 0:
            V[:, k] = -V[:, k]
    return w, V


def corr(a, b):
    return float(np.corrcoef(a, b)[0, 1])


def match(V, learn, test, F_learn, F_test, k=K):
    """|corr| of learned component scores with the true drivers on the test half (k x K), and the
    'rebuild' correlation: each driver regressed on the top-k scores (learning half), scored on test."""
    S_l = (learn - learn.mean(0)) @ V[:, :k]
    S_t = (test - learn.mean(0)) @ V[:, :k]
    C = np.array([[abs(corr(S_t[:, i], F_test[:, j])) for j in range(K)] for i in range(k)])
    rebuild = []
    for j in range(K):
        A = np.column_stack([np.ones(len(S_l)), S_l])
        coef = np.linalg.lstsq(A, F_learn[:, j], rcond=None)[0]
        pred = np.column_stack([np.ones(len(S_t)), S_t]) @ coef
        rebuild.append(corr(pred, F_test[:, j]))
    return C, rebuild


def hedges(m, V, learn, test, nl):
    """Test-half daily risk (sd, % a day) of the 10-stock portfolio under each hedge."""
    w = np.zeros(N)
    w[PORT] = 1.0 / len(PORT)
    rp_t = test @ w
    out = {"none": float(np.std(rp_t, ddof=1))}
    idx_l, idx_t = learn.mean(1), test.mean(1)
    rp_l = learn @ w
    beta = float(np.cov(rp_l, idx_l, ddof=1)[0, 1] / np.var(idx_l, ddof=1))
    out["market_only"] = float(np.std(rp_t - beta * idx_t, ddof=1))
    out["market_beta"] = beta
    pcs = []
    for k in range(1, KMAX + 1):
        Vk = V[:, :k]
        wh = w - Vk @ (Vk.T @ w)
        pcs.append(float(np.std(test @ wh, ddof=1)))
    out["pca_k"] = pcs                                   # k = 1..KMAX
    out["pca3"] = pcs[K - 1]
    # the same kind of hedge with the TRUE exposures (needs the truth): remove the portfolio's exposure
    # to the three true drivers with the smallest change to its weights. What is left is own noise.
    B = m["B"]
    w_true = w - B @ np.linalg.solve(B.T @ B, B.T @ w)
    out["true_exposure"] = float(np.std(test @ w_true, ddof=1))
    out["own_noise_unhedged"] = float(np.std(m["E"][nl:] @ w, ddof=1))   # the 10 stocks' own noise, as held
    drop = {key: 1 - out[key] / out["none"] for key in ("market_only", "pca3", "true_exposure")}
    drop["pca_k"] = [1 - v / out["none"] for v in pcs]
    out["risk_drop"] = drop
    return out


def analyse(seed, noise_mult=1.0, detail=False):
    m = build(seed, noise_mult)
    R, F, B = m["R"], m["F"], m["B"]
    nl = LEARN_Y * YEAR
    learn, test = R[:nl], R[nl:]
    F_l, F_t = F[:nl], F[nl:]
    w, V = pca(learn)
    share = w / w.sum()
    # test-half share captured by the learned top three
    Xt = test - test.mean(0)
    tot_t = float(np.sum(Xt.var(0, ddof=1)))
    cap_t = float(np.sum(((Xt @ V[:, :K]).var(0, ddof=1))))
    C, rebuild = match(V, learn, test, F_l, F_t)
    hd = hedges(m, V, learn, test, nl)
    # stability: PCA again on the test half alone; |cosine| between learned and re-learned loadings
    _, Vt = pca(test)
    stab = [float(abs(V[:, k] @ Vt[:, k])) for k in range(KMAX)]
    # beyond three: the 4th component's best |corr| with any true driver on the test half
    C10, _ = match(V, learn, test, F_l, F_t, k=KMAX)
    res = {"seed": seed, "noise_mult": noise_mult,
           "true_share": true_share(B, m["noise_sd"]),
           "share_learn": share[:KMAX].tolist(), "top3_share_learn": float(share[:K].sum()),
           "share_rest_mean": float(share[K:].mean()),
           "top3_share_test": cap_t / tot_t,
           "corr": C.tolist(), "best_driver": [int(np.argmax(C[i])) for i in range(K)],
           "corr_diag": [float(C[i, i]) for i in range(K)],
           "rebuild": rebuild,
           "beyond3_best_corr": [float(C10[k].max()) for k in range(K, KMAX)],
           "stability": stab, "hedge": hd}
    # shorter learning windows: the last L days before the test half
    win = {}
    for L in WINDOWS:
        wl, VL = pca(learn[-L:])
        CL, rbL = match(VL, learn[-L:], test, F_l[-L:], F_t)
        hL = hedges(m, VL, learn[-L:], test, nl)
        win[str(L)] = {"corr_diag": [float(CL[i, i]) for i in range(K)],
                       "best_corr": [float(CL[:, j].max()) for j in range(K)],
                       "rebuild": rbL, "pca3_drop": hL["risk_drop"]["pca3"],
                       "market_only_drop": hL["risk_drop"]["market_only"],
                       "top3_share": float(wl[:K].sum() / wl.sum())}
    res["windows"] = win
    if detail:
        res["_m"], res["_V"], res["_w"] = m, V, w
    return res


def main():
    log("Can AI Find a Market's Hidden Drivers? -- SYNTHETIC market (not real data)")
    log(f"python {platform.python_version()}  numpy {np.__version__}")
    log(f"seed {SEED}; {N} stocks; 3 hidden drivers (sd {FACTOR_SD.tolist()} % a day) + own noise "
        f"(sd {NOISE_LO}-{NOISE_HI}); {LEARN_Y} years learn + {TEST_Y} years test ({YEAR} days a year)")
    results = {"synthetic": True, "seed": SEED,
               "params": {"stocks": N, "drivers": DRIVERS, "factor_sd": FACTOR_SD.tolist(),
                          "noise_sd_range": [NOISE_LO, NOISE_HI], "days_per_year": YEAR,
                          "learn_years": LEARN_Y, "test_years": TEST_Y, "portfolio_stocks": len(PORT),
                          "windows_days": WINDOWS, "kmax": KMAX, "markets": MARKETS,
                          "loadings_recipe": {"market": "1.0 + 0.3 z", "sector": "+0.8 (stocks 1-25) / "
                                              "-0.8 (26-50) + 0.2 z", "rates": "0.6 z"}}}

    M = analyse(SEED, detail=True)
    m, V, w = M.pop("_m"), M.pop("_V"), M.pop("_w")
    nl = LEARN_Y * YEAR
    log("")
    log("== main market")
    log(f"   share of total variance, learning half, components 1..10: "
        + " ".join(f"{v:.3f}" for v in M["share_learn"]))
    log(f"   top 3 explain {M['top3_share_learn']:.4f} (true systematic share {M['true_share']:.4f}); "
        f"on the test half the learned top 3 capture {M['top3_share_test']:.4f}; components 4..50 mean "
        f"{M['share_rest_mean']:.4f} each")
    for i in range(K):
        log(f"   component {i + 1}: |corr| with drivers (market, sector, rates) on the test half "
            + " ".join(f"{v:.3f}" for v in M["corr"][i]))
    log(f"   rebuild each driver from the top 3 (fit learn, score test): "
        + " ".join(f"{v:.3f}" for v in M["rebuild"]))
    log(f"   stability (|cos| learned vs re-learned on test), components 1..10: "
        + " ".join(f"{v:.3f}" for v in M["stability"]))
    log(f"   components 4..10, best |corr| with any driver: "
        + " ".join(f"{v:.3f}" for v in M["beyond3_best_corr"]))
    h = M["hedge"]
    log(f"   10-stock portfolio, test-half daily risk: none {h['none']:.4f}%  market-only {h['market_only']:.4f}% "
        f"(beta {h['market_beta']:.3f})  PCA-3 {h['pca3']:.4f}%  true-exposure hedge {h['true_exposure']:.4f}%  "
        f"(own noise as held, unhedged {h['own_noise_unhedged']:.4f}%)")
    log(f"   risk drop vs none: market-only {h['risk_drop']['market_only']:.4f}  PCA-3 {h['risk_drop']['pca3']:.4f}"
        f"  true-exposure {h['risk_drop']['true_exposure']:.4f}")
    log(f"   risk drop with PCA-k, k = 1..10: " + " ".join(f"{v:.4f}" for v in h["risk_drop"]["pca_k"]))
    for L, v in M["windows"].items():
        log(f"   learn on the last {L:>4s} days: diag |corr| " + " ".join(f"{x:.3f}" for x in v["corr_diag"])
            + "  best |corr| per driver " + " ".join(f"{x:.3f}" for x in v["best_corr"])
            + "  rebuild " + " ".join(f"{x:.3f}" for x in v["rebuild"])
            + f"  PCA-3 drop {v['pca3_drop']:.4f}  market-only drop {v['market_only_drop']:.4f}")

    # pictures for the scenes (rounded)
    B = m["B"]
    Rl = m["R"]
    cum = np.cumsum(Rl, axis=0)[::5]                 # cumulative % moves, every 5th day, 10 years
    picture = {"cum_every5": [[r4(x) for x in row] for row in cum.T.tolist()],   # stock x time
               "true_loadings": [[r4(x) for x in B[:, j]] for j in range(K)],
               "learned_loadings": [[r4(x) for x in V[:, k]] for k in range(KMAX)],
               "noise_sd": [r4(x) for x in m["noise_sd"]],
               "test_scores_first120": [[r4(x) for x in ((m["R"][nl:nl + 120] - m["R"][:nl].mean(0)) @ V[:, k])]
                                        for k in range(K)],
               "test_drivers_first120": [[r4(x) for x in m["F"][nl:nl + 120, j]] for j in range(K)]}
    M["picture"] = picture
    results["main"] = M

    noisy = analyse(SEED, noise_mult=2.0)
    log("")
    log("== same seed, own noise x2")
    log(f"   top 3 share {noisy['top3_share_learn']:.4f} (true {noisy['true_share']:.4f}); diag |corr| "
        + " ".join(f"{v:.3f}" for v in noisy["corr_diag"]) + "; rebuild "
        + " ".join(f"{v:.3f}" for v in noisy["rebuild"])
        + f"; PCA-3 drop {noisy['hedge']['risk_drop']['pca3']:.4f} market-only "
          f"{noisy['hedge']['risk_drop']['market_only']:.4f} true-exposure {noisy['hedge']['risk_drop']['true_exposure']:.4f}")
    results["main_noise_x2"] = noisy

    for nm in (1.0, 2.0):
        rows = [analyse(SEED + i, noise_mult=nm) for i in range(1, MARKETS + 1)]
        A = lambda f: np.array([f(x) for x in rows])  # noqa: E731
        hd = lambda x: x["hedge"]["risk_drop"]  # noqa: E731
        summ = {"markets": MARKETS, "noise_mult": nm,
                "top3_share_learn_mean": float(A(lambda x: x["top3_share_learn"]).mean()),
                "true_share_mean": float(A(lambda x: x["true_share"]).mean()),
                "share_gap_mean": float(A(lambda x: x["top3_share_learn"] - x["true_share"]).mean()),
                "share_gap_absmax": float(np.abs(A(lambda x: x["top3_share_learn"] - x["true_share"])).max()),
                "top3_share_test_mean": float(A(lambda x: x["top3_share_test"]).mean()),
                "corr_diag_median": np.median(A(lambda x: x["corr_diag"]), 0).tolist(),
                "corr_diag_min": A(lambda x: x["corr_diag"]).min(0).tolist(),
                "best_driver_is_own": [int(sum(x["best_driver"][i] == i for x in rows)) for i in range(K)],
                "rebuild_median": np.median(A(lambda x: x["rebuild"]), 0).tolist(),
                "rebuild_min": A(lambda x: x["rebuild"]).min(0).tolist(),
                "stability_median": np.median(A(lambda x: x["stability"]), 0).tolist(),
                "beyond3_best_corr_median": float(np.median(A(lambda x: x["beyond3_best_corr"][0]))),
                "drop_mean": {k: float(A(lambda x: hd(x)[k]).mean()) for k in ("market_only", "pca3",
                                                                             "true_exposure")},
                "top3_above_true": int(sum(x["top3_share_learn"] > x["true_share"] for x in rows)),
                "pca3_within_2pts_of_true_exposure": int(sum(abs(hd(x)["pca3"] - hd(x)["true_exposure"]) < 0.02
                                                             for x in rows)),
                "drop_pca_k_mean": A(lambda x: hd(x)["pca_k"]).mean(0).tolist(),
                "pca3_beats_market_only": int(sum(hd(x)["pca3"] > hd(x)["market_only"] for x in rows)),
                "pca10_beats_pca3": int(sum(hd(x)["pca_k"][9] > hd(x)["pca3"] for x in rows)),
                "pca4_beats_pca3": int(sum(hd(x)["pca_k"][3] > hd(x)["pca3"] for x in rows)),
                "windows": {str(L): {"corr_diag_median": np.median(A(lambda x: x["windows"][str(L)]["corr_diag"]),
                                                                   0).tolist(),
                                     "best_corr_median": np.median(A(lambda x: x["windows"][str(L)]["best_corr"]),
                                                                   0).tolist(),
                                     "rebuild_median": np.median(A(lambda x: x["windows"][str(L)]["rebuild"]),
                                                                 0).tolist(),
                                     "pca3_drop_mean": float(A(lambda x: x["windows"][str(L)]["pca3_drop"]).mean()),
                                     "market_only_drop_mean": float(
                                         A(lambda x: x["windows"][str(L)]["market_only_drop"]).mean()),
                                     "pca3_beats_market_only": int(sum(
                                         x["windows"][str(L)]["pca3_drop"] > x["windows"][str(L)]["market_only_drop"]
                                         for x in rows))}
                            for L in WINDOWS}}
        log("")
        log(f"== {MARKETS} more markets, own noise x{nm:g}")
        log(f"   top 3 share mean {summ['top3_share_learn_mean']:.4f} vs true {summ['true_share_mean']:.4f} "
            f"(gap mean {summ['share_gap_mean']:+.4f}, |gap| max {summ['share_gap_absmax']:.4f}; above true in "
            f"{summ['top3_above_true']}/{MARKETS}); test-half "
            f"capture {summ['top3_share_test_mean']:.4f}")
        log("   diag |corr| median " + " ".join(f"{v:.3f}" for v in summ["corr_diag_median"]) + "  min "
            + " ".join(f"{v:.3f}" for v in summ["corr_diag_min"])
            + f"  (component i best matches driver i in {summ['best_driver_is_own']})")
        log("   rebuild median " + " ".join(f"{v:.3f}" for v in summ["rebuild_median"]) + "  min "
            + " ".join(f"{v:.3f}" for v in summ["rebuild_min"]))
        log("   stability median, components 1..10: " + " ".join(f"{v:.3f}" for v in summ["stability_median"])
            + f"; component 4 best |corr| with a driver, median {summ['beyond3_best_corr_median']:.3f}")
        log(f"   risk drop mean: market-only {summ['drop_mean']['market_only']:.4f}  PCA-3 "
            f"{summ['drop_mean']['pca3']:.4f}  true-exposure {summ['drop_mean']['true_exposure']:.4f}; PCA-3 within 2 "
            f"points of true-exposure in {summ['pca3_within_2pts_of_true_exposure']}/{MARKETS}; PCA-3 beats "
            f"market-only in {summ['pca3_beats_market_only']}/{MARKETS}; PCA-4 beats PCA-3 in "
            f"{summ['pca4_beats_pca3']}, PCA-10 beats PCA-3 in {summ['pca10_beats_pca3']}")
        log("   risk drop mean by k = 1..10: " + " ".join(f"{v:.4f}" for v in summ["drop_pca_k_mean"]))
        for L, v in summ["windows"].items():
            log(f"   learn {L:>4s} days: diag |corr| median " + " ".join(f"{x:.3f}" for x in v["corr_diag_median"])
                + "  rebuild median " + " ".join(f"{x:.3f}" for x in v["rebuild_median"])
                + f"  PCA-3 drop {v['pca3_drop_mean']:.4f}  market-only {v['market_only_drop_mean']:.4f}"
                + f"  PCA-3 beats market-only {v['pca3_beats_market_only']}/{MARKETS}")
        results[f"markets_noise{nm:g}"] = {"summary": summ,
                                           "rows": [{k: x[k] for k in ("seed", "true_share", "top3_share_learn",
                                                                       "corr_diag", "rebuild")}
                                                    | {"drop": {k: x["hedge"]["risk_drop"][k]
                                                                for k in ("market_only", "pca3", "true_exposure")}}
                                                    for x in rows]}

    (HERE / "results.json").write_text(json.dumps(results, indent=1) + "\n")
    (HERE / "run.log").write_text("\n".join(LOG) + "\n")


if __name__ == "__main__":
    sys.exit(main())
