"""
Evidence for "Ten Dimensions In A Thousand" — what actually happens to
nearest-neighbour search as dimensions grow, and what does not.

The famous result is that in high dimensions everything is about equally far
from everything else, so "most similar" stops carrying information. That is
true, and it is measured here. It is also the WORST case, and real embeddings
are not it: what governs the effect is the INTRINSIC dimension of the data,
not the number of columns it is stored in.

The headline metric throughout is `nearest / farthest` — how close your
nearest neighbour is to being your farthest one. It is bounded by 0 and 1,
which the raw contrast ratio is not, and it reads directly: at 0.89, your best
match is 89% as far away as your worst.

numpy only, one seed, no wall clock:

    python dimension_evidence.py
"""

import json
import numpy as np

SEED = 20261204
RNG = np.random.default_rng(SEED)

N_POINTS = 2000
N_QUERIES = 200
AMBIENT = 512          # the "number of columns" for the intrinsic sweep
SUBSPACE_NOISE = 0.001


def dists(points, queries):
    q2 = (queries ** 2).sum(axis=1, keepdims=True)
    p2 = (points ** 2).sum(axis=1)[None, :]
    return np.sqrt(np.maximum(q2 - 2 * queries @ points.T + p2, 0.0))


def nearest_over_farthest(points, queries):
    """How close the nearest neighbour is to being the farthest. 0 = perfect
    separation, 1 = the ranking carries nothing."""
    D = dists(points, queries)
    return float(np.mean(D.min(axis=1) / D.max(axis=1)))


def on_subspace(n, ambient, intrinsic, rng, noise=SUBSPACE_NOISE):
    """n points that genuinely live in `intrinsic` dimensions, stored in
    `ambient` columns. A random orthonormal basis embeds them; a little
    isotropic noise keeps the subspace from being exactly degenerate, which is
    also what real data looks like."""
    latent = rng.standard_normal((n, intrinsic))
    basis, _ = np.linalg.qr(rng.standard_normal((ambient, intrinsic)))
    return latent @ basis.T + noise * rng.standard_normal((n, ambient))


def two_nn_dimension(points):
    """Facco et al. (2017) two-NN intrinsic-dimension estimator.

    For each point take r1 and r2, the distances to its first and second
    nearest neighbours. The ratio mu = r2/r1 is Pareto-distributed with
    exponent equal to the intrinsic dimension, so a line through the origin of
    -log(1-F) against log(mu) has that dimension as its slope.

    Ten lines, runs on anybody's own vectors, needs no labels.
    """
    D = dists(points, points)
    np.fill_diagonal(D, np.inf)
    part = np.partition(D, 1, axis=1)
    r1, r2 = part[:, 0], part[:, 1]
    keep = r1 > 0
    mu = np.sort(r2[keep] / r1[keep])
    F = np.arange(1, len(mu) + 1) / (len(mu) + 1)
    x, y = np.log(mu), -np.log(1.0 - F)
    ok = np.isfinite(x) & np.isfinite(y) & (x > 0)
    return float((x[ok] @ y[ok]) / (x[ok] @ x[ok]))


out = {"seed": SEED, "n_points": N_POINTS, "n_queries": N_QUERIES,
       "ambient": AMBIENT, "subspace_noise": SUBSPACE_NOISE}
print(f"seed={SEED}  points={N_POINTS:,}  queries={N_QUERIES}\n")

# ----------------------------------------- A. the famous result, measured
print("A. UNIFORM RANDOM DATA — the worst case, and the one everybody quotes")
print(f"   {'columns':>10}{'nearest/farthest':>20}")
print("   " + "-" * 50)
rows = []
for d in (2, 10, 50, 100, 500, 1000):
    pts, qs = RNG.random((N_POINTS, d)), RNG.random((N_QUERIES, d))
    r = nearest_over_farthest(pts, qs)
    rows.append({"dim": d, "near_over_far": r})
    print(f"   {d:>10}{r:>19.1%}   {'#' * int(round(r * 40))}")
out["uniform"] = rows
print(f"\n   At {rows[0]['dim']} columns the nearest point is "
      f"{rows[0]['near_over_far']:.0%} as far away as the farthest.")
print(f"   At {rows[-1]['dim']} it is {rows[-1]['near_over_far']:.0%}. "
      f"Best and worst match have nearly converged.\n")

# ------------------------------- B. the part that is usually left out
print("B. SAME 512 COLUMNS, DIFFERENT INTRINSIC DIMENSION")
print("   Every row is stored in 512 columns. Only the true dimension changes.")
print(f"   {'intrinsic':>10}{'nearest/farthest':>20}")
print("   " + "-" * 50)
rows = []
for k in (2, 5, 10, 25, 50, 200, 512):
    pts = on_subspace(N_POINTS, AMBIENT, k, RNG)
    qs = on_subspace(N_QUERIES, AMBIENT, k, RNG)
    r = nearest_over_farthest(pts, qs)
    rows.append({"intrinsic": k, "near_over_far": r})
    print(f"   {k:>10}{r:>19.1%}   {'#' * int(round(r * 40))}")
out["intrinsic"] = rows

lo = next(r for r in rows if r["intrinsic"] == 10)
hi = next(r for r in rows if r["intrinsic"] == AMBIENT)
out["headline"] = {"ambient": AMBIENT,
                   "low_k": lo["intrinsic"], "low": lo["near_over_far"],
                   "high_k": hi["intrinsic"], "high": hi["near_over_far"]}
print(f"\n   Ten real dimensions inside 512 columns: {lo['near_over_far']:.0%}.")
print(f"   512 real dimensions inside 512 columns: {hi['near_over_far']:.0%}.")
print("   Identical storage, identical index, completely different search.\n")

# ------------------------------------- C. so measure the one that matters
print("C. THE TWO-NN ESTIMATOR, CHECKED AGAINST KNOWN ANSWERS")
print(f"   {'true k':>10}{'estimate':>12}")
print("   " + "-" * 34)
rows = []
for k in (5, 10, 25, 50, 200):
    est = two_nn_dimension(on_subspace(1500, AMBIENT, k, RNG))
    rows.append({"true": k, "estimate": est})
    print(f"   {k:>10}{est:>12.1f}")
out["estimator"] = rows

k2 = two_nn_dimension(on_subspace(1500, AMBIENT, 2, RNG))
out["estimator_low_k_caveat"] = {"true": 2, "estimate": k2}
print(f"\n   Honest caveat: at a true dimension of 2 it returns {k2:.1f}.")
print("   The isotropic noise floor in the data is itself dimensions, and at")
print("   very low intrinsic dimension that floor is most of what is left.")
print("   The estimator is a guide to the order of magnitude, not a constant.")

with open("dimension_results.json", "w", encoding="utf-8") as fh:
    json.dump(out, fh, indent=2)
print("\nwrote dimension_results.json")
