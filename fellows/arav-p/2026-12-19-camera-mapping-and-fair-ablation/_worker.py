"""camera-mapping worker (copy of week06/_worker.py + "aligned" option = 2026-12-19-camera-mapping-and-fair-ablation/warped_aligned.py). Worker: python _worker.py <clean|warped> <seed_lo> <seed_hi_exclusive> <sx> <sy> <out.json>
Runs a controller from week05/run_goal.py (code reused via exec, file untouched) on the frozen eval_kit_goal.
Target = (0.03*sx, 0.03*sy) in the box frame. Per-trial rows parsed from the kit's own table + exact final pose."""
import sys, io, json, builtins, contextlib, datetime
from pathlib import Path
root = Path(__file__).resolve().parent.parent
which, lo, hi, sx, sy, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5]), sys.argv[6]
KIT = sys.argv[7]
src = (root / "week05" / "run_goal.py").read_text()
head = src[:src.index("\nREC=[]")]
head = head.replace('root/"eval_kit_goal"', 'Path(%r)' % KIT)
head = head.replace("Path(__file__).resolve().parent.parent", "Path(%r)" % str(root))
ns = {"__file__": str(root / "week05" / "run_goal.py"), "__name__": "rg"}
exec(compile(head, "run_goal_head", "exec"), ns)
ev = ns["evaluate"]
ev.range = lambda *a: builtins.range(lo, hi) if a == (50,) else builtins.range(*a)
ns["QC"] = (0.03 * sx, 0.03 * sy)
import mujoco
REC = []
if which == "aligned":
    sys.path.insert(0, str(root / "2026-12-19-camera-mapping-and-fair-ablation")); import warped_aligned
    fn = warped_aligned.make_controller(ns["QC"])
else:
    fn = ns["clean_motion_controller"] if which == "clean" else ns["warped_replay_controller"]
def wrapped(model, data):
    try: fn(model, data)
    finally:
        b = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_BODY, "box"); g = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_GEOM, "cube0_geom")
        REC.append([float(v) for v in data.xmat[b].reshape(3, 3).T @ (data.geom_xpos[g] - data.xpos[b])])
buf = io.StringIO()
with contextlib.redirect_stdout(buf): ev.evaluate_controller(wrapped)
rows = []
for line in buf.getvalue().splitlines():
    p = [s.strip() for s in line.strip().strip("|").split("|")]
    if len(p) == 5 and p[0].isdigit():
        rows.append(dict(seed=int(p[0]), label=p[2], success=(p[1] == "Pass"), wall_hit=(p[4] == "True")))
assert len(rows) == len(REC) == hi - lo, (len(rows), len(REC))
for r, pos in zip(rows, REC):
    r.update(controller=which, final_x=pos[0], final_y=pos[1], final_z=pos[2], wrong_quadrant=(r["label"] == "Wrong quadrant"),
             target=[0.03 * sx, 0.03 * sy])
json.dump(dict(finished=datetime.datetime.now().astimezone().isoformat(), rows=rows), open(out, "w"))
print("done", which, lo, hi, sum(r["success"] for r in rows))
