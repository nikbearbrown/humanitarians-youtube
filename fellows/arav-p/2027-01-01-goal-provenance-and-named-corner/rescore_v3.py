"""Post-review: output folder via env OUTDIR (default 2027-01-01-goal-provenance-and-named-corner/) so check runs cannot overwrite evidence.
Part D: re-score saved final poses (no re-simulation) at three thresholds.
Only trials that PASSED under v2 are candidates (v3 keeps z/tilt/rest/box-moved/label logic unchanged,
so a v2 failure is also a v3 failure). Target signs come from each row's goal_local where present,
else the v2 target (+1,+1), which target_signs returned on all 50 seeds (2026-12-23-kit-v2-goal-and-lift-first/kit_v2_checks.txt).
  none : v2 rule (passed as recorded)
  2mm  : centre >= 2 mm past both midlines on the target side
  v3   : full footprint rule (needs saved cube rotation) -- else centre-based v3 equivalent:
         centre >= half cube width (from the model's cube geom) past both midlines."""
import json, sys, os
from pathlib import Path
import numpy as np, mujoco
ROOT = Path(__file__).resolve().parent.parent
m = mujoco.MjModel.from_xml_path(str(ROOT / "eval_kit_goal_v3/scene.xml"))
HALF = float(m.geom_size[mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_GEOM, "cube0_geom")][0])
RUNS = [("2026-12-23-kit-v2-goal-and-lift-first", "clean"), ("2026-12-23-kit-v2-goal-and-lift-first", "aligned"), ("2026-12-23-kit-v2-goal-and-lift-first", "text"), ("2026-12-23-kit-v2-goal-and-lift-first", "liftfirst"), ("2026-12-23-kit-v2-goal-and-lift-first", "liftfirst_rotafter"),
        ("2027-01-01-goal-provenance-and-named-corner", "text_corner")]
res = {}
for wk, name in RUNS:
    rows = json.load(open(ROOT / wk / ("%s_300.json" % name)))["rows"]
    assert len(rows) == 50
    has_rot = all("rot_box" in r for r in rows)
    c = dict(none=0, mm2=0, v3=0)
    per = []
    for r in rows:
        gl = r.get("goal_local"); sx, sy = (1, 1) if not gl or (gl[0] == 0 and gl[1] == 0) else (int(np.sign(gl[0])), int(np.sign(gl[1])))
        x, y = sx * r["final"][0], sy * r["final"][1]
        p0 = r["success"]; p2 = p0 and x >= 0.002 and y >= 0.002
        if has_rot:
            R = np.array(r["rot_box"]).reshape(3, 3); ctr = np.array(r["final"])
            cs = [ctr + R @ np.array([a * HALF, b * HALF, 0]) for a in (1, -1) for b in (1, -1)]
            p3 = p0 and all(sx * q[0] > 0 and sy * q[1] > 0 and abs(q[0]) < 0.06 and abs(q[1]) < 0.06 for q in cs)
        else:
            p3 = p0 and x >= HALF and y >= HALF
        c["none"] += p0; c["mm2"] += p2; c["v3"] += p3; per.append(dict(seed=r["seed"], none=p0, mm2=p2, v3=p3))
    res["%s/%s" % (wk, name)] = dict(v3_rule="footprint (saved rotation)" if has_rot else "centre-based (no rotation saved)", **c, per_seed=per)
    print("%-26s none %2d  2mm %2d  v3 %2d  [%s]" % ("%s/%s" % (wk, name), c["none"], c["mm2"], c["v3"], res["%s/%s" % (wk, name)]["v3_rule"]))
print("cube half width from model: %.5f m" % HALF)
json.dump(dict(half_width=HALF, runs=res), open(Path(os.environ.get("OUTDIR", Path(__file__).parent)) / "rescore_v3.json", "w"), indent=1)
