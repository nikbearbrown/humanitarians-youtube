"""Part 0: reproduce the camera-mapping image-quadrant counts of the 40 clean passes on seeds 200-249.
Inputs: 2026-12-19-camera-mapping-and-fair-ablation/clean_200.json (final cube pose in the box frame), box pose from eval_kit_goal.sample_env (v1, unedited).
Camera as 2026-12-19-camera-mapping-and-fair-ablation/render_video_view.py: image up = the box axis (+-x_box, +-y_box) closest to a forward vector f;
image right = up x z. Two conventions for f:
  robot : f = world (1, 0, 0)                               (2026-12-19-camera-mapping-and-fair-ablation/render_video_view.py up_axis default)
  radial: f = (b_x, b_y, 0)/|(b_x, b_y)|, b = box centre    (direction away from the robot base at the origin)"""
import sys, json, collections
from pathlib import Path
import numpy as np, mujoco
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "eval_kit_goal")); import evaluate as ev
rows = [r for r in json.load(open(ROOT / "2026-12-19-camera-mapping-and-fair-ablation/clean_200.json"))["rows"] if r["success"]]
m = mujoco.MjModel.from_xml_path(str(ROOT / "eval_kit_goal/scene.xml")); b = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_BODY, "box")
def quad(bm, local, f):
    c = {"+x": bm[:, 0], "-x": -bm[:, 0], "+y": bm[:, 1], "-y": -bm[:, 1]}; u = c[max(c, key=lambda k: c[k] @ f)]
    r = np.cross(u, [0, 0, 1.0]); d = bm @ np.array(local)
    return ("top" if d @ u > 0 else "bottom") + "-" + ("right" if d @ r > 0 else "left")
out = {"robot": collections.Counter(), "radial": collections.Counter()}; per = []
for r in rows:
    d = mujoco.MjData(m); ev.sample_env(r["seed"], m, d); mujoco.mj_forward(m, d)
    bp, bm = d.xpos[b].copy(), d.xmat[b].reshape(3, 3).copy(); loc = [r["final_x"], r["final_y"], 0.0]
    fr = np.array([bp[0], bp[1], 0.0]); fr /= np.linalg.norm(fr)
    q1, q2 = quad(bm, loc, np.array([1.0, 0, 0])), quad(bm, loc, fr)
    out["robot"][q1] += 1; out["radial"][q2] += 1; per.append((r["seed"], q1, q2))
print("passes:", len(rows))
for k, v in out.items(): print(k, dict(sorted(v.items())))
print("seeds where the two conventions differ:", [(s, a, c) for s, a, c in per if a != c])
