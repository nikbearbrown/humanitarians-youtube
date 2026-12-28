"""Forced-turbulence run: spin up, then average E(k) in time blocks.

usage: run.py N kmax_eta tend avg_from [--seed S] [--bench STEPS]
 nu is set from the target  kmax*eta  with eps ~ P_in = 1:  eta = target/kmax,  nu = (eta^4 eps)^(1/3).
Writes run_N{N}.npz (spectra, time series, budget) and run_N{N}.log. Checkpoints every ~5 min; resumes if present.
"""
import sys, time, json, os
import numpy as np
from solver import Solver

N = int(sys.argv[1]); target = float(sys.argv[2]); tend = float(sys.argv[3]); avg_from = float(sys.argv[4])
seed = int(sys.argv[sys.argv.index("--seed") + 1]) if "--seed" in sys.argv else 1
bench = int(sys.argv[sys.argv.index("--bench") + 1]) if "--bench" in sys.argv else 0
tag = f"N{N}" + (f"_s{seed}" if seed != 1 else "")
P_in = 1.0
kmax = N / 3.0
eta_t = target / kmax
nu = (eta_t**4 * P_in) ** (1.0 / 3.0)
NB = 4  # time blocks for spread
s = Solver(N, nu, P_in=P_in, seed=seed)
ck = f"run_{tag}.ckpt.npz"
log = open(f"run_{tag}.log", "a")


def say(msg):
    print(msg, flush=True); log.write(msg + "\n"); log.flush()


ts, Es, eps, tint = [], [], [], 0.0
blk_sum = np.zeros((NB, s.nshell)); blk_n = np.zeros(NB)
budget_in = budget_diss = 0.0
if os.path.exists(ck) and not bench:
    d = np.load(ck)
    s.uh, s.t = d["uh"], float(d["t"]); blk_sum, blk_n = d["blk_sum"], d["blk_n"]
    ts, Es, eps = list(d["ts"]), list(d["Es"]), list(d["eps"])
    budget_in, budget_diss = float(d["bin"]), float(d["bdiss"])
    say(f"resumed at t={s.t:.3f}")
else:
    s.init_random()
    say(f"N={N} nu={nu:.5f} target kmax*eta={target} kmax={kmax:.2f} seed={seed} tend={tend} avg_from={avg_from}")

last_ck = time.time(); t0 = time.time(); step = 0
E_prev, d_prev = s.energy(), s.dissipation(); E_start = E_prev if not ts else Es[0]
next_sample = max(s.t, avg_from)
dt_sample = 0.02
while s.t < tend:
    # step size from the current field
    _, umax = s.nonlinear(s.uh)
    dt = min(s.dt_cfl(umax), tend - s.t)
    s.step(dt)
    step += 1
    E, d = s.energy(), s.dissipation()
    budget_in += P_in * dt; budget_diss += 0.5 * (d + d_prev) * dt; d_prev = d
    if step % 10 == 0:
        ts.append(s.t); Es.append(E); eps.append(d)
    if s.t >= next_sample and s.t >= avg_from:
        b = min(NB - 1, int(NB * (s.t - avg_from) / (tend - avg_from)))
        blk_sum[b] += s.spectrum(); blk_n[b] += 1
        next_sample += dt_sample
    if step % 200 == 0:
        up = np.sqrt(2 * E / 3); lam = np.sqrt(15 * nu * up**2 / max(d, 1e-12)); eta = (nu**3 / max(d, 1e-12)) ** 0.25
        say(f"step {step} t={s.t:.3f} dt={dt:.2e} E={E:.4f} eps={d:.4f} Re_lam={up*lam/nu:.1f} kmax*eta={kmax*eta:.2f} wall={time.time()-t0:.0f}s")
    if bench and step >= bench:
        say(f"BENCH {step} steps in {time.time()-t0:.1f}s = {(time.time()-t0)/step:.3f} s/step"); sys.exit()
    if time.time() - last_ck > 300:
        np.savez(ck, uh=s.uh, t=s.t, blk_sum=blk_sum, blk_n=blk_n, ts=ts, Es=Es, eps=eps, bin=budget_in, bdiss=budget_diss)
        last_ck = time.time()

E_end = s.energy()
# energy budget: E_end - E_start = int P dt - int eps dt
resid = (E_end - E_start) - (budget_in - budget_diss)
spec = blk_sum / np.maximum(blk_n[:, None], 1)
up = np.sqrt(2 * np.mean(Es[len(Es) // 2:]) / 3); eps_m = float(np.mean(eps[len(eps) // 2:]))
lam = np.sqrt(15 * nu * up**2 / eps_m); eta = (nu**3 / eps_m) ** 0.25
out = dict(N=N, nu=nu, kmax=kmax, eps_mean=eps_m, u_rms=float(up), Re_lambda=float(up * lam / nu), eta=float(eta),
           kmax_eta=float(kmax * eta), budget_residual=float(resid), budget_in=budget_in, budget_diss=budget_diss,
           blocks_n=blk_n.tolist(), wall_s=time.time() - t0, tend=tend, avg_from=avg_from, seed=seed)
np.savez(f"run_{tag}.npz", spec=spec, blk_n=blk_n, ts=ts, Es=Es, eps=eps, info=json.dumps(out))
say(json.dumps(out))
if os.path.exists(ck): os.remove(ck)
