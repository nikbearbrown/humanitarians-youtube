"""artex_run.py — the three TOY models behind every on-screen number in claude-hai-artex.

DEFENSIVE ONLY. Pure arithmetic with numpy: no network access, no real tools, no exploit or attack code.
Every input marked ASSUMED is an illustration, not measured data. The only reported inputs are cited:
  - 2,900 per minute: Microsoft's peak password-spray rate for Storm-0940, Oct 11 2026
    ("2,900 failures per minute"; infographic: "over 2,900 attempts per minute").
  - 327 accounts: Microsoft, same campaign ("327 accounts across eight organizations").
  - "< 3 hours": Microsoft, "time from initial targeting to privileged access was less than 3 hours" (some cases).

(a) attack-chain pace: the same four stages at an ASSUMED human pace vs an ASSUMED automated pace.
(b) chain odds: every step must succeed, so success = product of step odds; each defence lowers one step.
(c) password-spray arithmetic: guesses per account per day with no limit, a rate limit, and a lockout.

Run:  .venv/bin/python -I youtube/brutalist/claude-hai-artex/evidence/artex_run.py > .../evidence/run.log
Writes evidence/artex.json (read by make_scene_data.py → runtime/remotion/src/artexData.ts).
"""
import json
import pathlib

import numpy as np

SEED = 2026
rng = np.random.default_rng(SEED)
HERE = pathlib.Path(__file__).resolve().parent
out = {"seed": SEED, "label": "TOY MODELS: assumed inputs, not measured data"}

# ------------------------------------------------------------------ (a) pace
STAGES = ["find exposed systems", "try weak or reused passwords", "look around", "keep going"]
HUMAN_H = np.array([16.0, 24.0, 40.0, 16.0])   # ASSUMED hours per stage, one human team
AGENT_H = np.array([0.25, 0.75, 1.0, 0.5])     # ASSUMED hours per stage, automated agents
TARGETS = 10                                   # ASSUMED number of targets
h_tot, a_tot = HUMAN_H.sum(), AGENT_H.sum()
# jitter: each stage time log-normal around its assumption (sigma 0.4), 10,000 runs
N = 10_000
hj = (HUMAN_H * rng.lognormal(0, 0.4, (N, 4))).sum(1)
aj = (AGENT_H * rng.lognormal(0, 0.4, (N, 4))).sum(1)
ratio = hj / aj
pace = {
    "stages": STAGES, "human_h": HUMAN_H.tolist(), "agent_h": AGENT_H.tolist(),
    "human_total_h": float(h_tot), "human_total_days": float(h_tot / 24), "agent_total_h": float(a_tot),
    "speedup": float(h_tot / a_tot),
    "jitter_median_speedup": float(np.median(ratio)),
    "jitter_p5": float(np.percentile(ratio, 5)), "jitter_p95": float(np.percentile(ratio, 95)),
    "agent_p95_h": float(np.percentile(aj, 95)),
    "targets": TARGETS,
    "human_many_days": float(TARGETS * h_tot / 24),   # one team, one target after another
    "agent_many_h": float(a_tot),                      # agents run targets in parallel
}
assert pace["agent_total_h"] < 3, "toy agent pace should sit under Microsoft's reported '< 3 hours' anchor"
out["pace"] = pace

# ------------------------------------------------------------------ (b) chain odds
# ASSUMED odds that each step succeeds against a typical, unhardened organisation.
base = {"reach": 0.9, "pw": 0.5, "flaw": 0.4, "escalate": 0.7, "stay": 0.8}


def chain(p):
    get_in = 1 - (1 - p["pw"]) * (1 - p["flaw"])   # either way in works
    return p["reach"] * get_in * p["escalate"] * p["stay"]


# each defence changes one step (ASSUMED effect sizes)
DEFENCES = [
    ("no exposed console", {"reach": 0.3}),
    ("patch known flaws", {"flaw": 0.04}),
    ("phishing-resistant MFA", {"pw": 0.02}),
    ("rate-limit sign-ins", {"pw": None}),            # halves whatever pw is
    ("short-lived, least-privilege tokens", {"escalate": 0.2, "stay": 0.3}),
]


def apply(p, change):
    q = dict(p)
    for k, v in change.items():
        q[k] = q[k] * 0.5 if v is None else v
    return q


stack, p = [("no defences", chain(base))], dict(base)
for name, ch in DEFENCES:
    p = apply(p, ch)
    stack.append((name, chain(p)))
alone = [(name, chain(apply(base, ch))) for name, ch in DEFENCES]

# Monte Carlo check of the product rule: 1,000,000 simulated chains with all defences on
M = 1_000_000
def mc(p):
    r = rng.random((M, 5))
    got_in = (r[:, 1] < p["pw"]) | (r[:, 2] < p["flaw"])
    ok = (r[:, 0] < p["reach"]) & got_in & (r[:, 3] < p["escalate"]) & (r[:, 4] < p["stay"])
    return float(ok.mean())
mc_base, mc_all = mc(base), mc(p)
assert abs(mc_base - stack[0][1]) < 0.003 and abs(mc_all - stack[-1][1]) < 0.001
out["chain"] = {
    "base_odds": base, "defences": [d[0] for d in DEFENCES],
    "stack": [{"after": n, "p": v} for n, v in stack],
    "alone": [{"defence": n, "p": v} for n, v in alone],
    "mc_base": mc_base, "mc_all": mc_all,
    "base_pct": round(100 * stack[0][1]), "all_pct": round(100 * stack[-1][1], 2),
    "fold": stack[0][1] / stack[-1][1],
}

# ------------------------------------------------------------------ (c) spray arithmetic
RATE = 2900          # REPORTED peak per minute (Microsoft)
ACCOUNTS = 327       # REPORTED accounts in that campaign (Microsoft)
MIN_DAY = 1440
open_pa = RATE * MIN_DAY / ACCOUNTS
RL_N, RL_WIN = 5, 15             # ASSUMED rate limit: 5 tries per account per 15 min
LO_N, LO_MIN = 10, 60            # ASSUMED lockout: 10 failures, then locked 60 min


def simulate(minutes, offered_per_min, rule):
    """Minute-by-minute count of guesses one account actually receives under a rule."""
    got, window, fails, locked_until = 0, [], 0, -1
    for m in range(minutes):
        for _ in range(int(offered_per_min)):
            if rule == "rate":
                window = [w for w in window if w > m - RL_WIN]
                if len(window) >= RL_N:
                    break
                window.append(m); got += 1
            elif rule == "lockout":
                if m < locked_until:
                    break
                got += 1; fails += 1
                if fails >= LO_N:
                    locked_until, fails = m + LO_MIN, 0
                    break
            else:
                got += 1
    return got

offered = int(np.ceil(open_pa / MIN_DAY))   # ≈ 9 guesses per account per minute on offer
rate_pa = simulate(MIN_DAY, offered, "rate")
lock_pa = simulate(MIN_DAY, offered, "lockout")
LIST = 10_000        # ASSUMED size of a common-password list
out["spray"] = {
    "rate_per_min": RATE, "accounts": ACCOUNTS, "per_day_total": RATE * MIN_DAY,
    "open_per_acct_day": open_pa, "rate_limit_rule": f"{RL_N} tries / {RL_WIN} min",
    "lockout_rule": f"{LO_N} failures → {LO_MIN} min lock",
    "rate_per_acct_day": rate_pa, "lock_per_acct_day": lock_pa,
    "list": LIST,
    "open_days": LIST / open_pa, "rate_days": LIST / rate_pa, "lock_days": LIST / lock_pa,
}

(HERE / "artex.json").write_text(json.dumps(out, indent=1))
print(out["label"])
print(f"(a) human {h_tot:.0f} h = {h_tot/24:.1f} days vs agent {a_tot:.2f} h → {h_tot/a_tot:.0f}x "
      f"(jitter median {pace['jitter_median_speedup']:.0f}x, 5–95% {pace['jitter_p5']:.0f}–{pace['jitter_p95']:.0f}x); "
      f"{TARGETS} targets: human {pace['human_many_days']:.0f} days vs agents {a_tot:.1f} h in parallel")
print("(b) chain odds, defences stacked:")
for n, v in stack:
    print(f"    {n:38s} {100*v:6.2f} %")
print("    one defence alone:")
for n, v in alone:
    print(f"    {n:38s} {100*v:6.2f} %")
print(f"    Monte Carlo (1e6): base {100*mc_base:.2f} %, all {100*mc_all:.3f} %; fold {out['chain']['fold']:.0f}x")
print(f"(c) {RATE}/min x 1440 = {RATE*MIN_DAY:,}/day over {ACCOUNTS} accounts = {open_pa:,.0f} per account per day")
print(f"    rate limit {RL_N}/{RL_WIN} min → {rate_pa}/day; lockout {LO_N} → {LO_MIN} min → {lock_pa}/day")
print(f"    a {LIST:,}-password list: {LIST/open_pa:.1f} days open, {LIST/rate_pa:.0f} days rate-limited, {LIST/lock_pa:.0f} days locked out")
