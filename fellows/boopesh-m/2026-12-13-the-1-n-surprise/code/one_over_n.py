#!/usr/bin/env python3
"""one_over_n.py -- "The 1/N Surprise" (Boopesh M.; week covered 6-12 Dec 2026; code written 7 Dec 2026).

SYNTHETIC MARKET. Not real data. numpy only, seed-locked, single-threaded BLAS.

Question: a portfolio optimiser that learns its weights from data (the sample
mean-variance "tangency" portfolio) versus simply splitting the money equally
(1/N), in a market whose true means and covariances we set ourselves.

Market (main scenario): 10 assets, monthly excess returns, i.i.d. normal.
  true average excess return: 1%, 2%, ..., 10% a year
  volatility: 20% a year for every asset
  correlation: 0.5 between every pair
With these numbers the true best mix (tangency portfolio) has exactly twice the
Sharpe ratio of 1/N. DeMiguel, Garlappi & Uppal (RFS 2009, Section 4) calibrate
their Figure 1 the same way ("the Sharpe ratio for the 1/N strategy is about half
of that for the in-sample mean-variance strategy").

For each estimation window M (months) and each of 1,000 simulated histories:
  1. draw M months of returns from the true market;
  2. estimate the means and the covariance matrix from those M months;
  3. optimiser weights w = inv(Sigma_hat) mu_hat / |1' inv(Sigma_hat) mu_hat|
     (the paper's eqs. 1 and 3: tangency weights, direction kept);
  4. score it out of sample with the TRUE parameters:
       Sharpe(w) = w'mu / sqrt(w' Sigma w)   (annualised x sqrt(12)),
     i.e. what the chosen weights earn per unit of risk on new months from the
     same market; compare with 1/N and with the true optimum;
  5. check: also draw 120 new months and compute the realised Sharpe ratios.

A second scenario ("smaller edge") halves the spread of the true means
(3.25%, 3.75%, ..., 7.75% a year; same average, risk and correlation).

Also: Proposition 1 of the paper (critical window, CEQ criterion) is implemented
and checked against every number the paper states for its Figure 1, then applied
to this synthetic market.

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
SEED = 20261207
N = 10
VOL = 0.20            # annual, every asset
RHO = 0.5             # every pair
H = 1000              # simulated histories per window
TEST = 120            # months of new data for the realised-Sharpe check
CHUNK = 50
WINDOWS = [60, 90, 120, 150, 180, 210, 240, 300, 360, 480, 600, 720, 960, 1200, 1320, 1440, 1560, 1680, 1800, 2400, 3600, 6000]
SCENARIOS = {
    "main": np.arange(1, 11) / 100.0,                      # 1% ... 10% a year
    "smaller_edge": (3.25 + 0.5 * np.arange(10)) / 100.0,   # 3.25% ... 7.75% a year
}
ANN = np.sqrt(12.0)
LOG = []


def log(s=""):
    print(s)
    LOG.append(s)


def market(mu_annual):
    mu = mu_annual / 12.0
    corr = np.full((N, N), RHO)
    np.fill_diagonal(corr, 1.0)
    sigma = corr * VOL ** 2 / 12.0
    return mu, sigma


def sharpe(w, mu, sigma):
    """Sharpe ratio(s) of weight vector(s) w (..., N) under the true parameters (monthly)."""
    w = np.atleast_2d(w)
    return (w @ mu) / np.sqrt(np.einsum("hi,ij,hj->h", w, sigma, w))


def true_stats(mu, sigma):
    x = np.linalg.solve(sigma, mu)
    w_opt = x / abs(x.sum())
    one = np.ones(N)
    s_opt = float(np.sqrt(mu @ x))
    s_ew = float(one @ mu / np.sqrt(one @ sigma @ one))
    return w_opt, s_opt, s_ew


def run_window(mu, sigma, M, scen_id, keep_example=False):
    rng = np.random.default_rng(np.random.SeedSequence([SEED, scen_id, M]))
    L = np.linalg.cholesky(sigma)
    w_opt, _, _ = true_stats(mu, sigma)
    w_ew = np.full(N, 1.0 / N)
    sr = np.empty(H)
    real_mv, real_ew, real_opt = np.empty(H), np.empty(H), np.empty(H)
    wmax, gross = np.empty(H), np.empty(H)
    mu_err = np.empty((H, N))
    weights = np.empty((H, N))
    for h0 in range(0, H, CHUNK):
        h = min(CHUNK, H - h0)
        R = rng.standard_normal((h, M + TEST, N)) @ L.T + mu
        est, new = R[:, :M], R[:, M:]
        m = est.mean(axis=1)
        d = est - m[:, None, :]
        cov = np.transpose(d, (0, 2, 1)) @ d / (M - 1)
        x = np.linalg.solve(cov, m[..., None])[..., 0]
        w = x / np.abs(x.sum(axis=1, keepdims=True))
        sl = slice(h0, h0 + h)
        sr[sl] = sharpe(w, mu, sigma)
        weights[sl] = w
        wmax[sl] = np.abs(w).max(axis=1)
        gross[sl] = np.abs(w).sum(axis=1)
        mu_err[sl] = (m - mu) * 12.0
        for arr, ww in ((real_mv, w), (real_ew, np.broadcast_to(w_ew, w.shape)),
                        (real_opt, np.broadcast_to(w_opt, w.shape))):
            r = np.einsum("htn,hn->ht", new, ww)
            arr[sl] = r.mean(axis=1) / r.std(axis=1, ddof=1)
    out = {"sr": sr * ANN, "real_mv": real_mv * ANN, "real_ew": real_ew * ANN,
           "real_opt": real_opt * ANN, "wmax": wmax, "gross": gross}
    if keep_example:
        out["mu_err"] = mu_err
        out["weights"] = weights
    return out


def prop1_critical(n, s_opt, s_ew, m_max=40000):
    """Smallest M with k S*^2 - Sew^2 - h > 0 (DeMiguel, Garlappi & Uppal 2009, Prop. 1 case 3,
    eqs. 25-27); monthly Sharpe ratios."""
    for M in range(n + 5, m_max):
        k = (M / (M - n - 2)) * (2 - M * (M - 2) / ((M - n - 1) * (M - n - 4)))
        hh = n * M * (M - 2) / ((M - n - 1) * (M - n - 2) * (M - n - 4))
        if k * s_opt ** 2 - s_ew ** 2 - hh > 0:
            return M
    return None


def r4(x):
    return float(round(float(x), 4))


def main():
    log("one_over_n.py -- SYNTHETIC market (i.i.d. normal monthly returns). Not real data.")
    log(f"python {platform.python_version()}  numpy {np.__version__}  single-threaded BLAS")
    log(f"seed {SEED}; {N} assets; vol {VOL:.0%}/yr each; correlation {RHO} every pair; "
        f"{H:,} histories per window; {TEST} new months for the realised check")
    results = {"synthetic": True, "seed": SEED,
               "params": {"N": N, "vol_annual": VOL, "rho": RHO, "histories": H, "test_months": TEST,
                          "windows_months": WINDOWS,
                          "sharpe_units": "annualised (monthly x sqrt(12)); excess returns"},
               "scenarios": {}}
    for scen_id, (name, mu_a) in enumerate(SCENARIOS.items()):
        mu, sigma = market(mu_a)
        w_opt, s_opt, s_ew = true_stats(mu, sigma)
        log("")
        log(f"== scenario '{name}': true average excess returns (%/yr) "
            + " ".join(f"{v * 100:g}" for v in mu_a))
        log(f"   true optimum weights (%): " + " ".join(f"{v * 100:.0f}" for v in w_opt))
        log(f"   Sharpe ratio per year: true optimum {s_opt * ANN:.4f} | 1/N {s_ew * ANN:.4f} "
            f"| ratio {s_opt / s_ew:.3f}")
        sc = {"mu_annual": [r4(v) for v in mu_a], "true_weights": [r4(v) for v in w_opt],
              "sharpe_opt": r4(s_opt * ANN), "sharpe_ew": r4(s_ew * ANN),
              "sharpe_opt_monthly": r4(s_opt), "sharpe_ew_monthly": r4(s_ew),
              "edge_ratio": r4(s_opt / s_ew), "windows": []}
        log("   window      mean    median   p10     p90   beats1/N  neg   | realised(120 new months): "
            "mv     1/N    opt   mv>1/N | max|w| gross")
        for M in WINDOWS:
            o = run_window(mu, sigma, M, scen_id, keep_example=(name == "main" and M == 60))
            sr = o["sr"]
            row = {"months": M, "years": M / 12,
                   "mean": r4(sr.mean()), "median": r4(np.median(sr)),
                   "p10": r4(np.percentile(sr, 10)), "p90": r4(np.percentile(sr, 90)),
                   "beat_ew": r4(np.mean(sr > s_ew * ANN)), "negative": r4(np.mean(sr < 0)),
                   "realised_mv": r4(o["real_mv"].mean()), "realised_ew": r4(o["real_ew"].mean()),
                   "realised_opt": r4(o["real_opt"].mean()),
                   "realised_mv_beats_ew": r4(np.mean(o["real_mv"] > o["real_ew"])),
                   "median_max_abs_weight": r4(np.median(o["wmax"])),
                   "median_gross": r4(np.median(o["gross"]))}
            sc["windows"].append(row)
            log(f"   {M:5d} ({M / 12:5.1f}y) {row['mean']:7.4f} {row['median']:7.4f} {row['p10']:7.4f} "
                f"{row['p90']:7.4f}  {row['beat_ew']:6.3f}  {row['negative']:5.3f} |"
                f"   {row['realised_mv']:6.3f} {row['realised_ew']:6.3f} {row['realised_opt']:6.3f}"
                f"  {row['realised_mv_beats_ew']:5.3f} | {row['median_max_abs_weight']:5.2f} "
                f"{row['median_gross']:5.2f}")
            if "weights" in o:
                # the history with the median out-of-sample Sharpe ratio (not hand-picked)
                i = int(np.argsort(sr)[H // 2])
                err = o["mu_err"]
                sc["example_60"] = {
                    "rule": "history whose out-of-sample Sharpe ratio is the median of 1,000 (index argsort[500])",
                    "history": i, "sharpe": r4(sr[i]),
                    "est_mu_annual": [r4(mu_a[j] + err[i, j]) for j in range(N)],
                    "weights": [r4(v) for v in o["weights"][i]],
                    "max_abs_weight": r4(np.abs(o["weights"][i]).max()),
                }
                edges = np.round(np.arange(-0.60, 0.8001, 0.05), 2)
                cnt, _ = np.histogram(np.clip(sr, edges[0], edges[-1] - 1e-9), bins=edges)
                sc["hist_60"] = {"edges": [float(e) for e in edges], "counts": [int(c) for c in cnt],
                                 "clipped_low": int(np.sum(sr < edges[0])),
                                 "clipped_high": int(np.sum(sr >= edges[-1])),
                                 "note": "values outside the range are counted in the end bins"}
                sc["mu_error_60"] = {
                    "mean_abs_error_annual": r4(np.abs(err).mean()),
                    "rms_error_annual": r4(np.sqrt((err ** 2).mean())),
                    "theory_rms_annual": r4(VOL / np.sqrt(60 / 12)),
                    "gap_between_neighbours_annual": r4(mu_a[1] - mu_a[0]),
                }
                log(f"   example (median history #{i}): Sharpe {sr[i]:.4f}; estimated means (%/yr) "
                    + " ".join(f"{(mu_a[j] + err[i, j]) * 100:.1f}" for j in range(N)))
                log("   example weights (%): " + " ".join(f"{v * 100:.0f}" for v in o["weights"][i]))
                log(f"   60-month mean estimates: mean abs error {np.abs(err).mean() * 100:.2f} pts/yr, "
                    f"rms {np.sqrt((err ** 2).mean()) * 100:.2f} (theory {VOL / np.sqrt(5) * 100:.2f})")

        def first(cond):
            for row in sc["windows"]:
                if cond(row):
                    return row["months"]
            return None

        sc["crossover"] = {
            "mean_beats_ew_months": first(lambda r: r["mean"] > sc["sharpe_ew"]),
            "half_of_histories_months": first(lambda r: r["beat_ew"] >= 0.5),
            "nine_in_ten_months": first(lambda r: r["beat_ew"] >= 0.9),
            "rule": "first window on the grid where the condition holds",
        }
        sc["prop1_ceq_critical_months"] = prop1_critical(N, s_opt, s_ew)
        log(f"   crossover (grid): mean Sharpe > 1/N at {sc['crossover']['mean_beats_ew_months']} months; "
            f"half of histories at {sc['crossover']['half_of_histories_months']}; "
            f"9 in 10 at {sc['crossover']['nine_in_ten_months']}")
        log(f"   paper's Proposition 1 (CEQ criterion) for this market: {sc['prop1_ceq_critical_months']} months")
        results["scenarios"][name] = sc

    # Proposition 1 check against the numbers the paper states for Figure 1 (Section 4 text)
    panels = {"A": (0.40, 0.20), "B": (0.40, 0.10), "C": (0.20, 0.10), "D": (0.20, 0.05),
              "E": (0.15, 0.12), "F": (0.15, 0.08)}
    stated = {"A": {"25": "more than 200", "50": "about 600", "100": "more than 1200"},
              "B": {"25": "270", "50": "530", "100": "1060"},
              "C": {"25": "about 1000", "50": "about 2000"},
              "D": {"50": "over 1500"},
              "E": {"25": "more than 3000", "50": "more than 6000"},
              "F": {"25": "more than 1600", "50": "more than 3200"}}
    log("")
    log("== Proposition 1 (DeMiguel, Garlappi & Uppal 2009) recomputed vs the paper's stated Figure 1 values")
    p1 = {}
    for p, (s, e) in panels.items():
        vals = {str(n): prop1_critical(n, s, e) for n in (10, 25, 50, 100)}
        p1[p] = {"S_opt_monthly": s, "S_ew_monthly": e, "computed": vals, "paper_says": stated[p]}
        log(f"   panel {p} S*={s} Sew={e}: computed N=10/25/50/100 -> "
            + ", ".join(f"{vals[k]}" for k in ("10", "25", "50", "100"))
            + "   paper: " + "; ".join(f"N={k}: {v}" for k, v in stated[p].items()))
    results["prop1_check"] = p1

    m = results["scenarios"]["main"]
    w60 = m["windows"][0]
    results["headline"] = {
        "sharpe_ew": m["sharpe_ew"], "sharpe_opt": m["sharpe_opt"],
        "sharpe_mv_60_mean": w60["mean"], "sharpe_mv_60_median": w60["median"],
        "beat_ew_60": w60["beat_ew"],
        "crossover_mean_months": m["crossover"]["mean_beats_ew_months"],
        "crossover_nine_in_ten_months": m["crossover"]["nine_in_ten_months"],
        "smaller_edge_nine_in_ten_months":
            results["scenarios"]["smaller_edge"]["crossover"]["nine_in_ten_months"],
    }
    log("")
    log("== headline (main scenario, Sharpe ratio per year)")
    for k, v in results["headline"].items():
        log(f"   {k}: {v}")
    (HERE / "results.json").write_text(json.dumps(results, indent=2) + "\n")
    (HERE / "run.log").write_text("\n".join(LOG) + "\n")


if __name__ == "__main__":
    sys.exit(main())
