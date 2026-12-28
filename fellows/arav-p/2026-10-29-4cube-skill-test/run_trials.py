import mujoco
import numpy as np
import json
import mink
import cv2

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

def get_box_quadrants(model, data):
    box_pos = data.body('box').xpos
    box_z = box_pos[2] + 0.005 + 0.01875
    return [
        np.array([box_pos[0] + 0.04, box_pos[1] + 0.04, box_z]),
        np.array([box_pos[0] + 0.04, box_pos[1] - 0.04, box_z]),
        np.array([box_pos[0] - 0.04, box_pos[1] + 0.04, box_z]),
        np.array([box_pos[0] - 0.04, box_pos[1] - 0.04, box_z]),
    ]

def evaluate_success(data):
    successes = 0
    box_pos = data.body('box').xpos
    for i in range(4):
        pos = data.geom(f"cube{i}_geom").xpos
        if abs(pos[0] - box_pos[0]) < 0.08 and abs(pos[1] - box_pos[1]) < 0.08 and pos[2] < 0.1:
            successes += 1
    return successes

def setup_model(xml_path="scene.xml"):
    model = mujoco.MjModel.from_xml_path(xml_path)
    for i in range(model.ngeom):
        name = model.geom(i).name
        if "cube" in name or "table" in name or "finger" in name:
            model.geom_friction[i] = [2.0, 0.05, 0.0001]
            model.geom_solimp[i, :5] = [0.95, 0.99, 0.001, 0.5, 2]
            model.geom_solref[i, :2] = [0.01, 1.0]
    return model

def check_success_t0(seed):
    np.random.seed(seed)
    model = setup_model()
    data = mujoco.MjData(model)
    starts = [
        np.array([0.4, 0.15, 0.01875]),
        np.array([0.4, 0.07, 0.01875]),
        np.array([0.4, -0.01, 0.01875]),
        np.array([0.4, -0.09, 0.01875])
    ]
    for i in range(4):
        offset = (np.random.rand(2) * 0.02 - 0.01) # +- 1cm
        starts[i][:2] += offset
        data.qpos[9 + i*7 : 9 + i*7 + 2] = starts[i][:2]
        data.qpos[9 + i*7 + 2] = 0.01875
        data.qpos[9 + i*7 + 3 : 9 + i*7 + 7] = [1, 0, 0, 0]
    mujoco.mj_step(model, data)
    return evaluate_success(data) == 0

def run_trial(seed=0, record=False):
    np.random.seed(seed)
    model = setup_model()
    data = mujoco.MjData(model)
    
    starts = [
        np.array([0.4, 0.15, 0.01875]),
        np.array([0.4, 0.07, 0.01875]),
        np.array([0.4, -0.01, 0.01875]),
        np.array([0.4, -0.09, 0.01875])
    ]
    for i in range(4):
        offset = (np.random.rand(2) * 0.02 - 0.01) # +- 1cm
        starts[i][:2] += offset
        data.qpos[9 + i*7 : 9 + i*7 + 2] = starts[i][:2]
        data.qpos[9 + i*7 + 2] = 0.01875
        data.qpos[9 + i*7 + 3 : 9 + i*7 + 7] = [1, 0, 0, 0]
        
    mujoco.mj_step(model, data)
    
    with open('trajectory_3d.json', 'r') as f:
        traj_3d = json.load(f)
        
    quadrants = get_box_quadrants(model, data)
    
    frames = []
    if record:
        renderer = mujoco.Renderer(model, 720, 1280)
        
    end_effector = mink.FrameTask(
        frame_name="hand",
        frame_type="body",
        position_cost=100.0,
        orientation_cost=100.0,
        lm_damping=1.0,
    )
    target_quat = np.array([0, 1, 0, 0])
    
    tasks = [end_effector, mink.PostureTask(model, cost=1e-3)]
    posture_task = tasks[1]
    posture_task.set_target(model.key("home_scene").qpos)
    configuration = mink.Configuration(model)
    
    total_steps = 0
    
    def step_sim():
        nonlocal total_steps
        mujoco.mj_step(model, data)
        total_steps += 1
        if record and total_steps % 33 == 0:
            renderer.update_scene(data)
            frames.append(renderer.render())

    # Go home
    q_ik = model.key("home_scene").qpos.copy()
    data.ctrl[:7] = q_ik[:7]
    data.ctrl[7] = 255
    for _ in range(1000):
        step_sim()

    def move_to(tpos, steps):
        end_effector.set_target(mink.SE3.from_rotation_and_translation(mink.SO3(target_quat), tpos))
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
    for i in range(4):
        cube_pos = data.geom(f"cube{i}_geom").xpos.copy()
        grasp_pos = cube_pos + np.array([0, 0, offset_h])
        
        move_to(grasp_pos + np.array([0, 0, 0.1]), 1000)
        move_to(grasp_pos, 1000)
        
        # Close gripper
        for g in range(255, -1, -5):
            data.ctrl[7] = g
            for _ in range(10):
                data.ctrl[:7] = q_ik[:7]
                step_sim()
                
        for _ in range(1000):
            data.ctrl[:7] = q_ik[:7]
            step_sim()
            
        start_pos = grasp_pos.copy()
        end_pos_hand = quadrants[i] + np.array([0, 0, offset_h])
        warped_traj = get_warped_trajectory(traj_3d, start_pos, end_pos_hand)
        
        for wp in warped_traj:
            move_to(wp, 100)
                
        # Open gripper partway
        for g in range(0, 160, 2):
            data.ctrl[7] = g
            for _ in range(5):
                data.ctrl[:7] = q_ik[:7]
                step_sim()
                
        for _ in range(500):
            data.ctrl[:7] = q_ik[:7]
            step_sim()
            
        above_drop = end_pos_hand + np.array([0, 0, 0.1])
        move_to(above_drop, 1000)
            
        data.ctrl[7] = 255
        for _ in range(1000):
            data.ctrl[:7] = q_ik[:7]
            step_sim()
            
    for _ in range(1000):
        step_sim()
        
    succ = evaluate_success(data)
    
    if record:
        fourcc = cv2.VideoWriter_fourcc(*'mp4v')
        out_video = cv2.VideoWriter('four_cubes_demo.mp4', fourcc, 30.0, (1280, 720))
        for f in frames:
            out_video.write(cv2.cvtColor(f, cv2.COLOR_RGB2BGR))
        out_video.release()
        
    return succ, total_steps

if __name__ == "__main__":
    for s in range(10):
        assert check_success_t0(s), f"t=0 success check failed on seed {s}"
        
    print("t=0 success check passed for all 10 seeds.")
    
    results = []
    for s in range(10):
        record = (s == 0)
        succ, steps = run_trial(s, record=record)
        results.append((s, succ, steps))
        print(f"Trial {s}: {succ}/4 cubes inside, {steps} steps")
        
    full_successes = sum([1 for r in results if r[1] == 4])
    print(f"\nFinal Result: {full_successes}/10 trials succeeded completely (4/4 cubes).")
