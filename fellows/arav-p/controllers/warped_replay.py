"""Warped replay of the regenerated video trajectory, no arc (Week 5: 17/50).
Usage: python controllers/warped_replay.py  (any working directory). Seeds 100-149 on eval_kit_goal (kit files unchanged).
Controller code copied verbatim from part2_research/week05/run_goal.py; only paths and the entry point differ."""
import sys, builtins, json
from pathlib import Path
root=Path(__file__).resolve().parents[1]   # fellows/arav-p
sys.path.insert(0,str(root/"2026-12-04-goal-eval-kit"/"eval_kit_goal"))
import mujoco, numpy as np, mink
from scipy.spatial.transform import Rotation as R, Slerp
import evaluate
from evaluate import TOP_LEFT_SIGNS
evaluate.range = lambda *a: builtins.range(100,150) if a==(50,) else builtins.range(*a)
QC=(0.03*TOP_LEFT_SIGNS[0],0.03*TOP_LEFT_SIGNS[1])   # top-left quadrant centre in box frame (6x6 quadrants of a 12x12 box)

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
        z = p['z'] + start_pos[2] + alpha * (dz_act - dz_nom)
        
        warped.append(np.array([x, y, z]))
    return warped

def warped_replay_controller(model, data):
    with open(str(root/'pipeline'/'trajectory_3d.json'), 'r') as f:
        traj_3d = json.load(f)['points']
        
    box_id = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_BODY, "box")
    box_pos = data.xpos[box_id]
    box_mat = data.xmat[box_id].reshape(3, 3)
    
    box_z = box_pos[2] + 0.005 + 0.01875
    _t = box_pos + box_mat @ np.array([QC[0], QC[1], 0.0]); target_drop_pos = np.array([_t[0], _t[1], box_z])
    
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



REC=[]
def wrap(fn):
    def f(model,data):
        try: fn(model,data)
        finally:
            bid=mujoco.mj_name2id(model,mujoco.mjtObj.mjOBJ_BODY,"box"); gid=mujoco.mj_name2id(model,mujoco.mjtObj.mjOBJ_GEOM,"cube0_geom")
            REC.append([float(v) for v in data.xmat[bid].reshape(3,3).T@(data.geom_xpos[gid]-data.xpos[bid])])
    return f
which="warped"
evaluate.evaluate_controller(wrap(warped_replay_controller))
json.dump({str(100+i):r for i,r in enumerate(REC)},open(str(Path(__file__).parent/("local_%s.json"%which)),"w"))
