import sys
sys.path.insert(0,'.')
DIAG={}
import sys
import mujoco
import numpy as np
import json
import mink
from scipy.spatial.transform import Rotation as R
from scipy.spatial.transform import Slerp
from pathlib import Path

from eval_kit.evaluate import PHYSICS_PARAMS, sample_env, get_tilt, success

def clean_motion_controller(model, data):
    box_id = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_BODY, "box")
    box_pos = data.xpos[box_id]
    box_mat = data.xmat[box_id].reshape(3, 3)
    
    cube_id = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_GEOM, "cube0_geom")
    cube_pos = data.geom_xpos[cube_id].copy()
    
    cube_body_id = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_BODY, "cube0")
    jnt_id = model.body_jntadr[cube_body_id]
    idx = model.jnt_qposadr[jnt_id]
    cube_quat_mj = data.qpos[idx+3:idx+7]
    cube_rot = R.from_quat([cube_quat_mj[1], cube_quat_mj[2], cube_quat_mj[3], cube_quat_mj[0]])
    cube_yaw = cube_rot.as_euler('zyx')[0]
    
    dx_local = 0.0
    dy_local = 0.0
    relative_yaw = 0.0
    
    end_effector = mink.FrameTask(frame_name="hand", frame_type="body", position_cost=100.0, orientation_cost=100.0, lm_damping=1.0)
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
    for _ in range(100):
        step_sim()

    def move_to(tpos, tquat, steps):
        hand_id = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_BODY, "hand")
        start_pos = data.xpos[hand_id].copy()
        start_rot_mat = data.xmat[hand_id].reshape(3, 3)
        start_r = R.from_matrix(start_rot_mat)
        end_r = R.from_quat([tquat[1], tquat[2], tquat[3], tquat[0]])
        
        key_times = [0, 1]
        key_rots = R.from_quat(np.vstack([start_r.as_quat(), end_r.as_quat()]))
        slerp = Slerp(key_times, key_rots)
        
        for i in range(steps):
            alpha = i / max(1, steps - 1)
            interp_pos = start_pos + alpha * (tpos - start_pos)
            interp_rot = slerp([alpha])[0]
            q_scipy = interp_rot.as_quat()
            interp_quat = np.array([q_scipy[3], q_scipy[0], q_scipy[1], q_scipy[2]])
            
            end_effector.set_target(mink.SE3.from_rotation_and_translation(mink.SO3(interp_quat), interp_pos))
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
    grasp_rot = R.from_euler('z', cube_yaw) * base_rot
    g_quat_scipy = grasp_rot.as_quat()
    target_quat = np.array([g_quat_scipy[3], g_quat_scipy[0], g_quat_scipy[1], g_quat_scipy[2]])
    
    pre_grasp_pos = cube_pos.copy() + np.array([0, 0, offset_h + 0.15])
    grasp_pos = cube_pos.copy() + np.array([0, 0, offset_h])
    
    data.ctrl[7] = 255
    move_to(pre_grasp_pos, target_quat, 500)
    move_to(grasp_pos, target_quat, 500)
    
    for g in range(255, -1, -5):
        data.ctrl[7] = g
        for _ in range(5):
            data.ctrl[:7] = q_ik[:7]
            step_sim()
            
    for _ in range(200):
        data.ctrl[:7] = q_ik[:7]
        step_sim()
        
    # Lift 3 cm above wall top
    lift_pos = grasp_pos.copy()
    lift_pos[2] = 0.07875 + offset_h
    move_to(lift_pos, target_quat, 500)
    
    local_target = np.array([dx_local, dy_local, 0.0])
    target_xy = box_pos + box_mat @ local_target
    goal_pos = lift_pos.copy()
    goal_pos[0] = target_xy[0]
    goal_pos[1] = target_xy[1]
    
    box_yaw = R.from_matrix(box_mat).as_euler('zyx')[0]
    place_rot = R.from_euler('z', box_yaw + relative_yaw) * base_rot
    p_quat_scipy = place_rot.as_quat()
    place_quat = np.array([p_quat_scipy[3], p_quat_scipy[0], p_quat_scipy[1], p_quat_scipy[2]])
    
    move_to(goal_pos, place_quat, 1000)
    hid=mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_BODY, 'hand')
    DIAG['cmd_hand_xy']=goal_pos[:2].copy(); DIAG['box_xy']=box_pos[:2].copy()
    DIAG['off_before']=(data.geom_xpos[cube_id]-data.xpos[hid])[:3].copy()
    
    # Descend to 0.5 cm above the box floor.
    # Box floor is Z=0.010. Target cube bottom = 0.015. 
    # Target cube center = 0.015 + 0.01875 = 0.03375
    descend_pos = goal_pos.copy()
    descend_pos[2] = 0.03375 + offset_h 
    move_to(descend_pos, place_quat, 500)
    
    DIAG['off_release']=(data.geom_xpos[cube_id]-data.xpos[hid])[:3].copy(); DIAG['cube_xy_rel_box']=(data.geom_xpos[cube_id]-box_pos)[:3].copy()
    for g in range(0, 256, 10):
        data.ctrl[7] = g
        for _ in range(5):
            data.ctrl[:7] = q_ik[:7]
            step_sim()
            
    lift_away_pos = descend_pos.copy()
    lift_away_pos[2] = 0.1 + offset_h
    move_to(lift_away_pos, place_quat, 500)
    
    for _ in range(1000):
        step_sim()

def run_clean_100_149(controller_fn):
    model = mujoco.MjModel.from_xml_path(str(Path("eval_kit/scene.xml")))
    model.opt.timestep = PHYSICS_PARAMS['timestep']
    for i in range(model.ngeom):
        name = model.geom(i).name
        if "cube" in name or "table" in name or "finger" in name:
            model.geom_friction[i] = PHYSICS_PARAMS['friction']
            model.geom_solimp[i, :5] = PHYSICS_PARAMS['solimp']
            model.geom_solref[i, :2] = PHYSICS_PARAMS['solref']
    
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
        
        cube_geom_id = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_GEOM, "cube0_geom")
        
        def mjcb(m, d):
            pos = d.geom_xpos[cube_geom_id]
            box_pos = d.xpos[box_id]
            box_mat = d.xmat[box_id].reshape(3, 3)
            
            tracker['max_z'] = max(tracker['max_z'], pos[2])
            if pos[2] > 0.04:
                tracker['lifted'] = True
            if tracker['lifted'] and pos[2] < 0.015 and np.linalg.norm(pos[:2] - box_pos[:2]) > 0.1:
                tracker['dropped'] = True
                
            if len(d.contact) > 0:
                for i in range(d.ncon):
                    con = d.contact[i]
                    g1 = m.geom(con.geom1).name
                    g2 = m.geom(con.geom2).name
                    if ("cube" in g1 and "box_wall" in g2) or ("cube" in g2 and "box_wall" in g1):
                        local_pos = box_mat.T @ (pos - box_pos)
                        if abs(local_pos[2]) > 0.028 or pos[2] > 0.040:
                            tracker['hit_wall'] = True
                            
        mujoco.set_mjcb_control(mjcb)
        
        crashed = False
        try:
            controller_fn(model, data)
            for _ in range(1000):
                mujoco.mj_step(model, data)
        except Exception as e:
            crashed = True
        finally:
            mujoco.set_mjcb_control(None)
            
        final_box_pos = data.xpos[box_id].copy()
        box_moved = np.linalg.norm(final_box_pos - initial_box_pos) > 1e-4
        
        is_success = success(model, data) and not box_moved and not crashed
        
        pos = data.geom_xpos[cube_geom_id]
        box_mat = data.xmat[box_id].reshape(3, 3)
        local_pos = box_mat.T @ (pos - final_box_pos)
        
        fail_type = ""
        if is_success:
            total_success += 1
            fail_type = "None"
        else:
            if crashed:
                fail_type = "Crash"
            elif box_moved:
                fail_type = "Box moved"
            elif not tracker['lifted']:
                fail_type = "Missed grasp"
            elif tracker['dropped']:
                fail_type = "Dropped in transport"
            elif tracker['hit_wall'] and (abs(local_pos[0]) < 0.05 and abs(local_pos[1]) < 0.05):
                fail_type = "Hit wall on entry"
            elif abs(local_pos[0]) > 0.03 or abs(local_pos[1]) > 0.03:
                fail_type = "Landed outside box"
            else:
                tilt = get_tilt(model, data)
                if abs(local_pos[2] - 0.02875) > 0.005 or tilt > 10.0:
                    fail_type = "Perched or tilted"
                else:
                    fail_type = "Inside but not at rest"
            
            failure_counts[fail_type] += 1
            print('SEED',seed,fail_type,'final_local',np.round(local_pos,3),{k:np.round(v,3).tolist() for k,v in DIAG.items()},flush=True)

    print(f"{total_success}/50")
    for k, v in failure_counts.items():
        if v > 0:
            print(f"{k}: {v}")

if __name__ == "__main__":
    run_clean_100_149(clean_motion_controller)
