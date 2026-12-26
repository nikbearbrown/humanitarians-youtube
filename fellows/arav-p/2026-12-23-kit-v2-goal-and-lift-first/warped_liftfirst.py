"""Part C: warped_liftfirst.py = copy of 2026-12-19-camera-mapping-and-fair-ablation/warped_aligned.py; ONLY the transport block changed (see "PART C CHANGE").
- Straight vertical lift (500 steps) of the hand to the clean planner's clearance (cube-centre z 0.07875) before any sideways move;
  then the warped video path from the lifted pose to the same descend pose over the remaining 1500 steps (total 2000, as before).
- Cube-minus-hand aim measured after the lift (as the clean planner does) instead of before.
- Rotation: grasp->place slerp runs uniformly over lift + path (by step index), i.e. the wrist twists while lifting; no sideways drag during the lift.
"""
"""camera-mapping Part B: warped replay ALIGNED with the clean planner (fair ablation).

Copied from the clean planner in week05/run_goal.py (clean_motion_controller) and the warp in
week05/run_goal.py (get_warped_trajectory). Neither original file is edited.

Identical to the clean planner: grasp approach (pre-grasp +15 cm, 500 + 500 steps), gripper close,
200-step settle, cube-over-target aim (target_xy - (cube - hand)), final descend height
(cube centre 0.03375, i.e. 5 mm above box floor), place orientation (box yaw), gripper release ramp,
lift-away, 1000-step settle, IK settings, per-step interpolated setpoints.

The ONLY change: the transport segment. Clean = 3 straight moves
  lift to cube-centre z 0.07875 (500 steps) -> move over target (1000) -> descend (500)  = 2000 steps.
Aligned warped = the video path from trajectory_3d.json (32 points, frames 0-31), warped with the
same linear end-correction as get_warped_trajectory so it starts at the grasp pose and ends at the
clean planner's descend pose, followed for the same 2000 steps, orientation slerped grasp -> place.

Residual differences (not removable without changing the method):
 * the cube-minus-hand offset is measured after the grasp settle (the clean planner measures it
   after its lift, because the video path has no separate lift before the transport starts);
 * orientation: see ROT_SCHEDULE below (v1 "index" rotated from the first transport step; v2 "xy" matches clean).
"""
import json
import numpy as np
import mujoco, mink
from pathlib import Path
from scipy.spatial.transform import Rotation as R, Slerp

ROOT = Path(__file__).resolve().parent.parent
TRANSPORT_STEPS = 2000  # = clean planner's 500 + 1000 + 500
import os
# Orientation schedule during transport. "xy" (default, v2): rotate in proportion to horizontal path progress,
# which reproduces the clean planner exactly (it rotates only during its horizontal move-over, none during lift/descend).
# "index" (v1, first run): rotate uniformly over the transport, i.e. starting while the cube is still on the table.
ROT_SCHEDULE = os.environ.get("ROT_SCHEDULE", "xy")


def get_warped_trajectory(traj, start_pos, end_pos):
    """Verbatim copy of week05/run_goal.py get_warped_trajectory."""
    dx_nom, dy_nom, dz_nom = traj[-1]['x'], traj[-1]['y'], traj[-1]['z']
    dx_act, dy_act, dz_act = end_pos[0] - start_pos[0], end_pos[1] - start_pos[1], end_pos[2] - start_pos[2]
    warped = []
    for i, p in enumerate(traj):
        alpha = i / (len(traj) - 1) if len(traj) > 1 else 0
        warped.append(np.array([p['x'] + start_pos[0] + alpha * (dx_act - dx_nom),
                                p['y'] + start_pos[1] + alpha * (dy_act - dy_nom),
                                p['z'] + start_pos[2] + alpha * (dz_act - dz_nom)]))
    return warped


def make_controller(QC):
    traj_3d = json.load(open(ROOT / 'trajectory_3d.json'))['points']

    def warped_aligned_controller(model, data):
        box_id = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_BODY, "box")
        box_pos = data.xpos[box_id]
        box_mat = data.xmat[box_id].reshape(3, 3)
        cube_id = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_GEOM, "cube0_geom")
        hand_id = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_BODY, "hand")
        cube_pos = data.geom_xpos[cube_id].copy()
        cube_body_id = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_BODY, "cube0")
        idx = model.jnt_qposadr[model.body_jntadr[cube_body_id]]
        q = data.qpos[idx + 3:idx + 7]
        cube_yaw = R.from_quat([q[1], q[2], q[3], q[0]]).as_euler('zyx')[0]
        dx_local, dy_local, relative_yaw = QC[0], QC[1], 0.0

        end_effector = mink.FrameTask(frame_name="hand", frame_type="body", position_cost=100.0, orientation_cost=100.0, lm_damping=1.0)
        tasks = [end_effector, mink.PostureTask(model, cost=1e-3)]
        tasks[1].set_target(model.key("home_scene").qpos)
        configuration = mink.Configuration(model)
        q_ik = model.key("home_scene").qpos.copy()
        q_ik[:7] = data.qpos[:7]
        configuration.update(q_ik)

        def step_sim():
            mujoco.mj_step(model, data)

        data.ctrl[:7] = model.key("home_scene").qpos[:7]
        data.ctrl[7] = 255
        q_ik[:7] = model.key("home_scene").qpos[:7]
        for _ in range(100):
            step_sim()

        def ik_step(pos, quat):
            end_effector.set_target(mink.SE3.from_rotation_and_translation(mink.SO3(quat), pos))
            configuration.update(q_ik)
            try:
                vel = mink.solve_ik(configuration, tasks, dt=model.opt.timestep, solver="quadprog", damping=1e-2)
            except Exception:
                vel = np.zeros(model.nv)
            q_ik[:7] += vel[:7] * model.opt.timestep
            data.ctrl[:7] = q_ik[:7]
            step_sim()

        def to_mj(r):
            s = r.as_quat(); return np.array([s[3], s[0], s[1], s[2]])

        def move_to(tpos, tquat, steps):  # identical to clean planner
            start_pos = data.xpos[hand_id].copy()
            start_r = R.from_matrix(data.xmat[hand_id].reshape(3, 3))
            end_r = R.from_quat([tquat[1], tquat[2], tquat[3], tquat[0]])
            slerp = Slerp([0, 1], R.from_quat(np.vstack([start_r.as_quat(), end_r.as_quat()])))
            for i in range(steps):
                a = i / max(1, steps - 1)
                ik_step(start_pos + a * (tpos - start_pos), to_mj(slerp([a])[0]))

        offset_h = 0.103
        base_rot = R.from_quat([1, 0, 0, 0])
        grasp_rot = R.from_euler('z', cube_yaw) * base_rot
        target_quat = to_mj(grasp_rot)
        pre_grasp_pos = cube_pos.copy() + np.array([0, 0, offset_h + 0.15])
        grasp_pos = cube_pos.copy() + np.array([0, 0, offset_h])
        data.ctrl[7] = 255
        move_to(pre_grasp_pos, target_quat, 500)
        move_to(grasp_pos, target_quat, 500)
        for g in range(255, -1, -5):
            data.ctrl[7] = g
            for _ in range(5):
                data.ctrl[:7] = q_ik[:7]; step_sim()
        for _ in range(200):
            data.ctrl[:7] = q_ik[:7]; step_sim()

        # ---- transport: the ONLY change vs the clean planner ----
        target_xy = box_pos + box_mat @ np.array([dx_local, dy_local, 0.0])
        # ---- PART C CHANGE: vertical lift first ----
        LIFT_STEPS = 500
        lift_pos = data.xpos[hand_id].copy(); lift_pos[2] = 0.07875 + offset_h
        grasp_r = R.from_matrix(data.xmat[hand_id].reshape(3, 3))
        box_yaw0 = R.from_matrix(box_mat).as_euler('zyx')[0]
        place_r0 = R.from_euler('z', box_yaw0 + relative_yaw) * base_rot
        slerp_all = Slerp([0, 1], R.from_quat(np.vstack([grasp_r.as_quat(), place_r0.as_quat()])))
        lift_start = data.xpos[hand_id].copy()
        for i in range(LIFT_STEPS):
            a = i / (LIFT_STEPS - 1)
            rq = grasp_r if False else slerp_all([a * LIFT_STEPS / TRANSPORT_STEPS])[0]
            ik_step(lift_start + a * (lift_pos - lift_start), to_mj(rq))
        # ---- end PART C CHANGE (lift) ----
        cube_minus_hand = (data.geom_xpos[cube_id] - data.xpos[hand_id])[:2]   # same aim as clean fix
        descend_pos = grasp_pos.copy()
        descend_pos[:2] = target_xy[:2] - cube_minus_hand
        descend_pos[2] = 0.03375 + offset_h
        box_yaw = R.from_matrix(box_mat).as_euler('zyx')[0]
        place_rot = R.from_euler('z', box_yaw + relative_yaw) * base_rot
        place_quat = to_mj(place_rot)

        start = data.xpos[hand_id].copy()
        wps = np.array(get_warped_trajectory(traj_3d, start, descend_pos))
        seg = np.linalg.norm(np.diff(wps, axis=0), axis=1)
        s = np.concatenate([[0], np.cumsum(seg)]); s = s / s[-1] if s[-1] > 0 else np.linspace(0, 1, len(wps))
        slerp = Slerp([0, 1], R.from_quat(np.vstack([R.from_matrix(data.xmat[hand_id].reshape(3, 3)).as_quat(), place_rot.as_quat()])))
        sxy = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(wps[:, :2], axis=0), axis=1))])
        sxy = sxy / sxy[-1] if sxy[-1] > 0 else np.linspace(0, 1, len(wps))
        for i in range(TRANSPORT_STEPS - LIFT_STEPS):  # PART C: remaining steps; rotation continues uniformly by index
            a = i / (TRANSPORT_STEPS - LIFT_STEPS - 1)
            pos = np.array([np.interp(a, s, wps[:, k]) for k in range(3)])
            ik_step(pos, to_mj(slerp_all([(LIFT_STEPS + i) / (TRANSPORT_STEPS - 1)])[0]))
        # ---- end transport ----

        for g in range(0, 256, 10):
            data.ctrl[7] = g
            for _ in range(5):
                data.ctrl[:7] = q_ik[:7]; step_sim()
        lift_away_pos = descend_pos.copy()
        lift_away_pos[2] = 0.1 + offset_h
        move_to(lift_away_pos, place_quat, 500)
        for _ in range(1000):
            step_sim()

    return warped_aligned_controller
