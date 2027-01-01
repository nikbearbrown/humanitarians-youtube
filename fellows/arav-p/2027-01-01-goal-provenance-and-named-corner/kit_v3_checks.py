"""Post-review: output folder via env OUTDIR (default 2027-01-01-goal-provenance-and-named-corner/) so check runs cannot overwrite evidence.
Part D checks for eval_kit_goal_v3 (test script only; kit untouched).
Per seed 300-349: (1) success False at t=0; cube placed by qpos, flat, box-aligned, settled 500 steps at:
(2) target-quadrant centre -> must pass; (3) box centre -> must fail; (4a/4b) straddling each midline
(centre on the target side of one midline, on the midline of the other) -> must fail."""
import sys, os
from pathlib import Path
import numpy as np, mujoco
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "eval_kit_goal_v3")); import evaluate as ev
assert ev.__file__.startswith(str(ROOT / "eval_kit_goal_v3"))
m = mujoco.MjModel.from_xml_path(str(ROOT / "eval_kit_goal_v3/scene.xml")); m.opt.timestep = ev.PHYSICS_PARAMS['timestep']
for i in range(m.ngeom):
    n = m.geom(i).name
    if "cube" in n or "table" in n or "finger" in n:
        m.geom_friction[i] = ev.PHYSICS_PARAMS['friction']; m.geom_solimp[i, :5] = ev.PHYSICS_PARAMS['solimp']; m.geom_solref[i, :2] = ev.PHYSICS_PARAMS['solref']
b = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_BODY, "box"); cb = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_BODY, "cube0")
g = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_GEOM, "cube0_geom")
qa = m.jnt_qposadr[m.body_jntadr[cb]]; va = m.jnt_dofadr[m.body_jntadr[cb]]
half = float(m.geom_size[g][0])
out = ["cube half-size from model geom_size: %.5f m" % half]; bad = 0
def place(s, lx, ly):
    d = mujoco.MjData(m); ev.sample_env(s, m, d); mujoco.mj_forward(m, d)
    bp, bm = d.xpos[b].copy(), d.xmat[b].reshape(3, 3).copy()
    d.qpos[qa:qa + 3] = bp + bm @ np.array([lx, ly, 0.02875]); y = np.arctan2(bm[1, 0], bm[0, 0])
    d.qpos[qa + 3:qa + 7] = [np.cos(y / 2), 0, 0, np.sin(y / 2)]; d.qvel[va:va + 6] = 0
    for _ in range(500): mujoco.mj_step(m, d)
    return bool(ev.success(m, d))
for s in range(300, 350):
    d = mujoco.MjData(m); ev.sample_env(s, m, d); mujoco.mj_forward(m, d)
    t0 = bool(ev.success(m, d)); sx, sy = ev.target_signs(m, d)
    r = dict(t0=t0, target_centre=place(s, 0.03 * sx, 0.03 * sy), box_centre=place(s, 0.0, 0.0),
             straddle_x_midline=place(s, 0.0, 0.03 * sy), straddle_y_midline=place(s, 0.03 * sx, 0.0))
    ok = (not r["t0"]) and r["target_centre"] and not r["box_centre"] and not r["straddle_x_midline"] and not r["straddle_y_midline"]
    bad += not ok; out.append("seed %d target %s %s %s" % (s, (sx, sy), r, "OK" if ok else "FAIL"))
out.append("RESULT: %d/50 seeds pass all checks" % (50 - bad))
open(Path(os.environ.get("OUTDIR", Path(__file__).parent)) / "kit_v3_checks.txt", "w").write("\n".join(out) + "\n"); print(out[0]); print(out[-1])
