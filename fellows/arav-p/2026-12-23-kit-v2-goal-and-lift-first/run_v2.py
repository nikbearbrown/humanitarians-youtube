"""kit-v2 runner: python run_v2.py <clean|aligned|text|liftfirst|liftfirst_rotafter> <out.json>
Kit: eval_kit_goal_v2 (frozen), seeds 300-349 (range(50) overridden inside the evaluate module only).
Goal: goal_from_camera.target_local("top-left", ...) computed per trial from the box pose, passed in as the
controller's target argument (clean: ns["QC"]; aligned/Part C: make_controller(QC)). Text-only gets no goal."""
import sys, io, json, builtins, contextlib, datetime
from pathlib import Path
H = Path(__file__).resolve().parent; root = H.parent
which, out = sys.argv[1], sys.argv[2]
KIT = str(root / "eval_kit_goal_v2")
sys.path.insert(0, str(H))
import goal_from_camera as G, mujoco
src = (root / "week05/run_goal.py").read_text(); head = src[:src.index("\nREC=[]")]
head = head.replace('root/"eval_kit_goal"', 'Path(%r)' % KIT).replace("Path(__file__).resolve().parent.parent", "Path(%r)" % str(root))
head = head.replace("from evaluate import TOP_LEFT_SIGNS\n", "").replace("QC=(0.03*TOP_LEFT_SIGNS[0],0.03*TOP_LEFT_SIGNS[1])", "QC=None")
ns = {"__file__": str(root / "week05/run_goal.py"), "__name__": "rg"}; exec(compile(head, "run_goal_head", "exec"), ns)
ev = ns["evaluate"]; assert ev.__file__.startswith(KIT), ev.__file__
ev.range = lambda *a: builtins.range(300, 350) if a == (50,) else builtins.range(*a)
REC, GOALS = [], []
if which == "text":
    sys.path.insert(1, str(root / "week04")); import text_only
    TEXT = "put the cube in the box."   # same text as week06/run_text_200.py; names no corner -> nothing to ground
    print("TASK:", TEXT, file=sys.stderr)
def fn(model, data):
    if which == "text":
        GOALS.append(None); return text_only.controller_fn(model, data)
    qc = G.target_local("top-left", model, data); GOALS.append(qc)
    if which == "clean":
        ns["QC"] = qc; return ns["clean_motion_controller"](model, data)
    mod = {"aligned": ("2026-12-19-camera-mapping-and-fair-ablation", "warped_aligned"), "liftfirst": ("2026-12-23-kit-v2-goal-and-lift-first", "warped_liftfirst"), "liftfirst_rotafter": ("2026-12-23-kit-v2-goal-and-lift-first", "warped_liftfirst_rotafter")}[which]
    sys.path.insert(0, str(root / mod[0])); m = __import__(mod[1]); return m.make_controller(qc)(model, data)
def wrapped(model, data):
    try: fn(model, data)
    finally:
        b = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_BODY, "box"); g = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_GEOM, "cube0_geom")
        REC.append([float(v) for v in data.xmat[b].reshape(3, 3).T @ (data.geom_xpos[g] - data.xpos[b])])
buf = io.StringIO()
with contextlib.redirect_stdout(buf): ev.evaluate_controller(wrapped)
open(out.replace(".json", ".log"), "w").write(buf.getvalue())
rows = []
for line in buf.getvalue().splitlines():
    p = [s.strip() for s in line.strip().strip("|").split("|")]
    if len(p) == 5 and p[0].isdigit(): rows.append(dict(seed=int(p[0]), label=p[2], success=(p[1] == "Pass"), wall_hit=(p[4] == "True")))
assert len(rows) == len(REC) == 50
for r, pos, gq in zip(rows, REC, GOALS): r.update(controller=which, final=pos, goal_local=gq)
json.dump(dict(finished=datetime.datetime.now().astimezone().isoformat(), rows=rows), open(out, "w"))
print("done", which, sum(r["success"] for r in rows))
