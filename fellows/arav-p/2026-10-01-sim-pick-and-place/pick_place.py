import mujoco
import mujoco.viewer
import numpy as np
import mink
import transforms3d
import time

model = mujoco.MjModel.from_xml_path('runs/phase1/scene.xml')

def check_success(data, model):
    cube_body_id = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_BODY, "cube")
    box_b_body_id = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_BODY, "box_b")
    
    cube_pos = data.xpos[cube_body_id]
    box_b_pos = data.xpos[box_b_body_id]
    
    dx = abs(cube_pos[0] - box_b_pos[0])
    dy = abs(cube_pos[1] - box_b_pos[1])
    dz = cube_pos[2] - box_b_pos[2]
    speed = np.linalg.norm(data.cvel[cube_body_id])
    
    # Inner area is 12x12 cm -> 0.06 half-extent. Cube is 4cm -> 0.02 half-extent.
    # Center dx/dy must be < 0.04 to not hit walls. Tolerance up to 0.05.
    is_inside = (dx < 0.05) and (dy < 0.05) and (0.02 <= dz < 0.06)
    is_at_rest = speed < 0.01
    
    return is_inside and is_at_rest

def get_failure_type(cube_pos, box_b_pos, speed):
    if cube_pos[2] < 0.15:
        return "dropped off table"
    
    box_a_x = 0.45
    box_a_y = 0.0
    dx_a = abs(cube_pos[0] - box_a_x)
    dy_a = abs(cube_pos[1] - box_a_y)
    
    if dx_a < 0.06 and dy_a < 0.06:
        return "missed grasp"
    
    return "not in box B"

def print_box_bounds(model, data):
    box_a_body_id = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_BODY, "box_a")
    box_b_body_id = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_BODY, "box_b")
    
    pos_a = data.xpos[box_a_body_id]
    pos_b = data.xpos[box_b_body_id]
    
    # Inner half-extent = 0.06. Wall thickness = 0.02 (0.01 half-extent * 2).
    # Outer dimension = 0.06 + 0.02 = 0.08 half-extent.
    print(f"Box A Center: [{pos_a[0]:.3f}, {pos_a[1]:.3f}]")
    print(f"  X bounds (Outer): [{pos_a[0]-0.08:.3f}, {pos_a[0]+0.08:.3f}]")
    print(f"  Y bounds (Outer): [{pos_a[1]-0.08:.3f}, {pos_a[1]+0.08:.3f}]")
    
    print(f"Box B Center: [{pos_b[0]:.3f}, {pos_b[1]:.3f}]")
    print(f"  X bounds (Outer): [{pos_b[0]-0.08:.3f}, {pos_b[0]+0.08:.3f}]")
    print(f"  Y bounds (Outer): [{pos_b[1]-0.08:.3f}, {pos_b[1]+0.08:.3f}]")
    
    gap = (pos_b[0]-0.08) - (pos_a[0]+0.08)
    print(f"Gap between Box A and Box B (X-axis): {gap:.3f} m")
    if gap >= 0.05:
        print("-> CHECK PASSED: Gap is at least 5 cm.")
    else:
        print("-> CHECK FAILED: Boxes overlap or gap is < 5 cm.")

def run_trial(trial_name, randomize=True, use_viewer=False):
    data = mujoco.MjData(model)
    mujoco.mj_resetData(model, data)
    
    if randomize:
        cube_joint_id = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_JOINT, "cube_joint")
        qpos_idx = model.jnt_qposadr[cube_joint_id]
        
        dx = np.random.uniform(-0.02, 0.02)
        dy = np.random.uniform(-0.02, 0.02)
        data.qpos[qpos_idx] += dx
        data.qpos[qpos_idx+1] += dy

    home_qpos = np.array([0, -np.pi/4, 0, -3*np.pi/4, 0, np.pi/2, np.pi/4, 0.04, 0.04])
    data.qpos[:9] = home_qpos
    data.ctrl[:7] = home_qpos[:7]
    data.ctrl[7] = 255
    mujoco.mj_forward(model, data)

    viewer = None
    if use_viewer:
        viewer = mujoco.viewer.launch_passive(model, data)

    def step_sim():
        step_start = time.time()
        data.qfrc_applied[:7] = data.qfrc_bias[:7]
        mujoco.mj_step(model, data)
        if viewer is not None and viewer.is_running():
            viewer.sync()
            time_until_next_step = model.opt.timestep - (time.time() - step_start)
            if time_until_next_step > 0:
                time.sleep(time_until_next_step)

    # Let the cube drop and settle
    for _ in range(500):
        step_sim()

    # Check success at time zero (should be False)
    success_at_zero = check_success(data, model)
    print(f"[{trial_name}] success() at time zero: {success_at_zero}")

    configuration = mink.Configuration(model)
    q = data.qpos.copy()
    configuration.update(q)

    end_effector_task = mink.FrameTask(
        frame_name="hand",
        frame_type="body",
        position_cost=100.0,
        orientation_cost=100.0,
    )
    posture_task = mink.PostureTask(model, cost=1e-4)
    posture_task.set_target_from_configuration(configuration)
    tasks = [end_effector_task, posture_task]

    hand_id = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_BODY, "hand")
    cube_body_id = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_BODY, "cube")
    box_b_body_id = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_BODY, "box_b")
    left_finger_id = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_BODY, "left_finger")
    right_finger_id = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_BODY, "right_finger")

    rot_down = transforms3d.euler.euler2mat(np.pi, 0, 0)

    def move_to_target(target_pos, gripper_ctrl, duration, steps_per_sec=500):
        start_pos = configuration.get_transform_frame_to_world("hand", "body").translation().copy()
        num_steps = int(duration * steps_per_sec)
        
        data.ctrl[7] = gripper_ctrl
        for i in range(num_steps):
            alpha = (i + 1) / num_steps
            current_target_pos = start_pos + (target_pos - start_pos) * alpha
            target_tf = mink.SE3.from_rotation_and_translation(
                mink.SO3.from_matrix(rot_down), current_target_pos
            )
            end_effector_task.set_target(target_tf)
            
            vel = mink.solve_ik(configuration, tasks, model.opt.timestep, "daqp", 1e-3)
            configuration.integrate_inplace(vel, model.opt.timestep)
            
            data.ctrl[:7] = configuration.q[:7]
            step_sim()
            
        for _ in range(100): step_sim()

    cube_pos_init = data.xpos[cube_body_id].copy()
    cube_start_str = f"[{cube_pos_init[0]:.3f}, {cube_pos_init[1]:.3f}]"
    
    target = cube_pos_init.copy()
    target[2] += 0.2
    move_to_target(target, 255, 1.0)
    
    target[2] = cube_pos_init[2] + 0.103 
    move_to_target(target, 255, 1.0)
    
    for i in range(500):
        data.ctrl[7] = 255 - (255 * (i / 500.0))
        vel = mink.solve_ik(configuration, tasks, model.opt.timestep, "daqp", 1e-3)
        configuration.integrate_inplace(vel, model.opt.timestep)
        data.ctrl[:7] = configuration.q[:7]
        step_sim()
        
    data.ctrl[7] = 0
    for _ in range(300):
        vel = mink.solve_ik(configuration, tasks, model.opt.timestep, "daqp", 1e-3)
        configuration.integrate_inplace(vel, model.opt.timestep)
        data.ctrl[:7] = configuration.q[:7]
        step_sim()
        
    # Count contacts right before lift
    contacts_at_lift = 0
    for i in range(data.ncon):
        con = data.contact[i]
        b1 = model.geom_bodyid[con.geom1]
        b2 = model.geom_bodyid[con.geom2]
        if (b1 == cube_body_id and b2 in [left_finger_id, right_finger_id]) or \
           (b2 == cube_body_id and b1 in [left_finger_id, right_finger_id]):
            contacts_at_lift += 1
            
    target[2] += 0.3
    move_to_target(target, 0, 1.5)
    
    box_b_pos = data.xpos[box_b_body_id].copy()
    target = box_b_pos.copy()
    target[2] += 0.4
    move_to_target(target, 0, 1.5)
    
    target[2] = box_b_pos[2] + 0.15
    move_to_target(target, 0, 1.5)
    
    for i in range(200):
        data.ctrl[7] = 255 * (i / 200.0)
        vel = mink.solve_ik(configuration, tasks, model.opt.timestep, "daqp", 1e-3)
        configuration.integrate_inplace(vel, model.opt.timestep)
        data.ctrl[:7] = configuration.q[:7]
        step_sim()
        
    data.ctrl[7] = 255
    target[2] += 0.2
    move_to_target(target, 255, 1.0)
    
    for _ in range(500): step_sim()
        
    is_success = check_success(data, model)
    speed = np.linalg.norm(data.cvel[cube_body_id])
    final_cube_pos = data.xpos[cube_body_id].copy()
    
    if viewer is not None:
        viewer.close()
        
    return is_success, cube_start_str, contacts_at_lift, final_cube_pos, box_b_pos, speed

if __name__ == "__main__":
    dummy_data = mujoco.MjData(model)
    mujoco.mj_forward(model, dummy_data)
    print("\n--- Box Bounds Check ---")
    print_box_bounds(model, dummy_data)
    print("------------------------\n")
    
    print("Running Demo Trial with Viewer...")
    is_success, c_start, contacts, c_pos, b_pos, spd = run_trial("Demo Trial", randomize=True, use_viewer=True)
    print(f"Demo Trial finished. Success: {is_success}")

    print("\nStarting 20 Headless Evaluation Trials...")
    print(f"| {'Trial':^5} | {'Result':^7} | {'Failure Type':^15} | {'Cube Start Pos':^16} | {'Contacts':^8} |")
    print(f"|-------|---------|-----------------|------------------|----------|")

    success_count = 0
    for i in range(20):
        is_success, c_start, contacts, c_pos, b_pos, spd = run_trial(f"Trial {i+1}", randomize=True, use_viewer=False)
        
        if is_success:
            result = "success"
            fail_type = "-"
            success_count += 1
        else:
            result = "fail"
            fail_type = get_failure_type(c_pos, b_pos, spd)
            if spd >= 0.01:
                fail_type += " (moving)"
                
        print(f"| {i+1:5d} | {result:7s} | {fail_type:<15} | {c_start:^16} | {contacts:8d} |")

    print(f"\nTotal Success Rate: {success_count}/20 ({(success_count/20)*100:.1f}%)")
