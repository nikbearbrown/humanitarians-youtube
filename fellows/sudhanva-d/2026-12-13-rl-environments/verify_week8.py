"""Recompute the week-8 numbers from the committed evaluation and probe files.

Usage: python3 verify_week8.py PATH/TO/ant-foraging/results/fix-compare
Reads files only; trains and runs nothing.
"""
import json, statistics as st, sys
from pathlib import Path

R = Path(sys.argv[1])
def j(p): return json.load(open(R / p))
def team(runs, f="eval_sampled.json", k="team_value"):
    v = [j(f"{r}/{f}")[k] for r in runs]
    return {"mean": round(st.mean(v), 2), "pstd": round(st.pstdev(v), 2), "seeds": v}
def pooled(runs, key, bucket, field="nestward"):
    num = den = 0
    for r in runs:
        b = j(f"{r}/holder_probe.json")["hold_by"][key].get(bucket)
        if b: num += b[field] * b["steps_per_ep"]; den += b["steps_per_ep"]
    return round(num / den, 2)

out = {}
# Grid PPO to 3M steps (RESULTS.md §8.5)
for a in ("ippo", "mappo"):
    runs = [f"honest-3m/grid-{a}-s{s}" for s in range(5)]
    out[f"grid_3m_{a}"] = team(runs) | {"gamma": sorted({j(f"{r}/config.json")["learner"]["gamma"] for r in runs})}
for a in ("vdn", "qmix"):
    out[f"grid_3m_{a}"] = team([f"tuned-3m/grid-{a}-s{s}" for s in range(5)])
# Direction probe (§6.4): share of holders' preferred actions pointing toward the nest, pooled over seeds
for a, d, n in (("vdn", "tuned-3m", 5), ("qmix", "tuned-3m", 5), ("ippo", "honest-3m", 5), ("mappo", "honest-3m", 5)):
    runs = [f"{d}/grid-{a}-s{s}" for s in range(n)]
    late = st.mean(j(f"{r}/holder_probe.json")["hold_by"]["spare"].get("late", {}).get("steps_per_ep", 0) for r in runs)
    out[f"direction_{a}"] = {"nest_straight": pooled(runs, "nest_dir", "straight"), "nest_diagonal": pooled(runs, "nest_dir", "diagonal"),
                             "home_0_2": pooled(runs, "steps_home", "0-2"), "home_3_4": pooled(runs, "steps_home", "3-4"),
                             "home_5_8": pooled(runs, "steps_home", "5-8"), "late_steps_per_ep": round(late, 2)}
# Lower discount, gamma = 0.95, 1M steps (§8.6)
for w in ("grid", "free"):
    for a, n in (("qmix", 3), ("vdn", 3), ("ippo", 5), ("mappo", 5)):
        runs = [f"gamma95/{w}-{a}-s{s}" for s in range(n)]
        d = team(runs) | {"gamma": sorted({j(f"{r}/config.json")["learner"]["gamma"] for r in runs})}
        if a in ("vdn", "qmix"):
            ps = [j(f"{r}/holder_probe.json") for r in runs]
            d |= {"nestward": round(st.mean(p["hold_nestward"] for p in ps), 2),
                  "prefer_different": round(st.mean(p["hold_split"] for p in ps), 2),
                  "gap_q_units": round(st.mean(p["hold_margin"] for p in ps), 4),
                  "top_q": round(st.mean(p["hold_top"] for p in ps), 4),
                  "gap_over_abs_top_q": round(st.mean(p["hold_margin"] / abs(p["hold_top"]) for p in ps), 3)}
            old = [j(f"tuned-3m/{w}-{a}-s{s}/holder_probe.json") for s in range(5)]
            d["gamma099_3m"] = {"nestward": round(st.mean(p["hold_nestward"] for p in old), 2),
                                "gap_q_units": round(st.mean(p["hold_margin"] for p in old), 4),
                                "top_q": round(st.mean(p["hold_top"] for p in old), 4)}
        out[f"gamma95_{w}_{a}"] = d
json.dump(out, sys.stdout, indent=1)
print()
