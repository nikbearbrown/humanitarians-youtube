"""astra_run.py — the evidence behind every number from OUR run shown in claude-hai-gpt-6-3-astra-persistent.

THREE TOY MODELS. Every input below is ASSUMED, chosen to illustrate a general idea about long-running
agents. None of them is measured, and none of them is a GPT-6.3 Astra number: OpenAI publishes no
per-step error rate, interruption rate, checkpoint interval or context limit for Persistent mode.
Plain numpy, seed 2026.

(a) ERROR COMPOUNDING. A job is a chain of N steps. Each step slips with probability e (assumed 1 %).
    Without checks the chain finishes only if no step slips: P = (1 - e)^N.
    With check-and-retry, every step is checked; a check catches a slip with probability c (assumed 90 %),
    and a caught slip is redone, up to R = 2 retries. A step still fails if a slip goes uncaught, or if
    all 1 + R attempts slip and are caught. Closed form, then a 100,000-run Monte Carlo to confirm.

(b) CHECKPOINTS. A job needs W = 10 hours of work (assumed) inside a 24-hour window. Interruptions
    (a crash, a timeout, a lost connection) arrive at random, on average every 2 hours (assumed,
    exponential gaps). Each one costs 5 minutes to get going again (assumed).
      restart from scratch : progress goes back to 0
      resume from checkpoint : progress goes back to the last checkpoint, saved every 30 min of work
    10,000 runs with the SAME interruption times for both strategies. Also one typical run (the run
    whose resume finish time is the median) kept as a trace for the chart.

(c) CONTEXT. The agent's working memory (context) holds at most L = 200,000 tokens (assumed). The task
    prompt takes 10,000 tokens; each step adds ~3,000 tokens of notes and tool output (assumed,
    log-normal). When the next step would overflow, the notes are condensed into a 20,000-token summary
    (assumed) and the run carries on. Run length 400 steps (assumed). Without condensing, the run
    stops at the first overflow.

Run:  .venv/bin/python -I youtube/brutalist/claude-hai-gpt-6-3-astra-persistent/evidence/astra_run.py
Writes evidence/astra.json and evidence/toy_{a,b,c}.png, and prints a log (saved as evidence/run.log).
"""
import json
import pathlib
import platform

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
SEED = 2026
rng = np.random.default_rng(SEED)
out = {"seed": SEED, "python": platform.python_version(), "numpy": np.__version__,
       "label": "TOY MODELS with ASSUMED inputs. Not measured data. Not GPT-6.3 Astra's numbers."}
print("TOY MODELS: every input is assumed. Not measured data, not GPT-6.3 Astra's numbers.\n")

# ============================================================================ (a) error compounding
E, C, R = 0.01, 0.90, 2          # ASSUMED: slip rate per step, chance a check catches a slip, retries
N_MAX, N_SHOW = 200, 100
n = np.arange(0, N_MAX + 1)
p_plain = (1 - E) ** n
# per-step failure with check-and-retry:
#   attempt k (k = 0..R) slips and is caught k times, then the next attempt slips uncaught  -> wrong
#   or all R + 1 attempts slip and are caught                                              -> gives up
q_step = sum((E * C) ** k * E * (1 - C) for k in range(R + 1)) + (E * C) ** (R + 1)
p_check = (1 - q_step) ** n
print("(a) ERROR COMPOUNDING (assumed: slip 1 % per step, check catches 90 %, up to 2 retries)")
print(f"    per-step failure: plain {E:.4f}, with check-and-retry {q_step:.6f}")
for k in (10, 50, 100, 200):
    print(f"    {k:3d} steps: finish without checks {p_plain[k]:6.1%}   with check-and-retry {p_check[k]:6.1%}")

# Monte Carlo confirmation at N_SHOW steps
RUNS = 100_000
slips = rng.random((RUNS, N_SHOW)) < E
mc_plain = float((~slips.any(axis=1)).mean())
step_fail = np.zeros((RUNS, N_SHOW), dtype=bool)
pending = np.ones((RUNS, N_SHOW), dtype=bool)  # attempt still needed
for k in range(R + 1):
    slip = rng.random((RUNS, N_SHOW)) < E
    caught = rng.random((RUNS, N_SHOW)) < C
    step_fail |= pending & slip & ~caught                       # uncaught slip -> wrong result
    pending = pending & slip & caught                           # caught -> try again
step_fail |= pending                                            # every attempt slipped and was caught -> gave up
mc_check = float((~step_fail.any(axis=1)).mean())
print(f"    Monte Carlo, {RUNS:,} runs of {N_SHOW} steps: without checks {mc_plain:.1%}, with check-and-retry {mc_check:.1%}")
assert abs(mc_plain - p_plain[N_SHOW]) < 0.01 and abs(mc_check - p_check[N_SHOW]) < 0.01
out["a"] = {
    "assumed": {"slip_per_step": E, "check_catches": C, "retries": R},
    "q_step_check": q_step, "n_show": N_SHOW,
    "plain_at_show": float(p_plain[N_SHOW]), "check_at_show": float(p_check[N_SHOW]),
    "mc_runs": RUNS, "mc_plain": mc_plain, "mc_check": mc_check,
    "curve_n": n[::5].tolist(), "curve_plain": p_plain[::5].round(4).tolist(), "curve_check": p_check[::5].round(4).tolist(),
}

# ============================================================================ (b) checkpoints
WORK, WINDOW, GAP, COST, CKPT = 10.0, 24.0, 2.0, 5 / 60, 0.5   # ASSUMED, hours
RUNS_B = 10_000


def run_job(gaps, resume, trace=False):
    """Simulate one run. gaps: exponential gaps (hours) between interruptions. Returns finish time
    (np.inf if not done within WINDOW) and, if trace, a list of (t, progress) points."""
    t, prog, i = 0.0, 0.0, 0
    pts = [(0.0, 0.0)] if trace else None
    next_int = gaps[0]
    while True:
        need = WORK - prog
        if t + need <= next_int and t + need <= WINDOW:              # finishes before next interruption
            t += need
            if trace:
                pts.append((t, WORK))
            return t, pts
        stop = min(next_int, WINDOW)
        prog += stop - t
        t = stop
        if trace:
            pts.append((t, prog))
        if t >= WINDOW:
            return np.inf, pts
        prog = (np.floor(prog / CKPT) * CKPT) if resume else 0.0      # lose work since last save / all work
        if trace:
            pts.append((t, prog))
        t += COST                                                     # time to get going again
        if trace:
            pts.append((t, prog))
        i += 1
        next_int = t + gaps[i]


all_gaps = rng.exponential(GAP, size=(RUNS_B, 200))
fin_restart = np.array([run_job(g, False)[0] for g in all_gaps])
fin_resume = np.array([run_job(g, True)[0] for g in all_gaps])
done_restart = float(np.isfinite(fin_restart).mean())
done_resume = float(np.isfinite(fin_resume).mean())
med_resume = float(np.median(fin_resume[np.isfinite(fin_resume)]))
n_int = np.array([np.searchsorted(np.cumsum(g), WINDOW) for g in all_gaps])
print("\n(b) CHECKPOINTS (assumed: 10 h of work, 24 h window, an interruption every 2 h on average,")
print("    5 min to restart, a checkpoint every 30 min of work)")
print(f"    {RUNS_B:,} runs, same interruptions for both strategies")
print(f"    finished within 24 h: restart from scratch {done_restart:.1%}   resume from checkpoint {done_resume:.1%}")
print(f"    resume: median finish {med_resume:.1f} h; interruptions in 24 h: median {np.median(n_int):.0f}")
# typical run: resume finish time closest to the median, and restart not finished (the common case)
cand = np.where(np.isfinite(fin_resume) & ~np.isfinite(fin_restart))[0]
typ = int(cand[np.argmin(np.abs(fin_resume[cand] - med_resume))])
t_res, tr_res = run_job(all_gaps[typ], True, trace=True)
t_rst, tr_rst = run_job(all_gaps[typ], False, trace=True)
# actual interruption times in this run (they include the 5-min restarts): where the restart trace drops
ints = np.array([a[0] for a, b in zip(tr_rst, tr_rst[1:]) if a[0] == b[0] and b[1] < a[1]])
print(f"    typical run #{typ}: resume finishes at {t_res:.1f} h; restart {'finishes at %.1f h' % t_rst if np.isfinite(t_rst) else 'not finished'}; "
      f"best restart progress {max(p for _, p in tr_rst):.1f} h of {WORK:.0f}")
out["b"] = {
    "assumed": {"work_h": WORK, "window_h": WINDOW, "mean_gap_h": GAP, "restart_cost_h": COST, "checkpoint_h": CKPT},
    "runs": RUNS_B, "done_restart": done_restart, "done_resume": done_resume, "median_finish_resume_h": med_resume,
    "typical_run": typ, "typical_finish_resume_h": t_res,
    "typical_best_restart_h": max(p for _, p in tr_rst),
    "trace_resume": [[round(a, 3), round(b, 3)] for a, b in tr_res],
    "trace_restart": [[round(a, 3), round(b, 3)] for a, b in tr_rst],
    "interruptions": [round(float(x), 3) for x in ints[ints < WINDOW]],
}

# ============================================================================ (c) context
LIMIT, PROMPT, STEP_MEAN, SUMMARY, STEPS = 200_000, 10_000, 3_000, 20_000, 400   # ASSUMED, tokens
SIG = 0.5
step_tok = rng.lognormal(np.log(STEP_MEAN) - SIG ** 2 / 2, SIG, size=STEPS)
ctx, series, condense_at = PROMPT, [PROMPT], []
stop_plain = None
c0 = PROMPT
for s in range(STEPS):
    c0 += step_tok[s]
    if stop_plain is None and c0 > LIMIT:
        stop_plain = s                      # steps completed before the first overflow
    if ctx + step_tok[s] > LIMIT:
        condense_at.append(s)
        series.append(ctx)                  # peak just before condensing
        ctx = SUMMARY
        series.append(ctx)
    ctx += step_tok[s]
    series.append(ctx)
print("\n(c) CONTEXT (assumed: 200,000-token limit, 10,000-token prompt, ~3,000 tokens per step,")
print("    condensed to a 20,000-token summary, 400 steps)")
print(f"    without condensing: stops after step {stop_plain} (of {STEPS})")
print(f"    with condensing: all {STEPS} steps, condensed {len(condense_at)} times, at steps {condense_at}")
# chart series: context after each step, per step index (peaks kept)
ctx2, per_step, peaks = PROMPT, [], []
for s in range(STEPS):
    if ctx2 + step_tok[s] > LIMIT:
        peaks.append([s, round(ctx2)])
        ctx2 = SUMMARY
    ctx2 += step_tok[s]
    per_step.append(round(ctx2))
out["c"] = {
    "assumed": {"limit": LIMIT, "prompt": PROMPT, "step_mean": STEP_MEAN, "summary": SUMMARY, "steps": STEPS},
    "stop_plain": stop_plain, "condensed": len(condense_at), "condense_at": condense_at,
    "per_step": per_step, "peaks": peaks, "total_step_tokens": round(float(step_tok.sum())),
}

(HERE / "astra.json").write_text(json.dumps(out, indent=1) + "\n")
print("\nwrote evidence/astra.json")

# ---------------------------------------------------------------------------- charts (evidence only)
try:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    INK, ACC, GREY = "#3D3929", "#A44A32", "#888273"
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.plot(n, p_plain, color=GREY, lw=2.5, label="no checks")
    ax.plot(n, p_check, color=ACC, lw=2.5, label="check + retry")
    ax.axvline(N_SHOW, color=INK, ls=":", lw=1)
    ax.set(xlabel="steps in the job", ylabel="chance of finishing", ylim=(0, 1.02),
           title="(a) TOY: 1 % slip per step (assumed)")
    ax.legend(); fig.tight_layout(); fig.savefig(HERE / "toy_a.png", dpi=150); plt.close(fig)

    fig, ax = plt.subplots(figsize=(7, 4))
    for tr, col, lab in ((tr_rst, GREY, "restart from scratch"), (tr_res, ACC, "resume from checkpoint")):
        a = np.array(tr); ax.plot(a[:, 0], a[:, 1], color=col, lw=2.5, label=lab)
    for x in out["b"]["interruptions"]:
        ax.axvline(x, color=INK, lw=0.6, alpha=0.4)
    ax.set(xlabel="hours", ylabel="hours of work done", xlim=(0, 24), ylim=(0, WORK + 0.5),
           title=f"(b) TOY: one typical run #{typ} (assumed rates)")
    ax.legend(); fig.tight_layout(); fig.savefig(HERE / "toy_b.png", dpi=150); plt.close(fig)

    fig, ax = plt.subplots(figsize=(7, 4))
    ax.plot(np.arange(1, STEPS + 1), np.array(per_step) / 1000, color=ACC, lw=1.8, label="with condensing")
    ax.axhline(LIMIT / 1000, color=INK, ls="--", lw=1, label="limit (assumed)")
    ax.axvline(stop_plain, color=GREY, ls=":", lw=1.5, label=f"no condensing stops (step {stop_plain})")
    ax.set(xlabel="step", ylabel="context (thousand tokens)", title="(c) TOY: context with condensing (assumed)")
    ax.legend(loc="lower right"); fig.tight_layout(); fig.savefig(HERE / "toy_c.png", dpi=150); plt.close(fig)
    print("wrote evidence/toy_a.png, toy_b.png, toy_c.png")
except ImportError:
    print("matplotlib not available: charts skipped")
