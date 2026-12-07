import sys
sys.path.insert(0, '.')
import mujoco
import numpy as np
import json
import mink
from scipy.spatial.transform import Rotation as R
from scipy.spatial.transform import Slerp
from pathlib import Path

from eval_kit.evaluate import PHYSICS_PARAMS, sample_env, get_tilt, success

def get_warped_trajectory(traj, start_pos, end_pos):
    dx_nom = traj[-1]['x']
    dy_nom = traj[-1]['y']
    dz_nom = traj[-1]['z']
    
    dx_act = end_pos[0] - start_pos[0]
    dy_act = end_pos[1] - start_pos[1]
    dz_act = end_pos[2] - start_pos[2]
    
    warped = []
    for i, p in enumerate(traj):
        alpha = i / (len(traj) - 1) if len(traj) > 1 else 0
        
        x = p['x'] + start_pos[0] + alpha * (dx_act - dx_nom)
        y = p['y'] + start_pos[1] + alpha * (dy_act - dy_nom)
        clearance = 0.10 * np.sin(np.pi * alpha)
        z = p['z'] + start_pos[2] + alpha * (dz_act - dz_nom) + clearance
        
        warped.append(np.array([x, y, z]))
    return warped

def warped_replay_controller(model, data):
    with open('trajectory_3d.json', 'r') as f:
        traj_3d = json.load(f)
        
    box_id = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_BODY, "box")
    box_pos = data.xpos[box_id]
    box_mat = data.xmat[box_id].reshape(3, 3)
    
    box_z = box_pos[2] + 0.005 + 0.01875
    target_drop_pos = np.array([box_pos[0], box_pos[1], box_z])
    
    end_effector = mink.FrameTask(
        frame_name="hand",
        frame_type="body",
        position_cost=100.0,
        orientation_cost=100.0,
        lm_damping=1.0,
    )
    
    tasks = [end_effector, mink.PostureTask(model, cost=1e-3)]
    posture_task = tasks[1]
    posture_task.set_target(model.key("home_scene").qpos)
    configuration = mink.Configuration(model)
    
    q_ik = model.key("home_scene").qpos.copy()
    q_ik[:7] = data.qpos[:7]
    configuration.update(q_ik)
    
    def step_sim():
        mujoco.mj_step(model, data)
        
    data.ctrl[:7] = model.key("home_scene").qpos[:7]
    data.ctrl[7] = 255
    q_ik[:7] = model.key("home_scene").qpos[:7]
    for _ in range(1000):
        step_sim()

    def move_to(tpos, tquat, steps):
        end_effector.set_target(mink.SE3.from_rotation_and_translation(mink.SO3(tquat), tpos))
        for _ in range(steps):
            configuration.update(q_ik)
            try:
                vel = mink.solve_ik(configuration, tasks, dt=model.opt.timestep, solver="quadprog", damping=1e-2)
            except Exception:
                vel = np.zeros(model.nv)
            q_ik[:7] += vel[:7] * model.opt.timestep
            data.ctrl[:7] = q_ik[:7]
            step_sim()
            
    offset_h = 0.103
    base_rot = R.from_quat([1, 0, 0, 0])
    
    cube_geom_id = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_GEOM, "cube0_geom")
    cube_pos = data.geom_xpos[cube_geom_id].copy()
    
    cube_body_id = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_BODY, "cube0")
    jnt_id = model.body_jntadr[cube_body_id]
    idx = model.jnt_qposadr[jnt_id]
    cube_quat_mj = data.qpos[idx+3:idx+7]
    cube_rot = R.from_quat([cube_quat_mj[1], cube_quat_mj[2], cube_quat_mj[3], cube_quat_mj[0]])
    cube_yaw = cube_rot.as_euler('zyx')[0]
    
    grasp_rot = R.from_euler('z', cube_yaw) * base_rot
    g_quat_scipy = grasp_rot.as_quat()
    target_quat = np.array([g_quat_scipy[3], g_quat_scipy[0], g_quat_scipy[1], g_quat_scipy[2]])
    
    grasp_pos = cube_pos + np.array([0, 0, offset_h])
    
    move_to(grasp_pos + np.array([0, 0, 0.15]), target_quat, 1000)
    move_to(grasp_pos, target_quat, 1000)
    
    for g in range(255, -1, -5):
        data.ctrl[7] = g
        for _ in range(10):
            data.ctrl[:7] = q_ik[:7]
            step_sim()
            
    for _ in range(1000):
        data.ctrl[:7] = q_ik[:7]
        step_sim()
        
    start_pos = grasp_pos.copy()
    end_pos_hand = target_drop_pos + np.array([0, 0, offset_h])
    warped_traj = get_warped_trajectory(traj_3d, start_pos, end_pos_hand)
    
    box_yaw = R.from_matrix(box_mat).as_euler('zyx')[0]
    place_rot = R.from_euler('z', box_yaw) * base_rot
    p_quat_scipy = place_rot.as_quat()
    place_quat = np.array([p_quat_scipy[3], p_quat_scipy[0], p_quat_scipy[1], p_quat_scipy[2]])

    key_times = [0, 1]
    key_rots = R.from_quat(np.vstack([grasp_rot.as_quat(), place_rot.as_quat()]))
    slerp = Slerp(key_times, key_rots)

    for w_i, wp in enumerate(warped_traj):
        alpha = w_i / (len(warped_traj) - 1) if len(warped_traj) > 1 else 0
        rot_interp = slerp([alpha])[0]
        q_scipy = rot_interp.as_quat()
        rot_mj = np.array([q_scipy[3], q_scipy[0], q_scipy[1], q_scipy[2]])
        
        end_effector.set_target(mink.SE3.from_rotation_and_translation(mink.SO3(rot_mj), wp))
        for _ in range(100):
            configuration.update(q_ik)
            try:
                vel = mink.solve_ik(configuration, tasks, dt=model.opt.timestep, solver="quadprog", damping=1e-2)
            except Exception:
                vel = np.zeros(model.nv)
            q_ik[:7] += vel[:7] * model.opt.timestep
            data.ctrl[:7] = q_ik[:7]
            step_sim()
            
    for g in range(0, 160, 2):
        data.ctrl[7] = g
        for _ in range(5):
            data.ctrl[:7] = q_ik[:7]
            step_sim()
            
    for _ in range(500):
        data.ctrl[:7] = q_ik[:7]
        step_sim()
        
    above_drop = end_pos_hand + np.array([0, 0, 0.15])
    move_to(above_drop, place_quat, 1000)
        
    data.ctrl[7] = 255
    for _ in range(1000):
        data.ctrl[:7] = q_ik[:7]
        step_sim()


def run_eval_100_149(controller_fn):
    model = mujoco.MjModel.from_xml_path(str(Path("eval_kit/scene.xml")))
    
    # Apply physics constants uniformly
    model.opt.timestep = PHYSICS_PARAMS['timestep']
    for i in range(model.ngeom):
        name = model.geom(i).name
        if "cube" in name or "table" in name or "finger" in name:
            model.geom_friction[i] = PHYSICS_PARAMS['friction']
            model.geom_solimp[i, :5] = PHYSICS_PARAMS['solimp']
            model.geom_solref[i, :2] = PHYSICS_PARAMS['solref']
    
    print("| Seed | Result | Failure Type | Final Pos (Local) | Hit Wall |")
    print("|------|--------|--------------|-------------------|----------|")
    
    total_success = 0
    failure_counts = {
        "Missed grasp": 0,
        "Dropped in transport": 0,
        "Hit wall on entry": 0,
        "Landed outside box": 0,
        "Perched or tilted": 0,
        "Inside but not at rest": 0,
        "Box moved": 0,
        "Crash": 0
    }
    
    for seed in range(100, 150):
        data = mujoco.MjData(model)
        sample_env(seed, model, data)
        mujoco.mj_forward(model, data)
        
        box_id = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_BODY, "box")
        initial_box_pos = data.xpos[box_id].copy()
        
        tracker = {
            'max_z': 0.0,
            'hit_wall': False,
            'dropped': False,
            'lifted': False
        }
        
        def control_cb(m, d):
            try:
                cube_id = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_GEOM, "cube0_geom")
                box_bid = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_BODY, "box")
                c_pos = d.geom_xpos[cube_id]
                b_pos = d.xpos[box_bid]
                b_mat = d.xmat[box_bid].reshape(3, 3)
                
                if c_pos[2] > tracker['max_z']:
                    tracker['max_z'] = c_pos[2].item()
                    
                if c_pos[2] > 0.04:
                    tracker['lifted'] = True
                    
                if tracker['lifted'] and c_pos[2] < 0.025:
                    dist = np.hypot(c_pos[0] - b_pos[0], c_pos[1] - b_pos[1])
                    if dist > 0.15:
                        tracker['dropped'] = True
                        
                for i in range(d.ncon):
                    con = d.contact[i]
                    g1 = mujoco.mj_id2name(m, mujoco.mjtObj.mjOBJ_GEOM, con.geom1)
                    g2 = mujoco.mj_id2name(m, mujoco.mjtObj.mjOBJ_GEOM, con.geom2)
                    if g1 and g2:
                        if ("cube0" in g1 and "box_wall" in g2) or ("cube0" in g2 and "box_wall" in g1):
                            c_pos_local = b_mat.T @ (c_pos - b_pos)
                            if c_pos_local[2] > 0.040:
                                tracker['hit_wall'] = True
            except:
                pass
                
        mujoco.set_mjcb_control(control_cb)
        
        crashed = False
        crash_msg = ""
        try:
            controller_fn(model, data)
        except Exception as e:
            crashed = True
            crash_msg = str(e)[:50]
        finally:
            mujoco.set_mjcb_control(None)
            
        final_box_pos = data.xpos[box_id].copy()
        box_moved = np.linalg.norm(final_box_pos - initial_box_pos) > 1e-4
        
        box_mat = data.xmat[box_id].reshape(3, 3)
        cube_geom_id = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_GEOM, "cube0_geom")
        pos = data.geom_xpos[cube_geom_id]
        
        cube_body_id = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_BODY, "cube0")
        cube_mat = data.xmat[cube_body_id].reshape(3, 3)
        
        jnt_id = model.body_jntadr[cube_body_id]
        dof_adr = model.jnt_dofadr[jnt_id]
        vel = data.qvel[dof_adr:dof_adr+3]
        
        rel_pos = pos - final_box_pos
        local_pos = box_mat.T @ rel_pos
        
        in_bounds_xy = abs(local_pos[0]) < 0.03 and abs(local_pos[1]) < 0.03
        
        target_z = 0.02875
        good_z = abs(local_pos[2] - target_z) <= 0.005
        tilt = get_tilt(cube_mat, box_mat)
        good_tilt = tilt < 10.0
        
        at_rest = (np.linalg.norm(vel) < 0.05)
        
        pos_str = f"[{local_pos[0]:.3f}, {local_pos[1]:.3f}, {local_pos[2]:.3f}]"
        
        is_success = in_bounds_xy and good_z and good_tilt and at_rest and not box_moved and not crashed
        
        res = "Fail"
        fail_type = ""
        
        if is_success:
            res = "Pass"
            fail_type = "-"
            total_success += 1
        else:
            if crashed:
                fail_type = f"Crash: {crash_msg}"
                failure_counts["Crash"] += 1
            elif box_moved:
                fail_type = "Box moved"
                failure_counts["Box moved"] += 1
            elif not tracker['lifted']:
                fail_type = "Missed grasp"
                failure_counts["Missed grasp"] += 1
            elif tracker['dropped']:
                fail_type = "Dropped in transport"
                failure_counts["Dropped in transport"] += 1
            elif tracker['hit_wall']:
                fail_type = "Hit wall on entry"
                failure_counts["Hit wall on entry"] += 1
            elif not in_bounds_xy:
                fail_type = "Landed outside box"
                failure_counts["Landed outside box"] += 1
            elif not good_z or not good_tilt:
                fail_type = "Perched or tilted"
                failure_counts["Perched or tilted"] += 1
            else:
                fail_type = "Inside but not at rest"
                failure_counts["Inside but not at rest"] += 1
            
        print(f"| {seed} | {res} | {fail_type} | {pos_str} | {tracker['hit_wall']} |")
        
    print(f"\nFinal Result: {total_success}/50 trials succeeded.")
    print("\nFailure Totals:")
    for k, v in failure_counts.items():
        if v > 0:
            print(f"- {k}: {v}")

if __name__ == "__main__":
    run_eval_100_149(warped_replay_controller)
