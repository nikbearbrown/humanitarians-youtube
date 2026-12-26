"""Part A checks for eval_kit_goal_v2 (test script only; kit untouched by this script).
1) success() False at t=0 for seeds 300-349.
2) Cube placed by sim state (qpos) flat at each inner corner region (+-0.035,+-0.035) box frame, settled 500 steps:
   success() must be True only for the camera-projected target corner.
3) Render 5 seeds from video_view with projected corners, target marked."""
import sys, json, collections
from pathlib import Path
import numpy as np, mujoco, cv2
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "eval_kit_goal_v2"))
import evaluate as ev
H = Path(__file__).resolve().parent
def mk():
    m = mujoco.MjModel.from_xml_path(str(ROOT / "eval_kit_goal_v2/scene.xml")); m.opt.timestep = ev.PHYSICS_PARAMS['timestep']
    for i in range(m.ngeom):
        n = m.geom(i).name
        if "cube" in n or "table" in n or "finger" in n:
            m.geom_friction[i] = ev.PHYSICS_PARAMS['friction']; m.geom_solimp[i, :5] = ev.PHYSICS_PARAMS['solimp']; m.geom_solref[i, :2] = ev.PHYSICS_PARAMS['solref']
    return m
m = mk(); out = []; bad = 0; dist = collections.Counter(); yaws = []
bid = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_BODY, "box"); cb = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_BODY, "cube0")
qa = m.jnt_qposadr[m.body_jntadr[cb]]; va = m.jnt_dofadr[m.body_jntadr[cb]]
out.append("YAW_LIMIT_DEG=%s  CAM_UP_WORLD=%s  image right = %s" % (ev.YAW_LIMIT_DEG, ev.CAM_UP_WORLD, tuple(np.cross(ev.CAM_UP_WORLD, [0, 0, 1]))))
for s in range(300, 350):
    d = mujoco.MjData(m); ev.sample_env(s, m, d); mujoco.mj_forward(m, d)
    bm = d.xmat[bid].reshape(3, 3).copy(); bp = d.xpos[bid].copy(); yaw = np.degrees(np.arctan2(bm[1, 0], bm[0, 0])); yaws.append(yaw)
    t0 = bool(ev.success(m, d)); sg = ev.target_signs(m, d); dist[sg] += 1
    res = {}
    for sx in (1, -1):
        for sy in (1, -1):
            d2 = mujoco.MjData(m); ev.sample_env(s, m, d2)
            w = bp + bm @ np.array([0.035 * sx, 0.035 * sy, 0.02875])
            d2.qpos[qa:qa + 3] = w; qy = np.arctan2(bm[1, 0], bm[0, 0]); d2.qpos[qa + 3:qa + 7] = [np.cos(qy / 2), 0, 0, np.sin(qy / 2)]
            d2.qvel[va:va + 6] = 0
            for _ in range(500): mujoco.mj_step(m, d2)
            res[(sx, sy)] = bool(ev.success(m, d2))
    ok = (not t0) and res[sg] and sum(res.values()) == 1
    bad += not ok
    out.append("seed %d yaw %+6.1f target %s  t0_success=%s  corner_success %s  %s" % (s, yaw, sg, t0, {str(k): v for k, v in res.items()}, "OK" if ok else "FAIL"))
out.append("yaw range observed: %.1f .. %.1f deg" % (min(yaws), max(yaws)))
out.append("target corner distribution: %s" % {str(k): v for k, v in dist.items()})
out.append("RESULT: %d/50 seeds pass all checks" % (50 - bad))
# renders
cid = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_CAMERA, "video_view")
for s in (300, 301, 302, 303, 304):
    d = mujoco.MjData(m); ev.sample_env(s, m, d); mujoco.mj_forward(m, d); sg = ev.target_signs(m, d)
    bm = d.xmat[bid].reshape(3, 3); bp = d.xpos[bid]
    with mujoco.Renderer(m, 720, 720) as r:
        r.update_scene(d, camera="video_view"); img = r.render()[:, :, ::-1].copy()
    for sx in (1, -1):
        for sy in (1, -1):
            px = tuple(int(v) for v in ev.project(m, d, cid, bp + bm @ np.array([0.06 * sx, 0.06 * sy, 0.01])))
            tgt = (sx, sy) == sg
            cv2.circle(img, px, 14 if tgt else 6, (0, 0, 255) if tgt else (255, 255, 0), 3 if tgt else 2)
    cv2.putText(img, "seed %d  yaw %.1f  target box corner %s (red)" % (s, np.degrees(np.arctan2(bm[1, 0], bm[0, 0])), sg), (10, 25), 0, 0.6, (255, 255, 255), 2)
    cv2.putText(img, "image up = world +x (away from robot)", (10, 50), 0, 0.6, (255, 255, 255), 2)
    cv2.imwrite(str(H / ("kit_v2_render_seed%d.png" % s)), img)
out.append("renders: kit_v2_render_seed300..304.png")
open(H / "kit_v2_checks.txt", "w").write("\n".join(out) + "\n"); print("\n".join(out[-5:]))
