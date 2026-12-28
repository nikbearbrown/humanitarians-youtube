#!/usr/bin/env python3
"""regime_hmm.py -- "Spotting a Market Regime" (Boopesh M.; backfill for the week of
29 Nov - 5 Dec 2026, made on 7 Dec 2026).

A two-state Gaussian hidden Markov model, written in numpy only:
  * forward-backward (scaled) for the regime probabilities,
  * Baum-Welch (EM) to learn the means, volatilities and switching odds.

Data: SYNTHETIC daily returns with known hidden regimes (calm and stormy), so we can
check what the model recovers. Nothing here is real market data.

Two independent synthetic series share the same true parameters:
  * a TRAINING series (seed SEED_TRAIN): Baum-Welch learns the parameters here;
  * a HELD-OUT series (seed SEED_TEST): the learned model is run on it two ways:
      - filtered  P(stormy today | returns up to today)   -> what you know in real time,
      - smoothed  P(stormy today | the whole series)      -> hindsight (uses later days).

Outputs (next to this script): results.json and run.log. Deterministic: no clock, no
unseeded randomness; floats rounded before writing.

Usage: python3 regime_hmm.py
"""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
SEED_TRAIN, SEED_TEST = 20261129, 20261205
T_DAYS = 2520                       # ten years of 252 trading days, per series

# true hidden-regime model (daily returns, in percent)
TRUE = {
    "mu":    [0.05, -0.10],         # calm drifts up a little, stormy drifts down
    "sigma": [0.80, 1.60],          # stormy days are twice as volatile
    "A":     [[0.99, 0.01],         # calm stays calm 99% of days  (avg spell 100 days)
              [0.04, 0.96]],        # stormy stays stormy 96%      (avg spell 25 days)
    "pi":    [1.0, 0.0],            # each series starts calm
}
CALM, STORM = 0, 1
THRESH = 0.5                        # "the model says stormy" when P(stormy) > 0.5
SHORT_STORM = 5                     # storms this short or shorter count as "short"

LOG = []


def log(msg=""):
    LOG.append(msg)
    print(msg)


# ── simulate ──────────────────────────────────────────────────────────────────
def simulate(seed, T, p):
    rng = np.random.default_rng(seed)
    A = np.array(p["A"])
    s = np.empty(T, dtype=int)
    s[0] = rng.choice(2, p=p["pi"])
    u = rng.random(T)
    for t in range(1, T):
        s[t] = s[t - 1] if u[t] < A[s[t - 1], s[t - 1]] else 1 - s[t - 1]
    z = rng.standard_normal(T)
    r = np.array(p["mu"])[s] + np.array(p["sigma"])[s] * z
    return r, s


# ── HMM core (scaled forward-backward) ────────────────────────────────────────
def emis(r, mu, sig):
    """b[t, j] = Normal pdf of return r_t under state j."""
    z = (r[:, None] - mu[None, :]) / sig[None, :]
    return np.exp(-0.5 * z * z) / (np.sqrt(2 * np.pi) * sig[None, :])


def forward(r, pi, A, mu, sig):
    b = emis(r, mu, sig)
    T = len(r)
    alpha = np.empty((T, 2))
    c = np.empty(T)
    a = pi * b[0]
    c[0] = a.sum(); alpha[0] = a / c[0]
    for t in range(1, T):
        a = (alpha[t - 1] @ A) * b[t]          # predict with the switching odds, then weigh by today
        c[t] = a.sum(); alpha[t] = a / c[t]
    return alpha, c, b                          # alpha[t] = P(state_t | r_1..r_t)


def backward(A, b, c):
    T = len(c)
    beta = np.empty((T, 2))
    beta[-1] = 1.0
    for t in range(T - 2, -1, -1):
        beta[t] = (A @ (b[t + 1] * beta[t + 1])) / c[t + 1]
    return beta


def baum_welch(r, pi, A, mu, sig, max_iter=1000, tol=1e-9):
    trace = []
    for it in range(max_iter):
        alpha, c, b = forward(r, pi, A, mu, sig)
        beta = backward(A, b, c)
        ll = float(np.log(c).sum())
        trace.append(ll)
        gamma = alpha * beta                                    # P(state_t | all data)
        gamma /= gamma.sum(1, keepdims=True)
        xi = (alpha[:-1, :, None] * A[None] * (b[1:] * beta[1:])[:, None, :]
              / c[1:, None, None])                              # P(state_t, state_t+1 | all)
        pi = gamma[0]
        A = xi.sum(0) / gamma[:-1].sum(0)[:, None]
        w = gamma.sum(0)
        mu = (gamma * r[:, None]).sum(0) / w
        sig = np.sqrt((gamma * (r[:, None] - mu[None]) ** 2).sum(0) / w)
        if it > 0 and abs(trace[-1] - trace[-2]) < tol:
            break
    return pi, A, mu, sig, trace


def spells(s, state):
    """(start, length) of every run of `state` in s."""
    out, t, T = [], 0, len(s)
    while t < T:
        if s[t] == state:
            k = t
            while k < T and s[k] == state:
                k += 1
            out.append((t, k - t))
            t = k
        else:
            t += 1
    return out


def r4(x):
    return float(round(float(x), 4))


def sensitivity(sigma_storm):
    """Same seeds, same pipeline, only the stormy volatility changed (FACTCHECK table)."""
    p = dict(TRUE, sigma=[TRUE["sigma"][0], sigma_storm])
    r_tr, _ = simulate(SEED_TRAIN, T_DAYS, p)
    r_te, s_te = simulate(SEED_TEST, T_DAYS, p)
    sd = r_tr.std()
    pi, A, mu, sig, _ = baum_welch(r_tr, np.array([0.5, 0.5]), np.array([[0.9, 0.1], [0.1, 0.9]]),
                                   np.array([r_tr.mean()] * 2), np.array([0.5 * sd, 1.5 * sd]))
    o = np.argsort(sig)
    pi, A, mu, sig = pi[o], A[np.ix_(o, o)], mu[o], sig[o]
    al, c, b = forward(r_te, pi, A, mu, sig)
    be = backward(A, b, c)
    g = al * be; g /= g.sum(1, keepdims=True)
    truth = s_te == STORM
    lags, missed = [], 0
    for st, ln in spells(s_te, STORM):
        hit = np.nonzero(al[st:st + ln, STORM] > THRESH)[0]
        if len(hit):
            lags.append(int(hit[0]))
        else:
            missed += 1
    return {"sigma_storm": sigma_storm, "learned_sigma": [r4(x) for x in sig],
            "acc_realtime": r4(((al[:, STORM] > THRESH) == truth).mean()),
            "acc_hindsight": r4(((g[:, STORM] > THRESH) == truth).mean()),
            "lag_on_median": float(np.median(lags)), "lag_on_mean": r4(np.mean(lags)),
            "missed": missed, "storms": len(spells(s_te, STORM))}


def main():
    log("regime_hmm.py -- 2-state Gaussian HMM, numpy only, SYNTHETIC returns")
    log(f"numpy {np.__version__}; seeds train {SEED_TRAIN} / held-out {SEED_TEST}; {T_DAYS} days each")
    log(f"true model: mu {TRUE['mu']} %/day, sigma {TRUE['sigma']} %/day, A {TRUE['A']}")

    r_tr, s_tr = simulate(SEED_TRAIN, T_DAYS, TRUE)
    r_te, s_te = simulate(SEED_TEST, T_DAYS, TRUE)
    log(f"train: {int((s_tr == STORM).sum())} stormy days ({(s_tr == STORM).mean():.1%}), "
        f"{len(spells(s_tr, STORM))} storms")
    log(f"held-out: {int((s_te == STORM).sum())} stormy days ({(s_te == STORM).mean():.1%}), "
        f"{len(spells(s_te, STORM))} storms")

    # Baum-Welch from a deliberately vague start: equal means, one low and one high
    # volatility guess, sticky-ish switching odds. No true value is used.
    sd = r_tr.std()
    init = {"pi": [0.5, 0.5], "A": [[0.9, 0.1], [0.1, 0.9]],
            "mu": [float(r_tr.mean())] * 2, "sigma": [0.5 * sd, 1.5 * sd]}
    pi, A, mu, sig, trace = baum_welch(r_tr, np.array(init["pi"]), np.array(init["A"]),
                                       np.array(init["mu"]), np.array(init["sigma"]))
    order = np.argsort(sig)                     # label: the quieter state is "calm"
    pi, A, mu, sig = pi[order], A[np.ix_(order, order)], mu[order], sig[order]
    dif = np.diff(trace)
    log(f"Baum-Welch: {len(trace)} iterations; log-likelihood {trace[0]:.3f} -> {trace[-1]:.3f}; "
        f"smallest step {dif.min():.3e} (EM never decreases it: {bool((dif > -1e-7).all())})")
    log(f"learned: mu {np.round(mu, 3).tolist()}  sigma {np.round(sig, 3).tolist()}  "
        f"stay calm {A[0, 0]:.4f}  stay stormy {A[1, 1]:.4f}")

    # in-sample hindsight on the training series
    al, c, b = forward(r_tr, pi, A, mu, sig)
    be = backward(A, b, c)
    g_tr = al * be; g_tr /= g_tr.sum(1, keepdims=True)
    acc_train_smooth = float(((g_tr[:, STORM] > THRESH) == (s_tr == STORM)).mean())

    # held-out: real time (filtered) and hindsight (smoothed)
    al_te, c_te, b_te = forward(r_te, pi, A, mu, sig)
    be_te = backward(A, b_te, c_te)
    g_te = al_te * be_te; g_te /= g_te.sum(1, keepdims=True)
    pf = al_te[:, STORM]                        # filtered P(stormy)
    ps = g_te[:, STORM]                         # smoothed P(stormy)
    truth = s_te == STORM
    acc_f = float(((pf > THRESH) == truth).mean())
    acc_s = float(((ps > THRESH) == truth).mean())
    acc_always_calm = float((~truth).mean())
    log(f"accuracy (share of days labelled right): train hindsight {acc_train_smooth:.4f}; "
        f"held-out real time {acc_f:.4f}, held-out hindsight {acc_s:.4f}; "
        f"'always calm' baseline {acc_always_calm:.4f}")

    def recall_prec(flag):
        tp = int((flag & truth).sum()); fp = int((flag & ~truth).sum()); fn = int((~flag & truth).sum())
        return tp / (tp + fn), tp / (tp + fp)
    rec_f, prec_f = recall_prec(pf > THRESH)
    rec_s, prec_s = recall_prec(ps > THRESH)
    log(f"stormy days caught (recall): real time {rec_f:.3f}, hindsight {rec_s:.3f}; "
        f"flags that were right (precision): real time {prec_f:.3f}, hindsight {prec_s:.3f}")

    # detection lag at each switch (real time only: hindsight is not available then)
    storms = spells(s_te, STORM)
    calms = spells(s_te, CALM)
    on_lags, missed = [], []
    for start, length in storms:
        hit = np.nonzero(pf[start:start + length] > THRESH)[0]
        if len(hit):
            on_lags.append((start, length, int(hit[0])))
        else:
            missed.append((start, length))
    off_lags = []
    for start, length in calms:
        if start == 0:
            continue                            # the first calm spell starts the series, no switch
        hit = np.nonzero(pf[start:start + length] <= THRESH)[0]
        if len(hit):
            off_lags.append((start, length, int(hit[0])))
    on = np.array([l for _, _, l in on_lags])
    off = np.array([l for _, _, l in off_lags])
    log(f"held-out storms: {len(storms)}; caught in real time: {len(on_lags)}; missed: {len(missed)}")
    for st, ln, lg in on_lags:
        log(f"  storm at day {st:4d}, {ln:3d} days long -> flagged after {lg} day(s)")
    for st, ln in missed:
        log(f"  storm at day {st:4d}, {ln:3d} days long -> never flagged")
    log(f"lag into a storm (days): median {np.median(on):.1f}, mean {on.mean():.2f}, max {on.max()}")
    log(f"lag back to calm (days): median {np.median(off):.1f}, mean {off.mean():.2f}, max {off.max()}")

    short = [(st, ln) for st, ln in storms if ln <= SHORT_STORM]
    short_missed = [x for x in missed if x[1] <= SHORT_STORM]
    long_ = [(st, ln) for st, ln in storms if ln > SHORT_STORM]
    long_missed = [x for x in missed if x[1] > SHORT_STORM]
    log(f"short storms (<= {SHORT_STORM} days): {len(short)}, missed {len(short_missed)}; "
        f"longer storms: {len(long_)}, missed {len(long_missed)}")

    # false alarms: runs of "stormy" flags in real time that start on a calm day
    flags = (pf > THRESH).astype(int)
    alarm_runs = spells(flags, 1)
    false_alarms = [(st, ln) for st, ln in alarm_runs if not truth[st]]
    log(f"real-time 'stormy' flag runs: {len(alarm_runs)}; starting on a calm day (false alarms): "
        f"{len(false_alarms)}")

    # one example switch for the lag beat: the first storm longer than 20 days
    ex = next((x for x in on_lags if x[1] > 20), on_lags[0])
    ex_start = ex[0]
    w0, w1 = max(0, ex_start - 15), min(T_DAYS, ex_start + 30)
    log(f"example switch: storm starts day {ex_start}, {ex[1]} days long, flagged after {ex[2]} day(s); "
        f"window days {w0}..{w1 - 1}")

    # a display window for the regime-map beat: 500 days holding several storms
    best, best_n = 0, -1
    for a0 in range(0, T_DAYS - 500 + 1, 20):
        n = sum(1 for st, ln in storms if a0 <= st and st + ln <= a0 + 500)
        if n > best_n:
            best, best_n = a0, n
    d0, d1 = best, best + 500
    log(f"display window: days {d0}..{d1 - 1} ({best_n} whole storms inside)")

    # sensitivity: how distinct do the regimes have to be? (stormy volatility 1.5x, 2x, 3x calm)
    sens = [sensitivity(x) for x in (1.20, 1.60, 2.40)]
    log("sensitivity (same seeds; only the stormy volatility changes):")
    for row in sens:
        log(f"  stormy sigma {row['sigma_storm']:.2f}: real time {row['acc_realtime']:.4f}, "
            f"hindsight {row['acc_hindsight']:.4f}, lag median {row['lag_on_median']:.1f} "
            f"(mean {row['lag_on_mean']:.2f}), missed {row['missed']}/{row['storms']}")

    res = {
        "generated_by": "code/regime_hmm.py",
        "sensitivity": sens,
        "synthetic": True,
        "numpy": np.__version__,
        "params": {"seed_train": SEED_TRAIN, "seed_test": SEED_TEST, "days_per_series": T_DAYS,
                   "threshold": THRESH, "short_storm_days": SHORT_STORM, "units": "percent per day"},
        "true": TRUE,
        "init": {k: (np.round(v, 4).tolist() if isinstance(v, (list, np.ndarray)) else v)
                 for k, v in init.items()},
        "learned": {"mu": [r4(x) for x in mu], "sigma": [r4(x) for x in sig],
                    "stay_calm": r4(A[0, 0]), "stay_stormy": r4(A[1, 1]),
                    "A": [[r4(x) for x in row] for row in A]},
        "em": {"iterations": len(trace), "loglik_first": round(trace[0], 3),
               "loglik_last": round(trace[-1], 3), "monotone": bool((dif > -1e-7).all())},
        "train": {"stormy_days": int((s_tr == STORM).sum()), "storms": len(spells(s_tr, STORM)),
                  "acc_hindsight": r4(acc_train_smooth)},
        "test": {
            "stormy_days": int(truth.sum()), "storm_share": r4(truth.mean()),
            "storms": len(storms),
            "acc_realtime": r4(acc_f), "acc_hindsight": r4(acc_s),
            "acc_always_calm": r4(acc_always_calm),
            "recall_realtime": r4(rec_f), "precision_realtime": r4(prec_f),
            "recall_hindsight": r4(rec_s), "precision_hindsight": r4(prec_s),
            "caught": len(on_lags), "missed": len(missed),
            "lag_on_median": float(np.median(on)), "lag_on_mean": r4(on.mean()), "lag_on_max": int(on.max()),
            "lag_off_median": float(np.median(off)), "lag_off_mean": r4(off.mean()),
            "lag_off_max": int(off.max()),
            "lags_on": [int(x) for x in on], "lags_off": [int(x) for x in off],
            "storm_list": [{"start": st, "days": ln} for st, ln in storms],
            "missed_list": [{"start": st, "days": ln} for st, ln in missed],
            "short_storms": len(short), "short_missed": len(short_missed),
            "long_storms": len(long_), "long_missed": len(long_missed),
            "flag_runs": len(alarm_runs), "false_alarms": len(false_alarms),
        },
        "example": {"start": ex_start, "days": ex[1], "lag": ex[2], "w0": w0,
                    "returns": [r4(x) for x in r_te[w0:w1]],
                    "truth": [int(x) for x in s_te[w0:w1]],
                    "p_realtime": [r4(x) for x in pf[w0:w1]],
                    "p_hindsight": [r4(x) for x in ps[w0:w1]]},
        "window": {"d0": d0, "d1": d1,
                   "returns": [r4(x) for x in r_te[d0:d1]],
                   "truth": [int(x) for x in s_te[d0:d1]],
                   "p_realtime": [r4(x) for x in pf[d0:d1]],
                   "p_hindsight": [r4(x) for x in ps[d0:d1]]},
    }
    blob = json.dumps(res, indent=1, sort_keys=True) + "\n"
    (HERE / "results.json").write_text(blob)
    log(f"results.json sha256 {hashlib.sha256(blob.encode()).hexdigest()}")
    (HERE / "run.log").write_text("\n".join(LOG) + "\n")


if __name__ == "__main__":
    sys.exit(main())
