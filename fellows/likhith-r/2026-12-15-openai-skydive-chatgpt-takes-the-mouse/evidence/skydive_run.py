"""skydive_run.py — the evidence behind every number from OUR run shown in claude-hai-openai-skydive.

Two parts, both plain numpy (seed 2026):

(a) TOY MODEL — NOT OpenAI's measurements. A 30-action task done two ways, with clearly ASSUMED
    per-step timings (seconds). The screenshot loop pays capture + upload + model + act + app wait on
    every step, one after another. The streaming agent sees a live feed, so capture/upload shrink to a
    frame interval and the model reacts faster; the app still takes the same time to respond.
    We run it once with the median timings, then 10,000 times with seeded log-normal jitter (sigma 0.3)
    to show the gap is not an artefact of one set of numbers.

(b) AMDAHL'S LAW from OpenAI's own published numbers ("Meet Skydive", 2026-12-14):
    old task 11 min, new task 2 min (OSWorld 2.1), per-action response time 17x faster (Default tier).
    Overall speed-up S = 11 / 2 = 5.5. Amdahl (1967): S = 1 / ((1 - p) + p / s), where p is the share of
    the OLD task time that got faster (the agent's own see-and-act steps) and s = 17. Solve for p.
    The remaining 1 - p is time that did not speed up: waiting for apps and websites.
    Also: the 26x (Fastest tier) variant, and the curve S(s) for several wait shares (chart).

Run:  .venv/bin/python -I youtube/brutalist/claude-hai-openai-skydive/evidence/skydive_run.py
Writes evidence/skydive.json, evidence/amdahl_chart.png and prints a log (saved as evidence/run.log).
"""
import json
import pathlib
import platform

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
SEED = 2026
rng = np.random.default_rng(SEED)
out = {"seed": SEED, "python": platform.python_version(), "numpy": np.__version__}

# ----------------------------------------------------------------------------- (a) toy model
N_ACTIONS = 30
# ASSUMED timings, seconds per step. Illustrative only; OpenAI publishes no per-step milliseconds.
LOOP = {"capture": 0.3, "upload": 0.4, "model": 2.0, "act": 0.2, "app": 0.6}
STREAM = {"next frame": 0.05, "model": 0.25, "act": 0.2, "app": 0.6}

loop_step = sum(LOOP.values())
stream_step = sum(STREAM.values())
loop_total = N_ACTIONS * loop_step
stream_total = N_ACTIONS * stream_step
print("(a) TOY MODEL — assumed timings, not OpenAI's measurements")
print(f"    screenshot loop per step {LOOP} = {loop_step:.2f} s")
print(f"    streaming agent per step {STREAM} = {stream_step:.2f} s")
print(f"    30 actions: loop {loop_total:.1f} s, streaming {stream_total:.1f} s, ratio {loop_total / stream_total:.2f}x")
# share of the loop's time that is waiting on the app
loop_app_share = LOOP["app"] / loop_step
stream_app_share = STREAM["app"] / stream_step
print(f"    app wait share: loop {loop_app_share:.1%}, streaming {stream_app_share:.1%}")

TRIALS, SIGMA = 10_000, 0.3


def jitter(timings):
    """Total time for N_ACTIONS steps, each phase log-normal around its median (seeded)."""
    tot = np.zeros(TRIALS)
    for v in timings.values():
        tot += (v * rng.lognormal(0.0, SIGMA, size=(TRIALS, N_ACTIONS))).sum(axis=1)
    return tot


jl, js = jitter(LOOP), jitter(STREAM)
ratio = jl / js
print(f"    10,000 jittered runs (log-normal sigma {SIGMA}): loop median {np.median(jl):.1f} s, "
      f"streaming median {np.median(js):.1f} s, ratio median {np.median(ratio):.2f}x "
      f"(5th-95th pct {np.percentile(ratio, 5):.2f}-{np.percentile(ratio, 95):.2f}x)")

# per-step timeline for the scene (cumulative seconds at the end of each action)
loop_cum = np.cumsum(np.full(N_ACTIONS, loop_step))
stream_cum = np.cumsum(np.full(N_ACTIONS, stream_step))
assert abs(loop_cum[-1] - loop_total) < 1e-9 and abs(stream_cum[-1] - stream_total) < 1e-9
out["toy"] = {
    "label": "toy model, assumed timings, not OpenAI's measurements",
    "n_actions": N_ACTIONS, "loop": LOOP, "stream": STREAM,
    "loop_step": round(loop_step, 2), "stream_step": round(stream_step, 2),
    "loop_total": round(loop_total, 1), "stream_total": round(stream_total, 1),
    "ratio": round(loop_total / stream_total, 2),
    "loop_app_share": round(loop_app_share, 3), "stream_app_share": round(stream_app_share, 3),
    "jitter": {"trials": TRIALS, "sigma": SIGMA, "loop_median": round(float(np.median(jl)), 1),
               "stream_median": round(float(np.median(js)), 1), "ratio_median": round(float(np.median(ratio)), 2),
               "ratio_p05": round(float(np.percentile(ratio, 5)), 2), "ratio_p95": round(float(np.percentile(ratio, 95)), 2)},
}

# ----------------------------------------------------------------------------- (b) Amdahl
OLD_MIN, NEW_MIN = 11.0, 2.0          # OpenAI: "around 2 minutes per task compared to 11 minutes before"
S_ACT = {"default": 17.0, "fastest": 26.0}
S = OLD_MIN / NEW_MIN                 # 5.5


def amdahl(p, s):
    return 1.0 / ((1.0 - p) + p / s)


def solve_p(S, s):
    # 1/S = 1 - p + p/s  ->  p = (1 - 1/S) / (1 - 1/s)
    return (1.0 - 1.0 / S) / (1.0 - 1.0 / s)


print("\n(b) AMDAHL from OpenAI's numbers: 11 min -> 2 min overall, actions 17x faster (Default)")
amd = {"old_min": OLD_MIN, "new_min": NEW_MIN, "overall": S}
for k, s in S_ACT.items():
    p = solve_p(S, s)
    assert abs(amdahl(p, s) - S) < 1e-12
    act_old, wait_old = p * OLD_MIN, (1 - p) * OLD_MIN
    act_new = act_old / s
    assert abs(act_new + wait_old - NEW_MIN) < 1e-9   # the 2 minutes come back out
    cap = 1.0 / (1.0 - p)                              # infinitely fast actions
    print(f"    s = {s:>4.0f}x: p = {p:.4f} ({p:.1%} of the old time was the agent's own steps), "
          f"wait = {1 - p:.1%} = {wait_old:.2f} min; new = {act_new:.2f} min actions + {wait_old:.2f} min wait "
          f"= {act_new + wait_old:.2f} min; ceiling with instant actions = {cap:.1f}x")
    amd[k] = {"s": s, "p": round(p, 4), "wait": round(1 - p, 4), "act_old_min": round(act_old, 2),
              "wait_min": round(wait_old, 2), "act_new_min": round(act_new, 2), "ceiling": round(cap, 1)}

# curves: overall speed-up vs action speed-up for several wait shares
s_grid = np.linspace(1, 30, 59)
waits = [0.05, round(1 - amd["default"]["p"], 2), 0.25, 0.5]
curves = {f"{w:.2f}": [round(float(amdahl(1 - w, s)), 3) for s in s_grid] for w in waits}
for w in waits:
    print(f"    wait {w:.0%}: S(17) = {amdahl(1 - w, 17):.2f}x, S(30) = {amdahl(1 - w, 30):.2f}x, ceiling {1 / w:.1f}x")
amd["curves"] = {"s": [round(float(x), 2) for x in s_grid], "waits": [f"{w:.2f}" for w in waits], "S": curves}
out["amdahl"] = amd

(HERE / "skydive.json").write_text(json.dumps(out, indent=1) + "\n")
print("\nwrote", HERE / "skydive.json")

# ----------------------------------------------------------------------------- chart (evidence copy)
try:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(8, 5), dpi=150)
    for w in waits:
        lw = 3 if f"{w:.2f}" == f"{1 - amd['default']['p']:.2f}" else 1.5
        ax.plot(s_grid, curves[f"{w:.2f}"], lw=lw, label=f"{w:.0%} of old time waiting on apps")
    ax.scatter([17], [S], color="#A44A32", zorder=5)
    ax.annotate("OpenAI: 17x actions, 11 -> 2 min (5.5x)", (17, S), (9.5, 7.6),
                arrowprops=dict(arrowstyle="->", color="#A44A32"), color="#A44A32")
    ax.plot(s_grid, s_grid, ls=":", color="grey", lw=1, label="no waiting (ideal)")
    ax.set_xlabel("action speed-up s (x)")
    ax.set_ylabel("overall task speed-up S (x)")
    ax.set_ylim(0, 12)
    ax.set_title("Amdahl's law: S = 1 / ((1 - p) + p / s)")
    ax.legend(fontsize=8, loc="upper left")
    ax.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(HERE / "amdahl_chart.png")
    print("wrote", HERE / "amdahl_chart.png")
except ImportError:
    print("matplotlib missing: chart skipped (the on-screen chart is drawn from skydive.json)")
