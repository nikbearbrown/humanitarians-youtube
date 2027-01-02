#!/usr/bin/env python3
"""distinct_evidence.py — your unique-user count is an estimate, and the error
does not average out.

Numpy only. No database, no downloads. Seed 20270101.

Most warehouses answer COUNT(DISTINCT x) with HyperLogLog once the set gets
large, because an exact answer means holding every distinct value in memory.
The estimate is good: well under one percent at realistic precision. Three
things about it are not obvious, and this script measures all three.

  1. THE ERROR IS REAL but small, and shrinks with register count, not with
     data volume.

  2. THE ERROR IS DETERMINISTIC FOR A GIVEN SET. Re-running the query returns
     the same wrong number. A day that reads low reads low forever, so the
     error never averages out across repeated reporting.

  3. DIFFERENCES ARE MUCH WORSE THAN LEVELS. Two days estimated independently
     each carry their own error. Subtract them to get growth, and the errors
     do not cancel — they compound. A true one-percent week-over-week move is
     comfortably inside the noise.

HyperLogLog is implemented here in about thirty lines: a splitmix64 hash, a
register array, the bias-corrected harmonic mean, and the small-range
correction. No library is doing the interesting part.
"""
from __future__ import annotations
import json
import numpy as np

SEED = 20270101
P = 14                      # register bits -> m = 16,384 registers
M = 1 << P
ALPHA = 0.7213 / (1.0 + 1.079 / M)
U64 = np.uint64


def splitmix64(x: np.ndarray) -> np.ndarray:
    """A 64-bit mixer. Deterministic, and good enough to be a hash here."""
    with np.errstate(over="ignore"):
        z = (x.astype(U64) + U64(0x9E3779B97F4A7C15)).astype(U64)
        z = ((z ^ (z >> U64(30))) * U64(0xBF58476D1CE4E5B9)).astype(U64)
        z = ((z ^ (z >> U64(27))) * U64(0x94D049BB133111EB)).astype(U64)
        return (z ^ (z >> U64(31))).astype(U64)


def hll_estimate(ids: np.ndarray) -> float:
    """COUNT(DISTINCT ids), the way a warehouse actually answers it."""
    h = splitmix64(ids)
    idx = (h >> U64(64 - P)).astype(np.int64)             # top P bits: register
    rest = (h << U64(P)).astype(U64)                      # remaining bits
    # position of the first 1 bit, counting from the left, 1-based
    rho = np.where(rest == 0, 64 - P + 1,
                   64 - np.floor(np.log2(np.maximum(rest, U64(1)))).astype(np.int64))
    regs = np.zeros(M, dtype=np.int64)
    np.maximum.at(regs, idx, rho)

    est = ALPHA * M * M / np.sum(np.power(2.0, -regs))
    zeros = int(np.count_nonzero(regs == 0))
    if est <= 2.5 * M and zeros > 0:                      # small-range correction
        est = M * np.log(M / zeros)
    return float(est)


def exact(ids: np.ndarray) -> int:
    return int(np.unique(ids).size)


def make_ids(rng, n_distinct: int, repeats: float = 3.0) -> np.ndarray:
    """A day of events: n_distinct users, each seen a few times.

    The ID space is 2^40, far too large to enumerate, so draw with a little
    slack and deduplicate rather than materialising the universe.
    """
    users = np.unique(rng.integers(1, 1 << 40, size=int(n_distinct * 1.05) + 16))
    while users.size < n_distinct:                        # effectively never
        users = np.unique(np.concatenate(
            [users, rng.integers(1, 1 << 40, size=n_distinct)]))
    users = users[:n_distinct]
    hits = rng.integers(1, int(2 * repeats), size=n_distinct)
    return np.repeat(users, hits)


def main() -> None:
    rng = np.random.default_rng(SEED)
    out = {"seed": SEED, "precision_bits": P, "registers": M,
           "theoretical_rel_error_pct": 1.04 / np.sqrt(M) * 100}

    # --- 1. how wrong is it, across scales? ------------------------------
    levels = []
    for n in (1_000, 10_000, 100_000, 1_000_000):
        ids = make_ids(rng, n)
        ex, es = exact(ids), hll_estimate(ids)
        levels.append({"true_distinct": ex, "estimate": round(es, 1),
                       "abs_error": round(es - ex, 1),
                       "rel_error_pct": round((es - ex) / ex * 100, 3)})
    out["levels"] = levels

    # --- 2. is it stable? ------------------------------------------------
    ids = make_ids(rng, 250_000)
    runs = [hll_estimate(ids) for _ in range(5)]
    out["determinism"] = {
        "true_distinct": exact(ids),
        "five_runs": [round(r, 1) for r in runs],
        "all_identical": len(set(round(r, 6) for r in runs)) == 1,
    }

    # --- 3. what happens to a difference? --------------------------------
    TRUE_A, TRUE_B, TRIALS = 50_000, 50_500, 240          # exactly +1.00%
    true_growth = (TRUE_B - TRUE_A) / TRUE_A * 100
    reported = []
    for _ in range(TRIALS):
        a = hll_estimate(make_ids(rng, TRUE_A))
        b = hll_estimate(make_ids(rng, TRUE_B))
        reported.append((b - a) / a * 100)
    rep = np.array(reported)
    out["growth"] = {
        "true_growth_pct": true_growth,
        "trials": TRIALS,
        "reported_mean_pct": round(float(rep.mean()), 3),
        "reported_sd_pct": round(float(rep.std(ddof=1)), 3),
        "reported_min_pct": round(float(rep.min()), 3),
        "reported_max_pct": round(float(rep.max()), 3),
        "share_reporting_a_decline": round(float((rep < 0).mean() * 100), 1),
        "share_reporting_over_double": round(float((rep > 2 * true_growth).mean() * 100), 1),
    }

    # a drawable silhouette of that distribution, over a fixed domain
    LO, HI, BINS = -1.5, 3.5, 28
    hist, _ = np.histogram(rep, bins=BINS, range=(LO, HI))
    out["growth"]["histogram"] = {
        "x_left_pct": LO, "x_right_pct": HI, "bins": BINS,
        "curve": [round(float(v), 4) for v in (hist / hist.max())],
        # mark the region that reports a DECLINE, as a fraction of plot width
        "zero_at_fraction": round((0.0 - LO) / (HI - LO), 4),
        "true_growth_at_fraction": round((true_growth - LO) / (HI - LO), 4),
    }

    # --- 4. what the estimate buys you -----------------------------------
    out["memory"] = {
        "registers": M,
        "hll_bytes": M,                                   # one byte per register
        "exact_bytes_at_1m": 1_000_000 * 8,               # 8 bytes per int64 key
        "ratio": round(1_000_000 * 8 / M, 1),
    }

    with open("distinct_results.json", "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=2)

    # ------------------------------------------------------------ report --
    print("HYPERLOGLOG at p=%d (%s registers) — theoretical error %.2f%%"
          % (P, "{:,}".format(M), out["theoretical_rel_error_pct"]))
    print()
    print("1. HOW WRONG IS THE NUMBER")
    for l in levels:
        print("   true %9s   estimate %11s   off by %+8s  (%+.2f%%)" % (
            "{:,}".format(l["true_distinct"]), "{:,.0f}".format(l["estimate"]),
            "{:,.0f}".format(l["abs_error"]), l["rel_error_pct"]))
    print()
    d = out["determinism"]
    print("2. IS IT STABLE? true %s, five runs:" % "{:,}".format(d["true_distinct"]))
    print("   %s" % ", ".join("{:,.0f}".format(r) for r in d["five_runs"]))
    print("   identical every time: %s  -> the error never averages out"
          % d["all_identical"])
    print()
    g = out["growth"]
    print("3. A TRUE +%.2f%% DAY-OVER-DAY MOVE, MEASURED %d TIMES" % (
        g["true_growth_pct"], g["trials"]))
    print("   reported growth: mean %+.2f%%, sd %.2f%%, range %+.2f%% to %+.2f%%" % (
        g["reported_mean_pct"], g["reported_sd_pct"],
        g["reported_min_pct"], g["reported_max_pct"]))
    print("   reported a DECLINE:            %.1f%% of the time" % g["share_reporting_a_decline"])
    print("   reported MORE THAN DOUBLE it:  %.1f%% of the time" % g["share_reporting_over_double"])
    print()
    m = out["memory"]
    print("4. WHY ANYONE DOES THIS")
    print("   %s registers = %s KB, against %s MB to hold a million keys exactly (%sx)"
          % ("{:,}".format(m["registers"]), "{:,.0f}".format(m["hll_bytes"] / 1024),
             "{:,.0f}".format(m["exact_bytes_at_1m"] / 1048576), m["ratio"]))


if __name__ == "__main__":
    main()
