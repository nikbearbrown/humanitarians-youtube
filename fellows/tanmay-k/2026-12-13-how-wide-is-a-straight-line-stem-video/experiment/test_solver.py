"""Self-tests for solver.py. Cheap (N = 32). Prints PASS/FAIL per check with the numbers."""
import numpy as np
from solver import Solver

ok = True


def check(name, value, cond, detail=""):
    global ok
    ok &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name + f"  {value}  {detail}")


# 1. nonlinear term conserves energy exactly (dealiased, projected): sum Re(N . conj u) = 0
s = Solver(32, 0.01, seed=3)
s.init_random()
nh, _ = s.nonlinear(s.uh)
tr = float((s.w * (nh * np.conj(s.uh)).real.sum(0)).sum())
scale = float((s.w * (np.abs(nh) ** 2).sum(0)).sum()) ** 0.5 * float((s.w * (np.abs(s.uh) ** 2).sum(0)).sum()) ** 0.5
check("nonlinear transfer sums to zero", f"{tr/scale:.2e}", abs(tr / scale) < 1e-12, "(relative; roundoff expected)")

# 2. field stays divergence-free through steps
s.nu = 0.01
for _ in range(20):
    s.step(1e-3, forced=False)
check("divergence after 20 steps", f"{s.divergence_max():.2e}", s.divergence_max() < 1e-10)

# 3. Parseval: shell spectrum sums to the total energy
check("sum of E(k) = energy", f"{s.spectrum().sum():.12f} vs {s.energy():.12f}", abs(s.spectrum().sum() - s.energy()) < 1e-12)

# 4. Taylor-Green: exact initial energy 1/8 and exact initial dissipation 0.75*nu
nu = 0.05
t = Solver(32, nu)
t.init_taylor_green()
E0, eps0 = t.energy(), t.dissipation()
check("TG energy at t=0 (exact 0.125)", f"{E0:.12f}", abs(E0 - 0.125) < 1e-12)
check("TG dissipation at t=0 (exact 0.75 nu)", f"{eps0:.10f} vs {0.75*nu:.10f}", abs(eps0 - 0.75 * nu) < 1e-12)

# 5. energy budget: -dE/dt = eps at t = 0 (finite difference, small dt)
dt = 1e-4
t.step(dt, forced=False)
dEdt = (t.energy() - E0) / dt
check("TG -dE/dt equals dissipation", f"{-dEdt:.6f} vs {eps0:.6f}", abs(-dEdt - eps0) / eps0 < 2e-3, "(first order in dt)")

# 6. temporal convergence: errors shrink by 4 when dt halves (second order)
def run(dt, T=0.4):
    q = Solver(32, 0.02)
    q.init_taylor_green()
    n = int(round(T / dt))
    for _ in range(n):
        q.step(dt, forced=False)
    return q.uh.copy()

a, b, c = run(0.02), run(0.01), run(0.005)
e1 = np.abs(a - b).max()
e2 = np.abs(b - c).max()
check("RK2 order (ratio should be near 4)", f"{e1/e2:.2f}", 3.5 < e1 / e2 < 4.5, f"(errors {e1:.2e}, {e2:.2e})")

# 7. forcing injects exactly P_in
f = Solver(32, 0.01, P_in=1.0, seed=5)
f.init_random()
fh = f.forcing(f.uh)
inj = float((f.w * (fh * np.conj(f.uh)).real.sum(0)).sum())
check("forcing power equals P_in", f"{inj:.12f}", abs(inj - 1.0) < 1e-12)

print("ALL PASS" if ok else "SOME FAILED")
