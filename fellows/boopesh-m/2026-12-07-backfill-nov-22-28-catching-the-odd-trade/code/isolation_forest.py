#!/usr/bin/env python3
"""isolation_forest.py -- "Catching the Odd Trade" (Boopesh M., backfill for 22-28 Nov 2026, made 7 Dec 2026).

Anomaly detection with an Isolation Forest on SYNTHETIC trades. Nothing here is real
market data: every trade is drawn from the distributions below with a fixed seed.

Each trade has two numbers:
  * size      -- trade value in dollars (the model sees log10 of it)
  * price gap -- execution price minus the market mid price, in percent

The data (2,000 trades):
  * 1,960 everyday trades   log10 size ~ N(4.3, 0.3)   (about $20,000)
                            gap ~ 0.08 * Student-t(4)   (mostly within +/-0.2%)
  *    20 block trades      log10 size ~ N(5.7, 0.12)  (about $500,000), gap ~ N(0, 0.04)
                            -- legitimate, just rare. NOT planted as odd.
  *    20 PLANTED odd trades (1% of the data; the labels are never shown to the model):
       8 off-price    everyday size, gap = +/- U(0.8, 1.6)%
       4 huge + off   log10 size U(6.0, 6.4) (about $1-2.5M), gap +/- U(0.4, 0.9)%
       4 tiny + off   log10 size U(2.3, 2.8) (about $200-600), gap +/- U(0.5, 1.0)%
       4 quiet        drawn exactly like everyday trades: odd for a reason that is
                      not in these two columns (the honest limitation)

Model: scikit-learn IsolationForest(n_estimators=100, max_samples=256, random_state=SEED),
fit on all 2,000 trades without labels. Average path length E[h(x)] is recovered from
score_samples: sklearn returns -s with s = 2 ** (-E[h(x)] / c(psi)) and
c(n) = 2 (ln(n - 1) + Euler gamma) - 2 (n - 1) / n  (sklearn.ensemble._iforest), so
E[h(x)] = -log2(-score_samples) * c(psi). The same E[h] is recomputed directly from every
tree's decision path (depth + c(leaf size)) and the two are asserted equal.

The "one random tree" demo (B30) is a separate numpy isolation tree drawn to the end
(no height limit) on a random sample of 256 trades that contains the two demo trades.

Writes results.json and run.log next to this file. Usage: python3 isolation_forest.py
"""
import hashlib
import json
import platform
import sys
from pathlib import Path

import numpy as np
import sklearn
from sklearn.ensemble import IsolationForest
from sklearn.metrics import roc_auc_score

HERE = Path(__file__).resolve().parent
SEED = 20261128
N_EVERYDAY, N_BLOCK = 1960, 20
N_OFF, N_HUGE, N_TINY, N_QUIET = 8, 4, 4, 4
N_TREES, PSI = 100, 256
TOP_K = (10, 20, 40, 80, 200)
DEMO_TREES = 1000

LOG = []


def log(msg=""):
    LOG.append(msg)
    print(msg)


def c_of(n):
    """Average path length of an unsuccessful search in a binary search tree of n items."""
    n = np.asarray(n, dtype=float)
    out = np.zeros_like(n)
    out[n == 2] = 1.0
    m = n > 2
    out[m] = 2.0 * (np.log(n[m] - 1.0) + np.euler_gamma) - 2.0 * (n[m] - 1.0) / n[m]
    return out


def make_trades(rng):
    def signs(k):
        return rng.choice([-1.0, 1.0], size=k)

    every = np.column_stack([rng.normal(4.3, 0.3, N_EVERYDAY),
                             0.08 * rng.standard_t(4, N_EVERYDAY)])
    block = np.column_stack([rng.normal(5.7, 0.12, N_BLOCK), rng.normal(0.0, 0.04, N_BLOCK)])
    off = np.column_stack([rng.normal(4.3, 0.3, N_OFF), signs(N_OFF) * rng.uniform(0.8, 1.6, N_OFF)])
    huge = np.column_stack([rng.uniform(6.0, 6.4, N_HUGE), signs(N_HUGE) * rng.uniform(0.4, 0.9, N_HUGE)])
    tiny = np.column_stack([rng.uniform(2.3, 2.8, N_TINY), signs(N_TINY) * rng.uniform(0.5, 1.0, N_TINY)])
    quiet = np.column_stack([rng.normal(4.3, 0.3, N_QUIET), 0.08 * rng.standard_t(4, N_QUIET)])
    X = np.vstack([every, block, off, huge, tiny, quiet])
    group = (["everyday"] * N_EVERYDAY + ["block"] * N_BLOCK + ["off_price"] * N_OFF
             + ["huge_off"] * N_HUGE + ["tiny_off"] * N_TINY + ["quiet"] * N_QUIET)
    # shuffle so row order carries no information
    perm = rng.permutation(len(X))
    return X[perm], np.array(group)[perm]


def direct_path_lengths(forest, X):
    """E[h(x)] from each tree's decision path: edges walked + c(samples left in the leaf)."""
    total = np.zeros(len(X))
    for tree, feats in zip(forest.estimators_, forest.estimators_features_):
        Xt = X[:, feats]
        depth = np.asarray(tree.decision_path(Xt).sum(axis=1)).ravel() - 1.0
        leaf = tree.apply(Xt)
        n_leaf = tree.tree_.n_node_samples[leaf]
        total += depth + c_of(n_leaf)
    return total / len(forest.estimators_)


def isolate(sample, target, rng):
    """Cut the sample at random (random column, random point between that column's min
    and max) and keep the side holding `target`, until it is alone. Returns the cuts."""
    pts = sample
    lo = sample.min(axis=0).copy()
    hi = sample.max(axis=0).copy()
    cuts = []
    while len(pts) > 1:
        q = int(rng.integers(2))
        a, b = pts[:, q].min(), pts[:, q].max()
        if a == b:
            break
        p = float(rng.uniform(a, b))
        left = target[q] < p
        keep = pts[:, q] < p if left else pts[:, q] >= p
        if left:
            hi[q] = min(hi[q], p)
        else:
            lo[q] = max(lo[q], p)
        cuts.append({"feature": q, "at": round(p, 5), "box": [round(v, 5) for v in (lo[0], hi[0], lo[1], hi[1])],
                     "left_in_box": int(keep.sum())})
        pts = pts[keep]
    return cuts


def main():
    rng = np.random.default_rng(SEED)
    X, group = make_trades(rng)
    planted = np.isin(group, ["off_price", "huge_off", "tiny_off", "quiet"])
    loud = np.isin(group, ["off_price", "huge_off", "tiny_off"])
    log(f"python {platform.python_version()}  numpy {np.__version__}  scikit-learn {sklearn.__version__}")
    log(f"seed {SEED}; trades {len(X)}: everyday {N_EVERYDAY}, block {N_BLOCK}, planted {int(planted.sum())} "
        f"(off-price {N_OFF}, huge+off {N_HUGE}, tiny+off {N_TINY}, quiet {N_QUIET})")

    forest = IsolationForest(n_estimators=N_TREES, max_samples=PSI, random_state=SEED).fit(X)
    s = -forest.score_samples(X)                      # anomaly score s in (0, 1]
    cpsi = float(c_of([PSI])[0])
    path = -np.log2(s) * cpsi                          # E[h(x)]
    direct = direct_path_lengths(forest, X)
    max_diff = float(np.max(np.abs(path - direct)))
    assert max_diff < 1e-9, max_diff
    log(f"forest: {N_TREES} trees, {PSI} trades per tree, height limit {int(np.ceil(np.log2(PSI)))}; "
        f"c({PSI}) = {cpsi:.4f}")
    log(f"path length from score_samples vs direct tree walk: max |diff| = {max_diff:.2e}")

    groups = {}
    for g in ["everyday", "block", "off_price", "huge_off", "tiny_off", "quiet"]:
        m = group == g
        groups[g] = {"n": int(m.sum()), "mean_path": round(float(path[m].mean()), 3),
                     "min_path": round(float(path[m].min()), 3), "max_path": round(float(path[m].max()), 3)}
        log(f"  {g:<10} n={m.sum():<5} mean path {path[m].mean():6.2f}  (min {path[m].min():5.2f}, "
            f"max {path[m].max():5.2f})")
    groups["loud_planted"] = {"n": int(loud.sum()), "mean_path": round(float(path[loud].mean()), 3)}
    groups["not_planted"] = {"n": int((~planted).sum()), "mean_path": round(float(path[~planted].mean()), 3)}

    order = np.argsort(path, kind="stable")           # shortest path first = most isolated
    rank = np.empty(len(X), int)
    rank[order] = np.arange(1, len(X) + 1)
    top = {}
    for k in TOP_K:
        sel = order[:k]
        top[str(k)] = {"flagged": k, "caught": int(planted[sel].sum()), "caught_loud": int(loud[sel].sum()),
                       "caught_quiet": int((group[sel] == "quiet").sum()),
                       "false_alarms": int((~planted[sel]).sum()),
                       "false_alarms_block": int((group[sel] == "block").sum()),
                       "false_alarms_everyday": int((group[sel] == "everyday").sum())}
        t = top[str(k)]
        log(f"flag shortest {k:>3}: caught {t['caught']:>2}/20 (loud {t['caught_loud']}/16, quiet "
            f"{t['caught_quiet']}/4); false alarms {t['false_alarms']} (block {t['false_alarms_block']}, "
            f"everyday {t['false_alarms_everyday']})")
    auto = s > 0.5                                     # sklearn contamination='auto' threshold
    auto_r = {"rule": "s > 0.5 (sklearn contamination='auto', offset_ = -0.5)", "flagged": int(auto.sum()),
              "caught": int((auto & planted).sum()), "caught_loud": int((auto & loud).sum()),
              "false_alarms": int((auto & ~planted).sum()),
              "false_alarms_block": int((auto & (group == "block")).sum())}
    assert int(forest.predict(X).tolist().count(-1)) == auto_r["flagged"]
    log(f"default threshold s > 0.5: flagged {auto_r['flagged']}, caught {auto_r['caught']}, "
        f"false alarms {auto_r['false_alarms']} (block {auto_r['false_alarms_block']})")
    quiet_ranks = sorted(int(r) for r in rank[group == "quiet"])
    loud_ranks = sorted(int(r) for r in rank[loud])
    first_all_loud = max(loud_ranks)
    fa_at_all_loud = first_all_loud - int(loud.sum()) - int(np.isin(order[:first_all_loud], np.where(group == "quiet")[0]).sum())
    log(f"loud planted ranks: {loud_ranks}")
    log(f"quiet planted ranks (of {len(X)}): {quiet_ranks}")
    log(f"all 16 loud caught by flagging the shortest {first_all_loud}; false alarms then {fa_at_all_loud}")
    block_ranks = sorted(int(r) for r in rank[group == "block"])
    log(f"block trade ranks: {block_ranks}")
    auc_all = float(roc_auc_score(planted, -path))
    auc_loud = float(roc_auc_score(loud[~(group == 'quiet')], -path[~(group == 'quiet')]))
    auc_quiet = float(roc_auc_score((group == "quiet")[~loud], -path[~loud]))
    log(f"ROC AUC (shorter path = more odd): all planted {auc_all:.3f}; loud only {auc_loud:.3f}; quiet only {auc_quiet:.3f}")

    # ---- the "one random tree" demo: an off-price planted trade vs a central everyday trade
    every_idx = np.where(group == "everyday")[0]
    centre = np.median(X[every_idx], axis=0)
    i_norm = int(every_idx[np.argmin(np.abs(X[every_idx] - centre).sum(axis=1))])
    i_odd = int(np.where(group == "off_price")[0][0])   # the first off-price trade in row order
    drng = np.random.default_rng(SEED + 1)
    others = np.setdiff1d(np.arange(len(X)), [i_odd, i_norm])

    def draw_sample():
        pick = drng.choice(others, PSI - 2, replace=False)
        return X[np.concatenate([[i_odd, i_norm], pick])]

    sample = draw_sample()
    demo = {"odd": {"index": i_odd, "trade": X[i_odd].round(5).tolist(), "cuts": isolate(sample, X[i_odd], drng)},
            "normal": {"index": i_norm, "trade": X[i_norm].round(5).tolist(),
                       "cuts": isolate(sample, X[i_norm], drng)},
            "sample_bounds": sample.min(axis=0).round(5).tolist() + sample.max(axis=0).round(5).tolist()}
    many_odd, many_norm = [], []
    for _ in range(DEMO_TREES):
        smp = draw_sample()
        many_odd.append(len(isolate(smp, X[i_odd], drng)))
        many_norm.append(len(isolate(smp, X[i_norm], drng)))
    demo["mean_cuts_over_trees"] = {"trees": DEMO_TREES, "odd": round(float(np.mean(many_odd)), 2),
                                    "normal": round(float(np.mean(many_norm)), 2)}
    demo["forest_path"] = {"odd": round(float(path[i_odd]), 3), "normal": round(float(path[i_norm]), 3)}
    log(f"demo tree: odd trade {X[i_odd].round(3).tolist()} isolated in {len(demo['odd']['cuts'])} cuts; "
        f"central everyday trade {X[i_norm].round(3).tolist()} in {len(demo['normal']['cuts'])} cuts")
    log(f"over {DEMO_TREES} random full-height trees: odd {np.mean(many_odd):.2f} cuts, "
        f"everyday {np.mean(many_norm):.2f} cuts; forest paths {path[i_odd]:.2f} vs {path[i_norm]:.2f}")

    pts = [{"size_log10": round(float(x0), 4), "gap_pct": round(float(x1), 4), "path": round(float(h), 3),
            "group": g, "rank": int(r)} for (x0, x1), h, g, r in zip(X, path, group, rank)]
    results = {
        "generated_by": "code/isolation_forest.py",
        "synthetic": True,
        "params": {"seed": SEED, "n_trades": int(len(X)), "n_everyday": N_EVERYDAY, "n_block": N_BLOCK,
                   "n_planted": int(planted.sum()), "n_loud": int(loud.sum()), "n_quiet": N_QUIET,
                   "n_off_price": N_OFF, "n_huge_off": N_HUGE, "n_tiny_off": N_TINY,
                   "n_trees": N_TREES, "psi": PSI, "height_limit": int(np.ceil(np.log2(PSI))),
                   "c_psi": round(cpsi, 4), "demo_trees": DEMO_TREES,
                   "sklearn": sklearn.__version__, "numpy": np.__version__},
        "path_check_max_abs_diff": max_diff,
        "groups": groups,
        "top_k": top,
        "default_threshold": auto_r,
        "loud_ranks": loud_ranks,
        "quiet_ranks": quiet_ranks,
        "block_ranks": block_ranks,
        "all_loud_caught_at": first_all_loud,
        "false_alarms_when_all_loud_caught": fa_at_all_loud,
        "auc": {"all_planted": round(auc_all, 4), "loud_only": round(auc_loud, 4), "quiet_only": round(auc_quiet, 4)},
        "demo": demo,
        "points": pts,
    }
    blob = json.dumps(results, indent=1, sort_keys=True) + "\n"
    (HERE / "results.json").write_text(blob)
    log(f"results.json sha256 {hashlib.sha256(blob.encode()).hexdigest()}")
    (HERE / "run.log").write_text("\n".join(LOG) + "\n")


if __name__ == "__main__":
    sys.exit(main())
