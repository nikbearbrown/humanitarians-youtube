"""Part C runner. Text -> corner phrase (fixed list, longest match) -> 2026-12-23-kit-v2-goal-and-lift-first/goal_from_camera.target_local
-> 2027-01-01-goal-provenance-and-named-corner/text_corner.controller_fn(model, data, goal_local). Kit: eval_kit_goal_v2 (frozen), seeds 300-349.
Also saves the cube's final rotation matrix (box frame) for the v3 footprint rescore."""
import sys, io, json, builtins, contextlib, datetime, re
from pathlib import Path
import numpy as np, mujoco
H = Path(__file__).resolve().parent; root = H.parent
TEXT = "put the cube in the top-left corner of the box."
sys.path.insert(0, str(root / "eval_kit_goal_v2")); import evaluate as ev
assert ev.__file__.startswith(str(root / "eval_kit_goal_v2"))
sys.path.insert(0, str(root / "2026-12-23-kit-v2-goal-and-lift-first")); import goal_from_camera as G
sys.path.insert(0, str(H)); import text_corner
ev.range = lambda *a: builtins.range(300, 350) if a == (50,) else builtins.range(*a)
PHRASES = sorted(G.WORDS, key=len, reverse=True)
hits = [p for p in PHRASES if p in TEXT.lower()]
PHRASE = hits[0] if hits else None
print("TEXT:", TEXT, "| parsed corner phrase:", PHRASE, file=sys.stderr)
REC, GOALS = [], []
def fn(model, data):
    try:
        g = G.target_local(PHRASE, model, data) if PHRASE else (0.0, 0.0); GOALS.append(g)
        text_corner.controller_fn(model, data, goal_local=g)
    finally:
        b = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_BODY, "box"); c = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_BODY, "cube0")
        gid = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_GEOM, "cube0_geom"); bm = data.xmat[b].reshape(3, 3)
        REC.append(dict(final=[float(v) for v in bm.T @ (data.geom_xpos[gid] - data.xpos[b])],
                        rot_box=(bm.T @ data.xmat[c].reshape(3, 3)).flatten().tolist()))
buf = io.StringIO()
with contextlib.redirect_stdout(buf): ev.evaluate_controller(fn)
open(H / "text_corner_300.log", "w").write(buf.getvalue())
rows = []
for line in buf.getvalue().splitlines():
    p = [s.strip() for s in line.strip().strip("|").split("|")]
    if len(p) == 5 and p[0].isdigit(): rows.append(dict(seed=int(p[0]), label=p[2], success=(p[1] == "Pass"), wall_hit=(p[4] == "True")))
assert len(rows) == len(REC) == 50
for r, rec, g in zip(rows, REC, GOALS): r.update(controller="text_corner", text=TEXT, phrase=PHRASE, goal_local=list(g), **rec)
json.dump(dict(finished=datetime.datetime.now().astimezone().isoformat(), rows=rows), open(H / "text_corner_300.json", "w"))
print("done text_corner", sum(r["success"] for r in rows))
