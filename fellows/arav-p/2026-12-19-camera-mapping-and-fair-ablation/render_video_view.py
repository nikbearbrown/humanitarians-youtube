"""camera-mapping Part A: overhead sim camera matching the clip's view.
Clip evidence (clip_frames/ f0, f20, f31, f79; source.mp4 frames 900, 1200, 2400): straight-down view, box edges
parallel to image edges, operator's hands enter from image bottom/sides => image UP = away from the operator.
The box itself is 4-fold symmetric (no marking distinguishes its sides), so the clip cannot fix which box axis is up.
Anchor used: operator <-> robot. Image up = the box axis (+-x_box, +-y_box) closest to world +x (robot forward,
away from the base); this keeps the box axis-aligned in the image exactly as in the clip. Not mirrored (rear phone
camera assumed). Camera: 0.45 m above the box centre, looking straight down (-z), fovy 45.
Usage: render_video_view.py <seed> ...   (re-runs the unchanged clean planner on the frozen kit, renders final state)"""
import sys, builtins, json
from pathlib import Path
import numpy as np, mujoco
root = Path(__file__).resolve().parent.parent
HERE = Path(__file__).resolve().parent

def up_axis(box_mat, fwd=np.array([1.0, 0, 0])):
    cands = {"+x_box": box_mat[:, 0], "-x_box": -box_mat[:, 0], "+y_box": box_mat[:, 1], "-y_box": -box_mat[:, 1]}
    name = max(cands, key=lambda k: cands[k] @ fwd)
    return name, cands[name]

def place_camera(model, data, box_pos, box_mat):
    cid = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_CAMERA, "video_view")
    name, u = up_axis(box_mat); z = np.array([0, 0, 1.0]); r = np.cross(u, z)
    model.cam_pos[cid] = box_pos + np.array([0, 0, 0.45])
    q = np.zeros(4); mujoco.mju_mat2Quat(q, np.column_stack([r, u, z]).flatten()); model.cam_quat[cid] = q
    return name, r, u

def image_quadrant(p, box_pos, r, u):
    d = p - box_pos; right, up = d @ r, d @ u
    return ("top" if up > 0 else "bottom") + "-" + ("right" if right > 0 else "left"), right, up

if __name__ == "__main__":
    xml = (root / "eval_kit_goal/scene.xml").read_text().replace(
        '<light pos="0 0 1.5"', '<camera name="video_view" pos="0 0 1" fovy="45"/>\n    <light pos="0 0 1.5"')
    (HERE / "scene_video_cam.xml").write_text(xml)   # copy of the frozen scene + one camera (cameras do not affect physics)
    src = (root / "week05/run_goal.py").read_text(); head = src[:src.index("\nREC=[]")]
    head = head.replace("Path(__file__).resolve().parent.parent", "Path(%r)" % str(root))
    ns = {"__file__": str(root / "week05/run_goal.py"), "__name__": "rg"}; exec(compile(head, "run_goal_head", "exec"), ns)
    ev = ns["evaluate"]; clean = ns["clean_motion_controller"]
    import cv2
    out = {}
    for seed in map(int, sys.argv[1:]):
        model = mujoco.MjModel.from_xml_path(str(HERE / "scene_video_cam.xml"))
        model.opt.timestep = ev.PHYSICS_PARAMS['timestep']
        for i in range(model.ngeom):
            n = model.geom(i).name
            if "cube" in n or "table" in n or "finger" in n:
                model.geom_friction[i] = ev.PHYSICS_PARAMS['friction']; model.geom_solimp[i, :5] = ev.PHYSICS_PARAMS['solimp']; model.geom_solref[i, :2] = ev.PHYSICS_PARAMS['solref']
        data = mujoco.MjData(model); ev.sample_env(seed, model, data); mujoco.mj_forward(model, data)
        clean(model, data); mujoco.mj_forward(model, data)
        b = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_BODY, "box"); g = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_GEOM, "cube0_geom")
        bp, bm = data.xpos[b].copy(), data.xmat[b].reshape(3, 3).copy(); p = data.geom_xpos[g].copy()
        local = bm.T @ (p - bp); ok = ev.success(model, data)
        name, r, u = place_camera(model, data, bp, bm); mujoco.mj_forward(model, data)
        quad, right, up = image_quadrant(p, bp, r, u)
        for i in range(model.ngeom):   # fade the arm (render only, after the trial ended)
            if model.geom_bodyid[i] not in (0, b, model.geom_bodyid[g]): model.geom_rgba[i, 3] = 0.12
        with mujoco.Renderer(model, 720, 720) as ren:
            ren.update_scene(data, camera="video_view"); img = ren.render()[:, :, ::-1].copy()
        cv2.line(img, (360, 0), (360, 719), (0, 255, 255), 1); cv2.line(img, (0, 360), (719, 360), (0, 255, 255), 1)
        yaw = float(np.degrees(np.arctan2(bm[1, 0], bm[0, 0])))
        for k, t in enumerate(["seed %d  pass=%s  box yaw %.1f deg  image up = %s" % (seed, ok, yaw, name),
                               "cube box-frame (%.3f, %.3f) m -> image %s" % (local[0], local[1], quad),
                               "kit target (+x_box,+y_box); image up = away from robot"]):
            cv2.putText(img, t, (10, 25 + 24 * k), 0, 0.55, (255, 255, 255), 2)
        cv2.imwrite(str(HERE / ("video_view_seed%d.png" % seed)), img)
        out[seed] = dict(success=bool(ok), box_yaw_deg=yaw, image_up=name, local=[float(v) for v in local], image_quadrant=quad,
                         right_m=float(right), up_m=float(up))
        print(seed, out[seed], flush=True)
    json.dump(out, open(HERE / "video_view_renders.json", "w"), indent=1)
