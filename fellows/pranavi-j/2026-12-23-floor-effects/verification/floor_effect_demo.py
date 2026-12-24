#!/usr/bin/env python3
"""
floor_effect_demo.py -- a real, from-scratch, reproducible local demo of the
general FLOOR EFFECT mechanism (this video's B05 FALSIFIABILITY claim).

Generic toy scorer, unrelated to any specific project: a "ticket severity"
scorer that starts every item at a fixed BASELINE score and only ever ADDS
points for real signal (never subtracts) -- the same shape as the real,
already-fixed K1 bug this video uses as its hook (calculateBasicUrgency() /
determineImpactLevel() in mycroft's scripts/regulatory-intel/workflow.dev.json,
see /Users/pranavijs/mycroft/scripts/regulatory-intel/K1-VERIFICATION.md,
confirmed by direct read 2026-12-23) -- but this demo is a SEPARATE, synthetic
toy, not a re-run of the real K1 data. It exists to make one falsifiable claim
checkable independent of any one real bug:

  A FLOOR EFFECT is provable ALGEBRAICALLY from the scorer's own definition
  (floor >= boundary) -- it does not require running any data at all, and no
  amount of real-world data can ever populate the dead tier. This is a
  DIFFERENT, STRONGER claim than "this category is rare", which is an
  empirical, data-dependent fact that random data CAN occasionally satisfy.

Three scenarios, same N=100,000 simulated items each (random signal draws,
seeded for reproducibility):

  A) FLOOR EFFECT (floor == boundary, exactly K1's shape before its fix):
     baseline=5, Low/Medium boundary at score>=5. Every single item, even
     one with zero real signal (signal_points=0), scores exactly 5 and is
     bucketed Medium. Low is unreachable BY CONSTRUCTION -- 0/100000, and a
     short direct proof shows this holds for EVERY possible signal_points
     value >= 0, not just the ones sampled.

  B) FIXED (floor < boundary, exactly K1's one-character fix): baseline=5,
     Low/Medium boundary moved to score>=6. Zero-signal items now score 5,
     which is < 6, so they correctly fall through to Low.

  C) MERELY RARE (no floor effect at all -- a genuinely low-probability
     category): a scorer whose Low tier requires a rare random condition
     (p=0.004 per item) uncorrelated with any structural floor. Over the
     same N=100,000 items, Low is reached a small but NONZERO number of
     times -- the contrast the falsifiability beat needs: "rare" still
     shows up eventually; "floor-equals-boundary" structurally never does,
     no matter how large N grows.

Run: python3 floor_effect_demo.py > demo_output.txt
"""
import random

N = 100_000
SEED = 20261223  # this reel's slug date, for a deterministic, reproducible run

random.seed(SEED)


def run_scenario_floor_effect():
    """A) baseline=5, Medium boundary is score>=5 -- floor == boundary."""
    baseline = 5
    low_count = 0
    medium_count = 0
    for _ in range(N):
        signal_points = random.choice([0, 0, 0, 1, 2, 3, 4])  # mostly zero signal
        score = baseline + signal_points  # only ever adds, never subtracts
        if score >= 5:
            medium_count += 1
        else:
            low_count += 1
    return low_count, medium_count


def run_scenario_fixed():
    """B) baseline=5, Medium boundary moved to score>=6 -- floor < boundary."""
    baseline = 5
    low_count = 0
    medium_count = 0
    for _ in range(N):
        signal_points = random.choice([0, 0, 0, 1, 2, 3, 4])
        score = baseline + signal_points
        if score >= 6:
            medium_count += 1
        else:
            low_count += 1
    return low_count, medium_count


def run_scenario_merely_rare():
    """C) No floor effect -- Low requires a rare, uncorrelated random flag."""
    low_count = 0
    other_count = 0
    for _ in range(N):
        rare_flag = random.random() < 0.004  # p=0.4% per item, by construction
        if rare_flag:
            low_count += 1
        else:
            other_count += 1
    return low_count, other_count


def algebraic_proof_floor_equals_boundary():
    """Direct proof, no sampling: for baseline=5 and boundary>=5, is there ANY
    signal_points >= 0 (integer) for which score < 5? score = 5 + signal_points,
    signal_points >= 0 => score >= 5 always. Check all signal_points 0..999
    exhaustively (far beyond any realistic keyword-boost count) and confirm
    zero counterexamples."""
    baseline = 5
    boundary = 5
    counterexamples = [sp for sp in range(0, 1000) if (baseline + sp) < boundary]
    return counterexamples


if __name__ == "__main__":
    print("Real local demo -- floor_effect_demo.py")
    print(f"N = {N} simulated items per scenario, seed = {SEED}")
    print()

    print("=" * 78)
    print("  A) FLOOR EFFECT -- baseline=5, Medium boundary score>=5 (floor == boundary)")
    print("=" * 78)
    low_a, med_a = run_scenario_floor_effect()
    print(f"Low: {low_a} / {N}   Medium: {med_a} / {N}")
    print("Every item, even zero real signal, scores >= 5 -- Low is unreachable.")
    print()

    print("=" * 78)
    print("  B) FIXED -- baseline=5, Medium boundary moved to score>=6 (floor < boundary)")
    print("=" * 78)
    low_b, med_b = run_scenario_fixed()
    print(f"Low: {low_b} / {N}   Medium: {med_b} / {N}")
    print("Zero-signal items (score=5) now correctly fall through to Low.")
    print()

    print("=" * 78)
    print("  C) MERELY RARE -- Low requires a rare, uncorrelated condition (p=0.004)")
    print("=" * 78)
    low_c, other_c = run_scenario_merely_rare()
    print(f"Low: {low_c} / {N}   Other: {other_c} / {N}")
    print("Low is uncommon but NOT impossible -- it shows up a nonzero number of")
    print("times. This is the contrast with scenario A: 'rare' is a fact about the")
    print("data; 'floor == boundary' is a fact about the instrument's own formula.")
    print()

    print("=" * 78)
    print("  ALGEBRAIC PROOF -- scenario A's zero is not a sampling artifact")
    print("=" * 78)
    counterexamples = algebraic_proof_floor_equals_boundary()
    print(f"signal_points tested: 0..999 (integers). Counterexamples where "
          f"baseline+signal_points < boundary: {len(counterexamples)}")
    print("Zero counterexamples -- Low is unreachable for EVERY possible input, "
          "not just the ones sampled above. This is what makes a floor effect "
          "provable from the scorer's definition alone, before touching any "
          "live data.")
    print()

    print("Summary: scenario A (floor==boundary) -> 0/{0} Low, proven impossible "
          "for all inputs, not merely unsampled. Scenario B (floor<boundary, the "
          "one-number fix) -> {1}/{0} Low, correctly populated. Scenario C "
          "(merely rare, no floor effect) -> {2}/{0} Low, uncommon but reached. "
          "This is the same shape as the real K1 fix (baseline 5, Medium "
          "threshold raised from >=5 to >=6) confirmed by direct read of "
          "/Users/pranavijs/mycroft/scripts/regulatory-intel/K1-VERIFICATION.md "
          "on 2026-12-23 -- this script is a separate, synthetic illustration "
          "of the general mechanism, not a re-run of the real K1 data.".format(N, low_b, low_c))
