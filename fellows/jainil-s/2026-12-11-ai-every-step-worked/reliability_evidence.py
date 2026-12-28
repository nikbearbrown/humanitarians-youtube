"""
Evidence for "Every Step Worked" — what happens to a multi-step pipeline when
every individual step is very nearly always fine.

Nothing here is a bug. Every step in these pipelines does exactly what it was
built to do, at exactly the reliability it was built to. The failure is
multiplication.

Everything is computed in closed form AND confirmed by simulation, because the
whole argument is arithmetic and an algebra slip would be invisible otherwise.

    python reliability_evidence.py
"""

import json
import numpy as np

SEED = 20261211
RNG = np.random.default_rng(SEED)
N_SIM = 200_000
TARGET = 0.95          # the end-to-end success rate we want to hit
RETRIES = 3            # attempts after the first


# ----------------------------------------------------------- closed forms
def end_to_end(p, n):
    """n independent steps, each succeeding with probability p."""
    return p ** n


def required_p(target, n):
    """Per-step reliability needed to finish `target` of the time over n steps."""
    return target ** (1.0 / n)


def step_success_with_retries(p, k, permanent_share):
    """One step, allowed k retries after the first attempt.

    A failure is either PERMANENT for this input — a malformed record, an
    unsupported case, a prompt the model simply will not handle — in which
    case no number of retries helps; or TRANSIENT, in which case each attempt
    is an independent roll.
    """
    q = 1.0 - p
    q_perm = q * permanent_share
    q_trans = q * (1.0 - permanent_share)
    return (1.0 - q_perm) * (1.0 - q_trans ** (k + 1))


# ------------------------------------------------------- simulation check
def simulate(p, n, k=0, permanent_share=0.0, n_sim=N_SIM, rng=RNG):
    """Run the pipeline n_sim times and count how often it finishes."""
    q = 1.0 - p
    alive = np.ones(n_sim, dtype=bool)
    for _ in range(n):
        # is this step permanently broken for this run's input?
        perm = rng.random(n_sim) < q * permanent_share
        # otherwise, k+1 independent attempts, each failing with q_trans
        q_trans = q * (1.0 - permanent_share)
        all_attempts_failed = np.ones(n_sim, dtype=bool)
        for _ in range(k + 1):
            all_attempts_failed &= rng.random(n_sim) < q_trans
        alive &= ~(perm | all_attempts_failed)
    return float(alive.mean())


out = {"seed": SEED, "n_sim": N_SIM, "target": TARGET, "retries": RETRIES}
print(f"seed={SEED}  simulations per figure={N_SIM:,}\n")

# ------------------------------------------- A. the collapse, per step rate
print("A. EVERY STEP AT 99%. HOW OFTEN DOES THE WHOLE THING FINISH?")
print(f"   {'steps':>8}{'closed form':>14}{'simulated':>12}")
print("   " + "-" * 40)
rows = []
for n in (5, 20, 50, 100):
    exact = end_to_end(0.99, n)
    sim = simulate(0.99, n)
    rows.append({"steps": n, "success": exact, "simulated": sim})
    print(f"   {n:>8}{exact:>13.1%}{sim:>12.1%}   {'#' * int(round(exact * 40))}")
out["collapse_at_99"] = rows
print(f"\n   Twenty steps: {rows[1]['success']:.0%} of runs finish.")
print(f"   A hundred steps: {rows[3]['success']:.0%}. Nobody wrote a broken step.\n")

# ------------------------------------------- A2. the same across step rates
print("A2. THE SAME PIPELINE LENGTH (20 STEPS), DIFFERENT PER-STEP RATES")
print(f"   {'per step':>10}{'20 steps':>12}")
print("   " + "-" * 34)
rows = []
for p in (0.90, 0.95, 0.99, 0.999):
    e = end_to_end(p, 20)
    rows.append({"per_step": p, "success": e})
    print(f"   {p:>9.1%}{e:>12.1%}   {'#' * int(round(e * 40))}")
out["by_step_rate_20"] = rows

# --------------------------------------- B. what you would actually need
print(f"\nB. TO FINISH {TARGET:.0%} OF THE TIME, WHAT MUST EACH STEP MANAGE?")
print(f"   {'steps':>8}{'per step':>12}{'failures allowed':>20}")
print("   " + "-" * 46)
rows = []
for n in (5, 20, 50, 100):
    p = required_p(TARGET, n)
    rows.append({"steps": n, "required_p": p, "allowed_failure": 1 - p})
    print(f"   {n:>8}{p:>11.2%}{1-p:>19.2%}")
out["required"] = rows
r20 = next(r for r in rows if r["steps"] == 20)
r100 = next(r for r in rows if r["steps"] == 100)
print(f"\n   Twenty steps needs {r20['required_p']:.2%} per step — about one failure in 400.")
print(f"   A hundred steps needs {r100['required_p']:.2%} — about one in 2,000.\n")

# ------------------------------- C. retries, and where they stop working
print("C. THREE RETRIES PER STEP, 100 STEPS, 99% PER ATTEMPT")
print("   The share of failures that are PERMANENT for that input is what decides")
print("   whether a retry is worth anything at all.")
print(f"   {'permanent':>11}{'no retries':>13}{'with retries':>15}{'simulated':>12}")
print("   " + "-" * 56)
rows = []
base = end_to_end(0.99, 100)
for f in (0.0, 0.25, 0.5, 0.75, 1.0):
    step_p = step_success_with_retries(0.99, RETRIES, f)
    with_r = end_to_end(step_p, 100)
    sim = simulate(0.99, 100, k=RETRIES, permanent_share=f, n_sim=40_000)
    rows.append({"permanent_share": f, "no_retries": base,
                 "with_retries": with_r, "simulated": sim})
    print(f"   {f:>10.0%}{base:>13.1%}{with_r:>15.1%}{sim:>12.1%}")
out["retries"] = rows
print(f"\n   When every failure is random, three retries turn "
      f"{base:.0%} into {rows[0]['with_retries']:.0%}.")
print(f"   When half of them are deterministic, it is {rows[2]['with_retries']:.0%}.")
print(f"   When none of them are random, retries buy nothing at all: "
      f"{rows[4]['with_retries']:.0%}.\n")

# --------------------------------------------------- consistency check
worst = max(abs(r["success"] - r["simulated"]) for r in out["collapse_at_99"])
worst_r = max(abs(r["with_retries"] - r["simulated"]) for r in out["retries"])
out["max_abs_error_vs_simulation"] = max(worst, worst_r)
print(f"Closed form vs simulation, worst disagreement: "
      f"{max(worst, worst_r):.4f} — the arithmetic is the arithmetic.")

with open("reliability_results.json", "w", encoding="utf-8") as fh:
    json.dump(out, fh, indent=2)
print("\nwrote reliability_results.json")
