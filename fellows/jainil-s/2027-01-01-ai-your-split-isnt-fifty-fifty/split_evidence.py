#!/usr/bin/env python3
"""split_evidence.py — the A/B split you trust, measured.

Numpy only. No downloads. Seed 20270102.

Three things about bucketing users into A and B, in increasing order of how
much they cost you and how rarely anyone checks:

  1. SIZE IMBALANCE. Even a perfect hash does not give you 50/50. It gives
     you 50/50 plus binomial noise, and at realistic traffic that noise is
     large enough to trip a sample-ratio-mismatch alarm fairly often.

  2. THE SPLIT NEVER CHANGES. Hash the user id with no experiment salt and
     every experiment you ever run uses the SAME split. The same people are
     in A forever. Overlap between two "independent" experiments is not the
     50% you would expect. It is 100%.

  3. THAT COSTS YOU A MEASUREMENT. If experiment one left a persistent
     effect on its treatment group, experiment two inherits it, because
     experiment two's treatment group is the same set of people. The
     measured effect of experiment two is then wrong, and nothing about the
     split looks suspicious.

The fix is one string concatenation, which is why this is worth knowing.
"""
from __future__ import annotations
import json
import numpy as np

SEED = 20270102
U64 = np.uint64


def splitmix64(x: np.ndarray) -> np.ndarray:
    with np.errstate(over="ignore"):
        z = (x.astype(U64) + U64(0x9E3779B97F4A7C15)).astype(U64)
        z = ((z ^ (z >> U64(30))) * U64(0xBF58476D1CE4E5B9)).astype(U64)
        z = ((z ^ (z >> U64(27))) * U64(0x94D049BB133111EB)).astype(U64)
        return (z ^ (z >> U64(31))).astype(U64)


def bucket(user_ids: np.ndarray, salt: int = 0) -> np.ndarray:
    """True = treatment. `salt` is the experiment id mixed into the hash."""
    with np.errstate(over="ignore"):
        keyed = (user_ids.astype(U64) * U64(0x100000001B3)
                 + U64(salt)).astype(U64)
    return (splitmix64(keyed) & U64(1)).astype(bool)


def main() -> None:
    rng = np.random.default_rng(SEED)
    out = {"seed": SEED}

    users = np.arange(1, 200_001, dtype=np.int64)

    # --- 1. size imbalance at realistic traffic --------------------------
    sizes = []
    for n in (1_000, 10_000, 100_000):
        diffs = []
        for exp in range(400):
            t = bucket(users[:n], salt=exp)
            a, b = int(t.sum()), int(n - t.sum())
            diffs.append(abs(a - b) / n * 100)
        d = np.array(diffs)
        sizes.append({
            "users": n,
            "mean_imbalance_pct": round(float(d.mean()), 3),
            "p95_imbalance_pct": round(float(np.percentile(d, 95)), 3),
            "worst_imbalance_pct": round(float(d.max()), 3),
            "share_over_1pct": round(float((d > 1.0).mean() * 100), 1),
        })
    out["imbalance"] = sizes

    # --- 2. no salt: every experiment is the same experiment -------------
    n = 100_000
    u = users[:n]
    unsalted_1 = bucket(u, salt=0)
    unsalted_2 = bucket(u, salt=0)          # a "different" experiment, same code
    salted_1 = bucket(u, salt=101)
    salted_2 = bucket(u, salt=202)
    out["reuse"] = {
        "users": n,
        "unsalted_same_arm_pct": round(float((unsalted_1 == unsalted_2).mean() * 100), 1),
        "salted_same_arm_pct": round(float((salted_1 == salted_2).mean() * 100), 1),
        "expected_if_independent_pct": 50.0,
    }

    # --- 3. what that costs the next experiment --------------------------
    # Experiment one leaves a lasting +8% lift on whoever it treated.
    CARRY = 0.08
    TRUE_EFFECT = 0.05                       # experiment two's real effect
    base = rng.normal(100.0, 20.0, size=n)
    treated_by_exp1 = unsalted_1
    carried = base * np.where(treated_by_exp1, 1.0 + CARRY, 1.0)

    def measure(arm: np.ndarray) -> float:
        obs = carried * np.where(arm, 1.0 + TRUE_EFFECT, 1.0)
        return float(obs[arm].mean() / obs[~arm].mean() - 1.0) * 100

    naive = measure(bucket(u, salt=0))       # same split as experiment one
    resal = measure(bucket(u, salt=777))     # a fresh split
    out["carryover"] = {
        "exp1_lasting_lift_pct": CARRY * 100,
        "exp2_true_effect_pct": TRUE_EFFECT * 100,
        "measured_with_same_split_pct": round(naive, 2),
        "measured_with_fresh_split_pct": round(resal, 2),
        "overstatement_pct_points": round(naive - TRUE_EFFECT * 100, 2),
        "overstatement_multiple": round(naive / (TRUE_EFFECT * 100), 2),
    }

    with open("split_results.json", "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=2)

    # ------------------------------------------------------------ report --
    print("1. SIZE IMBALANCE, 400 experiments at each size")
    for s in sizes:
        print("   %9s users: mean %.2f%%  p95 %.2f%%  worst %.2f%%  over 1%%: %.1f%% of runs"
              % ("{:,}".format(s["users"]), s["mean_imbalance_pct"],
                 s["p95_imbalance_pct"], s["worst_imbalance_pct"], s["share_over_1pct"]))
    print()
    r = out["reuse"]
    print("2. TWO EXPERIMENTS, %s users — how many land in the SAME arm?"
          % "{:,}".format(r["users"]))
    print("   no salt:  %.1f%%" % r["unsalted_same_arm_pct"])
    print("   salted:   %.1f%%" % r["salted_same_arm_pct"])
    print("   expected if independent: %.1f%%" % r["expected_if_independent_pct"])
    print()
    c = out["carryover"]
    print("3. EXPERIMENT TWO, when experiment one left a +%.0f%% lift behind"
          % c["exp1_lasting_lift_pct"])
    print("   true effect of experiment two:      %+.2f%%" % c["exp2_true_effect_pct"])
    print("   measured on the SAME split:         %+.2f%%   (%.1fx the truth)"
          % (c["measured_with_same_split_pct"], c["overstatement_multiple"]))
    print("   measured on a FRESH split:          %+.2f%%" % c["measured_with_fresh_split_pct"])


if __name__ == "__main__":
    main()
