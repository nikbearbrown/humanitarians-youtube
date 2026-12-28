"""Run week04/text_only.py (unchanged copy of independent2 controller) against eval_kit_goal on seeds 100-149.
eval_kit_goal.evaluate_controller hardcodes range(50); we override `range` inside the evaluate module only (kit file untouched)."""
import sys, builtins
from pathlib import Path
here = Path(__file__).resolve().parent; W4 = here.parent/"week04"
sys.path.insert(0, str(here.parent / "eval_kit_goal"))
sys.path.insert(1, str(W4))
import evaluate
evaluate.range = lambda *a: builtins.range(200, 250) if a == (50,) else builtins.range(*a)
import text_only, json, numpy as np, mujoco
REC = []
def recording_controller(model, data):
    try:
        text_only.controller_fn(model, data)
    finally:  # record exact box-frame cube pose exactly as evaluator will see it (no logic change)
        bid = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_BODY, "box")
        gid = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_GEOM, "cube0_geom")
        lp = data.xmat[bid].reshape(3, 3).T @ (data.geom_xpos[gid] - data.xpos[bid])
        REC.append([float(v) for v in lp])
print("TASK: put the cube in the box.", flush=True)
evaluate.evaluate_controller(recording_controller)
json.dump({str(200+i): r for i, r in enumerate(REC)}, open(str(here/'local_text_200.json'), 'w'))
