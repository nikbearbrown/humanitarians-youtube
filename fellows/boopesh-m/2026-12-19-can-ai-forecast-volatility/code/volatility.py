#!/usr/bin/env python3
"""volatility.py -- "Can AI Forecast Volatility?" (Boopesh M.; week covered 13-19 Dec 2026; built 18-19 Dec 2026).

SYNTHETIC MARKET. Not real data. numpy simulation (seed-locked, single-threaded BLAS);
scipy is used only for the GARCH likelihood optimiser and the variance recursion.

Question: daily returns are close to unpredictable, but their SIZE (volatility) clusters:
calm follows calm, storms follow storms. Can a model forecast tomorrow's volatility, and
does a learned model beat the classic one?

Market: GARCH(1,1) with normal shocks, returns in percent per day, mean zero:
    r_t = sigma_t * z_t,   z_t ~ N(0, 1)
    sigma_t^2 = omega + alpha * r_{t-1}^2 + beta * sigma_{t-1}^2
    omega = 0.02, alpha = 0.08, beta = 0.90  ->  long-run volatility 1% a day.
Because we built it, the TRUE sigma of every day is known.

Main market: 20 years (5,040 trading days) after a 500-day burn-in; the first 10 years
train every model, the last 10 years test them (forecasts made one day ahead, using only
the past). Then the same thing on 200 more markets (seeds SEED+1 .. SEED+200), with 10, 2 and
40 training years (the B80 question: does more data let the learned model catch up?).

Forecasts of tomorrow's variance sigma_{t+1}^2, made at the end of day t:
  0. long-run average: the training sample's average squared return (a constant);
  1. 20-day rolling: the average squared return of the last 20 days;
  2. GARCH(1,1) fitted by maximum likelihood on the training years, then run forward;
  3. learned (ridge regression): tomorrow's squared return regressed on the last 20
     squared returns (the same days the rolling average sees, but with learned weights), with an intercept; the penalty is picked on the last 20% of the
     training years (time-ordered, no shuffling), then the model is refit on all of them.
Scored on the test years against the TRUE volatility (RMSE of the forecast sigma, in
percentage points), and also against what a real analyst would have: the realised squared
return (MSE and QLIKE).

Direction: three ways to call tomorrow up or down on the test years: always up, same as
today, and a learned logistic regression on the last 5 returns. Plus autocorrelations of
returns and of absolute returns at lags 1..20 on all 20 years.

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
import scipy  # noqa: E402
from scipy.optimize import minimize  # noqa: E402
from scipy.signal import lfilter  # noqa: E402

HERE = Path(__file__).resolve().parent
SEED = 20261218
OMEGA, ALPHA, BETA = 0.02, 0.08, 0.90
BURN = 500
YEAR = 252
TRAIN_Y, TEST_Y = 10, 10
WIN = 20            # rolling window, days
LAGS = 20           # ridge look-back, days (the same 20 days the rolling average uses)
DIR_LAGS = 5        # logistic look-back for direction, days
MARKETS = 200       # robustness markets
LAMBDAS = [10.0 ** k for k in range(-2, 7)]
LOG = []


def log(s=""):
    print(s)
    LOG.append(s)


def r6(x):
    return float(round(float(x), 6))


# ---------------------------------------------------------------- the market
def simulate(seed, days):
    rng = np.random.default_rng(seed)
    z = rng.standard_normal(days + BURN)
    s2 = np.empty(days + BURN)
    r = np.empty(days + BURN)
    s2[0] = OMEGA / (1 - ALPHA - BETA)
    for t in range(days + BURN):
        if t > 0:
            s2[t] = OMEGA + ALPHA * r[t - 1] ** 2 + BETA * s2[t - 1]
        r[t] = np.sqrt(s2[t]) * z[t]
    return r[BURN:], np.sqrt(s2[BURN:])


# ---------------------------------------------------------------- GARCH(1,1)
def garch_var(params, r, s0):
    """sigma_t^2 for t = 0..len(r) (one more than r: the last is the forecast for the next day)."""
    w, a, b = params
    x = np.empty(len(r) + 1)
    x[0] = s0
    x[1:] = w + a * r ** 2
    # s2[t] = x[t] + b * s2[t-1], with s2[0] = s0
    y = lfilter([1.0], [1.0, -b], x[1:], zi=[b * s0])[0]
    return np.concatenate([[s0], y])


def garch_fit(r):
    s0 = float(np.mean(r ** 2))

    def nll(p):
        w, a, b = p
        if w <= 0 or a < 0 or b < 0 or a + b >= 0.9999:
            return 1e10
        s2 = garch_var(p, r, s0)[:-1]
        return 0.5 * float(np.sum(np.log(2 * np.pi * s2) + r ** 2 / s2))

    best = None
    for start in ([0.05 * s0, 0.05, 0.90], [0.10 * s0, 0.10, 0.80], [0.02 * s0, 0.03, 0.95]):
        res = minimize(nll, np.array(start), method="Nelder-Mead",
                       options={"xatol": 1e-8, "fatol": 1e-8, "maxiter": 4000, "maxfev": 8000})
        if best is None or res.fun < best.fun:
            best = res
    return [float(v) for v in best.x], float(best.fun), s0


# ---------------------------------------------------------------- forecasters
def lag_matrix(x, k):
    """row t holds x[t], x[t-1], ..., x[t-k+1] (rows t >= k-1)."""
    n = len(x)
    return np.column_stack([x[k - 1 - j:n - j] for j in range(k)])


def ridge_fit(X, y, lam):
    mx, my = X.mean(0), y.mean()
    Xc, yc = X - mx, y - my
    w = np.linalg.solve(Xc.T @ Xc + lam * np.eye(X.shape[1]), Xc.T @ yc)
    return w, my - mx @ w


def forecasts(r, n_train):
    """Variance forecasts for days n_train .. len(r)-1 (each made with data up to the day before)."""
    r2 = r ** 2
    n = len(r)
    out = {}
    out["longrun"] = np.full(n - n_train, float(np.mean(r2[:n_train])))
    roll = np.convolve(r2, np.ones(WIN) / WIN, mode="valid")      # roll[i] = mean r2[i..i+WIN-1]
    out["rolling"] = roll[n_train - WIN:n - WIN]                   # ends on day t-1 for target t
    p, nll, s0 = garch_fit(r[:n_train])
    out["garch"] = garch_var(p, r, s0)[n_train:n]
    # ridge on the last LAGS squared returns
    X = lag_matrix(r2, LAGS)                                       # row i ends on day i+LAGS-1
    Xtr, ytr = X[:n_train - LAGS], r2[LAGS:n_train]
    cut = int(0.8 * len(ytr))
    val = []
    for lam in LAMBDAS:
        w, c = ridge_fit(Xtr[:cut], ytr[:cut], lam)
        pr = np.maximum(Xtr[cut:] @ w + c, 1e-4)
        val.append(float(np.mean((pr - ytr[cut:]) ** 2)))
    lam = LAMBDAS[int(np.argmin(val))]
    w, c = ridge_fit(Xtr, ytr, lam)
    out["ridge"] = np.maximum(X[n_train - LAGS:n - LAGS] @ w + c, 1e-4)
    info = {"garch_params": p, "garch_nll": nll, "ridge_lambda": lam, "ridge_weights": w.tolist(),
            "ridge_intercept": float(c), "ridge_val_mse": val}
    return out, info


def score(fc, r, sig, n_train):
    tv = sig[n_train:] ** 2
    rv = r[n_train:] ** 2
    s = {}
    for k, f in fc.items():
        s[k] = {"rmse_sigma_vs_true": float(np.sqrt(np.mean((np.sqrt(f) - np.sqrt(tv)) ** 2))),
                "mae_sigma_vs_true": float(np.mean(np.abs(np.sqrt(f) - np.sqrt(tv)))),
                "mse_var_vs_realised": float(np.mean((f - rv) ** 2)),
                "qlike_vs_realised": float(np.mean(rv / f - np.log(rv / f) - 1)),
                "corr_with_true_sigma": (None if np.ptp(f) == 0 else
                                         float(np.corrcoef(np.sqrt(f), np.sqrt(tv))[0, 1]))}
    base = s["longrun"]
    for k in s:
        for m in ("rmse_sigma_vs_true", "mse_var_vs_realised", "qlike_vs_realised"):
            s[k][m.split("_vs")[0] + "_cut_vs_longrun"] = 1 - s[k][m] / base[m]
    return s


# ---------------------------------------------------------------- direction
def logistic_fit(X, y, iters=50, l2=1e-3):
    Xb = np.column_stack([np.ones(len(X)), X])
    w = np.zeros(Xb.shape[1])
    for _ in range(iters):                                         # Newton steps
        p = 1 / (1 + np.exp(-Xb @ w))
        g = Xb.T @ (p - y) + l2 * w
        H = (Xb * (p * (1 - p))[:, None]).T @ Xb + l2 * np.eye(len(w))
        w -= np.linalg.solve(H, g)
    return w


def direction(r, n_train):
    up = (r > 0).astype(float)
    n = len(r)
    test_up = up[n_train:]
    res = {"share_up_days_test": float(test_up.mean()),
           "always_up": float(test_up.mean()),
           "same_as_today": float(np.mean(up[n_train - 1:n - 1] == test_up))}
    X = lag_matrix(r, DIR_LAGS)                                    # row i ends on day i+DIR_LAGS-1
    Xtr, ytr = X[:n_train - DIR_LAGS], up[DIR_LAGS:n_train]
    w = logistic_fit(Xtr, ytr)
    Xte = X[n_train - DIR_LAGS:n - DIR_LAGS]
    pred = (np.column_stack([np.ones(len(Xte)), Xte]) @ w > 0).astype(float)
    res["learned_logistic"] = float(np.mean(pred == test_up))
    res["learned_says_up_share"] = float(pred.mean())
    res["test_days"] = int(len(test_up))
    # rough 95% band for a coin flip over this many days
    res["coin_flip_95_band"] = [0.5 - 1.96 * 0.5 / np.sqrt(len(test_up)), 0.5 + 1.96 * 0.5 / np.sqrt(len(test_up))]
    return res


def acf(x, k):
    x = x - x.mean()
    d = float(np.sum(x * x))
    return [float(np.sum(x[j:] * x[:-j]) / d) for j in range(1, k + 1)]


def garch_implied_weights(p, k):
    """sigma^2_{t+1} = w/(1-b) + a * sum_j b^j r^2_{t-j}: weight on the squared return j days back."""
    w, a, b = p
    return [float(a * b ** j) for j in range(k)]


# ---------------------------------------------------------------- main
def run_market(seed, train_years, test_years=TEST_Y):
    n_train, n_test = train_years * YEAR, test_years * YEAR
    r, sig = simulate(seed, n_train + n_test)
    fc, info = forecasts(r, n_train)
    return r, sig, fc, info, score(fc, r, sig, n_train), direction(r, n_train)


def main():
    log("Can AI Forecast Volatility? -- SYNTHETIC GARCH(1,1) market (not real data)")
    log(f"python {platform.python_version()}  numpy {np.__version__}  scipy {scipy.__version__}")
    log(f"true params: omega {OMEGA}  alpha {ALPHA}  beta {BETA}  (persistence {ALPHA + BETA:.2f}, "
        f"long-run vol {np.sqrt(OMEGA / (1 - ALPHA - BETA)):.2f}% a day)")
    log(f"seed {SEED}; {TRAIN_Y} years train + {TEST_Y} years test; {WIN}-day rolling; ridge on {LAGS} lags")
    results = {"synthetic": True, "seed": SEED,
               "params": {"omega": OMEGA, "alpha": ALPHA, "beta": BETA, "burn_in": BURN, "days_per_year": YEAR,
                          "train_years": TRAIN_Y, "test_years": TEST_Y, "rolling_days": WIN, "ridge_lags": LAGS,
                          "direction_lags": DIR_LAGS, "markets": MARKETS, "lambdas": LAMBDAS,
                          "longrun_vol": float(np.sqrt(OMEGA / (1 - ALPHA - BETA)))}}

    r, sig, fc, info, sc, dr = run_market(SEED, TRAIN_Y)
    n_train = TRAIN_Y * YEAR
    log("")
    log("== main market")
    log(f"   GARCH fit (true 0.02 / 0.08 / 0.90): omega {info['garch_params'][0]:.4f}  alpha "
        f"{info['garch_params'][1]:.4f}  beta {info['garch_params'][2]:.4f}")
    log(f"   ridge lambda {info['ridge_lambda']:g}  (validation MSE by lambda: "
        + ", ".join(f"{v:.4f}" for v in info["ridge_val_mse"]) + ")")
    log(f"   true daily vol on test years: min {sig[n_train:].min():.2f}  median {np.median(sig[n_train:]):.2f}  "
        f"max {sig[n_train:].max():.2f}")
    for k in ("longrun", "rolling", "garch", "ridge"):
        s = sc[k]
        log(f"   {k:8s} RMSE vs true sigma {s['rmse_sigma_vs_true']:.4f} (cut {s['rmse_sigma_cut_vs_longrun']:+.1%})  "
            f"MAE {s['mae_sigma_vs_true']:.4f}  MSE vs r2 {s['mse_var_vs_realised']:.4f} "
            f"(cut {s['mse_var_cut_vs_longrun']:+.1%})  QLIKE {s['qlike_vs_realised']:.4f} "
            f"(cut {s['qlike_cut_vs_longrun']:+.1%})  corr {s['corr_with_true_sigma'] or 0:.3f}")
    log(f"   direction on {dr['test_days']} test days: up days {dr['share_up_days_test']:.4f}; always up "
        f"{dr['always_up']:.4f}; same as today {dr['same_as_today']:.4f}; learned logistic "
        f"{dr['learned_logistic']:.4f} (says up {dr['learned_says_up_share']:.3f}); coin-flip 95% band "
        f"{dr['coin_flip_95_band'][0]:.4f}-{dr['coin_flip_95_band'][1]:.4f}")
    ac_r, ac_a = acf(r, 20), acf(np.abs(r), 20)
    log("   autocorrelation lags 1..5: returns " + " ".join(f"{v:+.3f}" for v in ac_r[:5])
        + " | size (|r|) " + " ".join(f"{v:+.3f}" for v in ac_a[:5]))
    log(f"   mean over lags 1..20: returns {np.mean(ac_r):+.4f}  size {np.mean(ac_a):+.4f}; "
        f"max |returns| {np.max(np.abs(ac_r)):.4f}; min size {np.min(ac_a):.4f}")

    # example window: the test-year 250-day stretch with the largest true-vol peak, centred on it
    tv = sig[n_train:]
    pk = int(np.argmax(tv))
    a0 = int(min(max(pk - 120, 0), len(tv) - 250))
    ex = {"start_test_day": a0, "days": 250, "peak_day": pk,
          "returns": [r6(v) for v in r[n_train + a0:n_train + a0 + 250]],
          "true_sigma": [r6(v) for v in tv[a0:a0 + 250]]}
    for k in fc:
        ex[k] = [r6(v) for v in np.sqrt(fc[k][a0:a0 + 250])]
    log(f"   example window: test days {a0}..{a0 + 249}, peak true vol {tv[pk]:.2f}% on test day {pk}")

    # where the learned model does better / worse than GARCH, by calm vs stormy days
    err_g = np.abs(np.sqrt(fc["garch"]) - tv)
    err_r = np.abs(np.sqrt(fc["ridge"]) - tv)
    storm = tv > np.quantile(tv, 0.9)
    by = {"stormiest_10pct": {"garch_mae": float(err_g[storm].mean()), "ridge_mae": float(err_r[storm].mean())},
          "other_90pct": {"garch_mae": float(err_g[~storm].mean()), "ridge_mae": float(err_r[~storm].mean())},
          "ridge_closer_share_of_days": float(np.mean(err_r < err_g))}
    log(f"   stormiest 10% of test days: MAE garch {by['stormiest_10pct']['garch_mae']:.4f} ridge "
        f"{by['stormiest_10pct']['ridge_mae']:.4f}; other days garch {by['other_90pct']['garch_mae']:.4f} ridge "
        f"{by['other_90pct']['ridge_mae']:.4f}; ridge closer on {by['ridge_closer_share_of_days']:.1%} of days")

    results["main"] = {"scores": sc, "direction": dr, "fit": info, "acf_returns": ac_r, "acf_size": ac_a,
                       "garch_implied_weights": garch_implied_weights(info["garch_params"], 60),
                       "true_implied_weights": garch_implied_weights([OMEGA, ALPHA, BETA], 60),
                       "by_regime": by, "example": ex,
                       "test_true_sigma": {"min": float(tv.min()), "median": float(np.median(tv)),
                                           "max": float(tv.max())},
                       "return_sample_sd": float(np.std(r))}

    # robustness: many markets, 10 and 2 training years
    for ty in (TRAIN_Y, 2, 40):
        rows = []
        for m in range(1, MARKETS + 1):
            _, _, _, inf_m, sc_m, dr_m = run_market(SEED + m, ty)
            rows.append({"seed": SEED + m,
                         "rmse": {k: sc_m[k]["rmse_sigma_vs_true"] for k in sc_m},
                         "cut": {k: sc_m[k]["rmse_sigma_cut_vs_longrun"] for k in sc_m},
                         "mse_cut": {k: sc_m[k]["mse_var_cut_vs_longrun"] for k in sc_m},
                         "dir_learned": dr_m["learned_logistic"], "dir_same": dr_m["same_as_today"],
                         "garch_params": inf_m["garch_params"], "ridge_lambda": inf_m["ridge_lambda"]})
        ks = ("longrun", "rolling", "garch", "ridge")
        summ = {"train_years": ty, "markets": MARKETS,
                "mean_rmse": {k: float(np.mean([x["rmse"][k] for x in rows])) for k in ks},
                "mean_cut": {k: float(np.mean([x["cut"][k] for x in rows])) for k in ks},
                "mean_mse_cut": {k: float(np.mean([x["mse_cut"][k] for x in rows])) for k in ks},
                "beats_longrun": {k: int(sum(x["rmse"][k] < x["rmse"]["longrun"] for x in rows)) for k in ks[1:]},
                "ridge_beats_garch": int(sum(x["rmse"]["ridge"] < x["rmse"]["garch"] for x in rows)),
                "ridge_beats_rolling": int(sum(x["rmse"]["ridge"] < x["rmse"]["rolling"] for x in rows)),
                "garch_beats_rolling": int(sum(x["rmse"]["garch"] < x["rmse"]["rolling"] for x in rows)),
                "dir_learned_mean": float(np.mean([x["dir_learned"] for x in rows])),
                "dir_learned_min": float(np.min([x["dir_learned"] for x in rows])),
                "dir_learned_max": float(np.max([x["dir_learned"] for x in rows])),
                "dir_learned_above_52": int(sum(x["dir_learned"] > 0.52 for x in rows)),
                "dir_same_mean": float(np.mean([x["dir_same"] for x in rows])),
                "garch_alpha_mean": float(np.mean([x["garch_params"][1] for x in rows])),
                "garch_beta_mean": float(np.mean([x["garch_params"][2] for x in rows]))}
        log("")
        log(f"== {MARKETS} more markets, {ty} training years, {TEST_Y} test years each")
        for k in ks:
            log(f"   {k:8s} mean RMSE vs true {summ['mean_rmse'][k]:.4f}  mean cut vs long-run "
                f"{summ['mean_cut'][k]:+.1%}  (MSE-vs-realised cut {summ['mean_mse_cut'][k]:+.1%})"
                + (f"  beats long-run in {summ['beats_longrun'][k]}/{MARKETS}" if k != "longrun" else ""))
        log(f"   ridge beats GARCH in {summ['ridge_beats_garch']}/{MARKETS}; ridge beats rolling in "
            f"{summ['ridge_beats_rolling']}/{MARKETS}; GARCH beats rolling in {summ['garch_beats_rolling']}/{MARKETS}")
        log(f"   direction, learned logistic: mean {summ['dir_learned_mean']:.4f}  min {summ['dir_learned_min']:.4f}  "
            f"max {summ['dir_learned_max']:.4f}  above 52% in {summ['dir_learned_above_52']}/{MARKETS}; "
            f"same-as-today mean {summ['dir_same_mean']:.4f}")
        log(f"   fitted GARCH mean alpha {summ['garch_alpha_mean']:.4f}  beta {summ['garch_beta_mean']:.4f}")
        results[f"markets_train{ty}"] = {"summary": summ, "rows": rows}

    (HERE / "results.json").write_text(json.dumps(results, indent=1) + "\n")
    (HERE / "run.log").write_text("\n".join(LOG) + "\n")


if __name__ == "__main__":
    sys.exit(main())
