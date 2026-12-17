"""Evidence for "Dropout, Training With Missing Pieces" (claude-liam-dropout).

Every number the film shows or speaks is computed here and written to demo/evidence.json.
Deterministic: NumPy only, fixed seeds. Results are reported over 10 seeds (median), and the
illustrated seed is fixed in advance (seed 0), not chosen after looking. Self-checks assert each claim.

    python demo/dropout_demo.py
"""
import hashlib
import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ev = {}

# ---------------------------------------------------------------- data (same truth as the Overfitting film)
N_TRAIN, N_TEST, NOISE = 20, 1000, 0.2
H = 100                      # neurons per hidden layer, two hidden layers
STEPS, LR = 10000, 0.003
SEEDS = list(range(10))
SHOW_SEED = 0
P_MAIN = 0.5
P_SWEEP = [0.0, 0.1, 0.3, 0.5, 0.7, 0.9]


def make_data(seed):
    rng = np.random.default_rng(1000 + seed)
    x = np.sort(rng.uniform(-1, 1, N_TRAIN))
    y = np.sin(np.pi * x) + NOISE * rng.standard_normal(N_TRAIN)
    xt = rng.uniform(-1, 1, N_TEST)
    yt = np.sin(np.pi * xt) + NOISE * rng.standard_normal(N_TEST)
    return x, y, xt, yt


def init(rng):
    def layer(i, o):
        return [rng.standard_normal((i, o)) * np.sqrt(2.0 / i), np.zeros(o)]
    return layer(1, H) + layer(H, H) + layer(H, 1)


def forward(params, x, p=0.0, rng=None, masks=None):
    W1, b1, W2, b2, W3, b3 = params
    a0 = x[:, None]
    z1 = a0 @ W1 + b1
    h1 = np.maximum(z1, 0)
    m1 = m2 = None
    if p > 0:
        m1 = (rng.random(h1.shape) >= p) / (1 - p) if masks is None else masks[0]
        h1 = h1 * m1
    z2 = h1 @ W2 + b2
    h2 = np.maximum(z2, 0)
    if p > 0:
        m2 = (rng.random(h2.shape) >= p) / (1 - p) if masks is None else masks[1]
        h2 = h2 * m2
    out = (h2 @ W3 + b3)[:, 0]
    return out, (a0, z1, h1, m1, z2, h2, m2)


def train(seed, p, x, y, log_every=0):
    rng = np.random.default_rng(seed)
    params = init(rng)
    mom = [np.zeros_like(q) for q in params]
    vel = [np.zeros_like(q) for q in params]
    b1m, b2m, eps = 0.9, 0.999, 1e-8
    curve = []
    for t in range(1, STEPS + 1):
        out, (a0, z1, h1, m1, z2, h2, m2) = forward(params, x, p, rng)
        d = 2 * (out - y)[:, None] / len(y)
        W1, b1, W2, b2, W3, b3 = params
        gW3, gb3 = h2.T @ d, d.sum(0)
        dh2 = d @ W3.T
        if m2 is not None:
            dh2 = dh2 * m2
        dz2 = dh2 * (z2 > 0)
        gW2, gb2 = h1.T @ dz2, dz2.sum(0)
        dh1 = dz2 @ W2.T
        if m1 is not None:
            dh1 = dh1 * m1
        dz1 = dh1 * (z1 > 0)
        gW1, gb1 = a0.T @ dz1, dz1.sum(0)
        grads = [gW1, gb1, gW2, gb2, gW3, gb3]
        for k, g in enumerate(grads):
            mom[k] = b1m * mom[k] + (1 - b1m) * g
            vel[k] = b2m * vel[k] + (1 - b2m) * g * g
            mh = mom[k] / (1 - b1m ** t)
            vh = vel[k] / (1 - b2m ** t)
            params[k] = params[k] - LR * mh / (np.sqrt(vh) + eps)
        if log_every and (t % log_every == 0 or t == 1):
            curve.append([t, float(np.mean((out - y) ** 2))])
    return params, curve


def mse(params, x, y):
    return float(np.mean((forward(params, x)[0] - y) ** 2))


# ---------------------------------------------------------------- B04: why divide by (1 - p)
rng = np.random.default_rng(42)
h, p = 0.8, 0.5
draws = np.where(rng.random(200_000) >= p, h / (1 - p), 0.0)
ev["scaling"] = {"h": h, "p": p, "kept_value": h / (1 - p), "dropped_value": 0.0,
                 "mean_of_200k_draws": float(draws.mean()), "share_kept": float((draws > 0).mean())}
_run = np.cumsum(draws) / np.arange(1, len(draws) + 1)
_ns = np.unique(np.round(np.logspace(0, np.log10(len(draws)), 60)).astype(int))
ev["scaling"]["running_mean"] = [[int(n), float(_run[n - 1])] for n in _ns]   # for the B04 convergence plot
ev["scaling"]["first_draws"] = draws[:8].tolist()

# ---------------------------------------------------------------- B03: masks for the drawn network
rng = np.random.default_rng(7)
ev["masks_display"] = [(rng.random(8) >= P_MAIN).astype(int).tolist() for _ in range(6)]   # 6 steps x 8 shown neurons

# ---------------------------------------------------------------- B02/B05: with vs without, 10 seeds
grid = np.linspace(-1, 1, 201)
results = {}
for pp in P_SWEEP:
    rows = []
    for s in SEEDS:
        x, y, xt, yt = make_data(s)
        params, curve = train(s, pp, x, y, log_every=100 if s == SHOW_SEED and pp in (0.0, P_MAIN) else 0)
        row = {"seed": s, "train_mse": mse(params, x, y), "test_mse": mse(params, xt, yt)}
        if s == SHOW_SEED and pp in (0.0, P_MAIN):
            row["curve_fit"] = forward(params, grid)[0].round(4).tolist()
            row["train_curve"] = curve
            row["params"] = params
        rows.append(row)
    results[pp] = rows

x0, y0, xt0, yt0 = make_data(SHOW_SEED)
ev["setup"] = {"n_train": N_TRAIN, "n_test": N_TEST, "noise_sd": NOISE, "hidden": [H, H],
               "weights": int(1 * H + H + H * H + H + H * 1 + 1), "steps": STEPS, "lr": LR,
               "optimizer": "Adam", "truth": "y = sin(pi x)", "seeds": SEEDS, "show_seed": SHOW_SEED,
               "noise_floor_mse": NOISE ** 2}
ev["data_show"] = {"x": x0.round(4).tolist(), "y": y0.round(4).tolist(),
                   "grid": grid.round(4).tolist(), "truth": np.sin(np.pi * grid).round(4).tolist()}


def med(rows, k):
    return float(np.median([r[k] for r in rows]))


ev["sweep"] = [{"p": pp, "median_train_mse": med(results[pp], "train_mse"),
                "median_test_mse": med(results[pp], "test_mse"),
                "per_seed_test": [round(r["test_mse"], 5) for r in results[pp]]} for pp in P_SWEEP]
no, do = results[0.0], results[P_MAIN]
wins = sum(d["test_mse"] < n["test_mse"] for d, n in zip(do, no))
ev["main"] = {"p": P_MAIN,
              "no_dropout": {"median_train_mse": med(no, "train_mse"), "median_test_mse": med(no, "test_mse")},
              "dropout": {"median_train_mse": med(do, "train_mse"), "median_test_mse": med(do, "test_mse")},
              "seeds_where_dropout_wins": wins, "n_seeds": len(SEEDS),
              "show": {"no_dropout": {k: no[SHOW_SEED][k] for k in ("train_mse", "test_mse", "curve_fit", "train_curve")},
                       "dropout": {k: do[SHOW_SEED][k] for k in ("train_mse", "test_mse", "curve_fit", "train_curve")}}}

# ---------------------------------------------------------------- B06: one network vs the average of many thinned ones
params = do[SHOW_SEED]["params"]
rng = np.random.default_rng(99)
K = 1000


def shared_masks(r):
    """One thinned network = ONE mask per hidden layer, shared by every input (rows broadcast)."""
    return [((r.random(H) >= P_MAIN) / (1 - P_MAIN))[None, :] for _ in range(2)]


thinned = np.stack([forward(params, grid, P_MAIN, masks=shared_masks(rng))[0] for _ in range(K)])
full = forward(params, grid)[0]
avg = thinned.mean(0)
_rt = np.random.default_rng(5)
_test_avg = np.stack([forward(params, xt0, P_MAIN, masks=shared_masks(_rt))[0] for _ in range(200)]).mean(0)
ev["ensemble"] = {"k": K, "mean_abs_gap_full_vs_avg": float(np.abs(full - avg).mean()),
                  "mean_abs_spread_single_thinned": float(np.abs(thinned - avg).mean()),
                  "full": full.round(4).tolist(), "avg": avg.round(4).tolist(),
                  "examples": thinned[:5].round(4).tolist(),
                  "test_mse_full": mse(params, xt0, yt0),
                  "test_mse_avg": float(np.mean((_test_avg - yt0) ** 2)),
                  "masks": "one mask per hidden layer per thinned network, shared across all inputs",
                  "subnetworks_log10": round(2 * H * np.log10(2), 1)}

# ---------------------------------------------------------------- self-checks (claims the film makes)
assert abs(ev["scaling"]["mean_of_200k_draws"] - 0.8) < 0.01
assert ev["main"]["no_dropout"]["median_train_mse"] < ev["main"]["dropout"]["median_train_mse"]
assert ev["main"]["dropout"]["median_test_mse"] < ev["main"]["no_dropout"]["median_test_mse"]
best = min(ev["sweep"], key=lambda r: r["median_test_mse"])
assert ev["sweep"][-1]["median_test_mse"] > best["median_test_mse"]          # too much dropout hurts

src = Path(__file__).read_bytes()
ev["script_sha256"] = hashlib.sha256(src).hexdigest()
(HERE / "evidence.json").write_text(json.dumps(ev, indent=1), encoding="utf-8")

m = ev["main"]
lines = [f"data: {N_TRAIN} train / {N_TEST} test from sin(pi x) + N(0, {NOISE}^2); net 1-{H}-{H}-1 ReLU, "
         f"{ev['setup']['weights']} weights; Adam lr {LR}, {STEPS} full-batch steps; seeds {SEEDS}",
         f"scaling: h=0.8, p=0.5 -> kept {h / (1 - p):.2f} or 0; mean of 200k draws {draws.mean():.4f}",
         f"no dropout   median train {m['no_dropout']['median_train_mse']:.4f}  test {m['no_dropout']['median_test_mse']:.4f}",
         f"dropout 0.5  median train {m['dropout']['median_train_mse']:.4f}  test {m['dropout']['median_test_mse']:.4f}",
         f"dropout wins on {wins}/{len(SEEDS)} seeds",
         f"show seed {SHOW_SEED}: no dropout train {no[0]['train_mse']:.4f} test {no[0]['test_mse']:.4f}; "
         f"dropout train {do[0]['train_mse']:.4f} test {do[0]['test_mse']:.4f}",
         *[f"sweep p={r['p']:.1f}: median train {r['median_train_mse']:.4f} test {r['median_test_mse']:.4f}" for r in ev["sweep"]],
         f"ensemble: full net vs mean of {K} thinned nets, mean |gap| {ev['ensemble']['mean_abs_gap_full_vs_avg']:.4f}; "
         f"single thinned net spread {ev['ensemble']['mean_abs_spread_single_thinned']:.4f}",
         f"ensemble test MSE: full {ev['ensemble']['test_mse_full']:.4f}, average of 200 thinned {ev['ensemble']['test_mse_avg']:.4f}",
         f"possible thinned networks: 2^{2 * H} = 10^{ev['ensemble']['subnetworks_log10']}",
         f"script sha256 {ev['script_sha256']}"]
(HERE / "RUN-LOG.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
print("\n".join(lines))
