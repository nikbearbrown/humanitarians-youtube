#!/usr/bin/env python3
"""rare_event_evidence.py — why a clean test run is not evidence of a clean system.

Numpy only. No downloads. Seed 20261225.

This is NOT about rare classes in a classifier (covered 2026-09-18) or about
rare subpopulations vanishing under recursive training (2026-10-16). It is
about DETECTION BY SAMPLING: whether a defect that occurs at rate p will show
up at all in a test of n rows, and what "zero failures" actually rules out.

Four things are measured, each in closed form and confirmed by simulation:

  1. P(see it at least once) = 1 - (1-p)^n, swept over test size.
  2. The sample size needed to be 95% confident of seeing it at least once.
  3. THE RULE OF THREE. You tested n rows and saw zero failures. The 95%
     upper confidence bound on p is approximately 3/n. That is what you have
     actually ruled out, and it is usually far weaker than people assume.
  4. The same defect's expected count at test scale vs production scale —
     which is the whole reason it reads as "only happens at scale".
"""
from __future__ import annotations
import json
import math
import numpy as np

SEED = 20261225
N_TRIALS = 200_000
P = 1e-4                      # the headline defect rate: 1 in 10,000
SIZES = [100, 1_000, 5_000, 10_000, 30_000]
PROD = 400_000                # rows a week in production
RATES = [1e-2, 1e-3, 1e-4, 1e-5]


def p_at_least_one(p: float, n: int) -> float:
    return 1.0 - (1.0 - p) ** n


def n_for_confidence(p: float, conf: float) -> float:
    """Rows needed before P(see it at least once) >= conf."""
    return math.log(1.0 - conf) / math.log(1.0 - p)


def rule_of_three(n: int) -> float:
    """95% upper bound on p after n trials with ZERO observed events.

    Exact form: 1 - 0.05**(1/n). The familiar 3/n is its approximation.
    """
    return 1.0 - 0.05 ** (1.0 / n)


def main() -> None:
    rng = np.random.default_rng(SEED)
    out = {"seed": SEED, "n_trials": N_TRIALS, "defect_rate": P,
           "production_rows": PROD}

    # --- 1. will the test see it at all? ---------------------------------
    detect = []
    for n in SIZES:
        closed = p_at_least_one(P, n)
        # simulate: number of defects in n rows ~ Binomial(n, P)
        draws = rng.binomial(n, P, size=N_TRIALS)
        sim = float((draws >= 1).mean())
        detect.append({"test_rows": n, "closed_form": closed, "simulated": sim,
                       "expected_count": n * P})
    out["detection"] = detect

    # --- 2. how many rows to be 95% sure? --------------------------------
    need = []
    for p in RATES:
        need.append({"defect_rate": p,
                     "rows_for_95pc": n_for_confidence(p, 0.95),
                     "one_in": round(1.0 / p)})
    out["rows_needed"] = need

    # --- 3. the rule of three: what zero failures rules out ---------------
    ruled = []
    for n in SIZES:
        bound = rule_of_three(n)
        # confirm by simulation: at p = bound, how often do n rows come back clean?
        draws = rng.binomial(n, bound, size=N_TRIALS)
        clean_rate = float((draws == 0).mean())
        ruled.append({"test_rows": n,
                      "p_upper_95": bound,
                      "one_in": round(1.0 / bound),
                      "approx_3_over_n": 3.0 / n,
                      "clean_run_rate_at_bound": clean_rate,
                      "defects_per_week_at_bound": bound * PROD})
    out["rule_of_three"] = ruled

    # --- 4. test scale vs production scale -------------------------------
    scale = []
    for n in SIZES:
        scale.append({"test_rows": n,
                      "expected_in_test": n * P,
                      "expected_in_production": PROD * P,
                      "ratio": PROD / n})
    out["scale_gap"] = scale

    errs = [abs(d["closed_form"] - d["simulated"]) for d in detect]
    errs += [abs(r["clean_run_rate_at_bound"] - 0.05) for r in ruled]
    out["max_abs_error_vs_simulation"] = max(errs)

    with open("rare_event_results.json", "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=2)

    # ------------------------------------------------------------ report --
    print("DETECTION — defect rate 1 in %d" % round(1 / P))
    for d in detect:
        print("  test %6d rows  P(see it) %6.1f%%  (sim %6.1f%%)  expected %.2f"
              % (d["test_rows"], d["closed_form"] * 100, d["simulated"] * 100,
                 d["expected_count"]))

    print()
    print("ROWS NEEDED for 95% confidence of seeing it once")
    for r in need:
        print("  1 in %-7d -> %12s rows" % (r["one_in"], "{:,}".format(round(r["rows_for_95pc"]))))

    print()
    print("RULE OF THREE — zero failures seen, so what is ruled out?")
    for r in ruled:
        print("  %6d clean rows -> p could still be 1 in %-7d = %8.1f defects/week at %s prod rows"
              % (r["test_rows"], r["one_in"], r["defects_per_week_at_bound"],
                 "{:,}".format(PROD)))

    print()
    print("SCALE GAP — same code, same rate")
    for s in scale[:2] + scale[-1:]:
        print("  %6d test rows: %.2f expected   |  %s production rows: %.0f expected"
              % (s["test_rows"], s["expected_in_test"],
                 "{:,}".format(PROD), s["expected_in_production"]))

    print()
    print("worst closed-form vs simulation disagreement: %.4f"
          % out["max_abs_error_vs_simulation"])


if __name__ == "__main__":
    main()
