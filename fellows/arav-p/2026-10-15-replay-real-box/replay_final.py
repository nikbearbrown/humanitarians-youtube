import mujoco
import mujoco.viewer
import numpy as np
import mink
import json
import time
import argparse
import transforms3d
from scipy.ndimage import gaussian_filter1d

def check_success(data, model):
    cube_body_id = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_BODY, "cube")
    box_b_body_id = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_BODY, "box_B")
    
    cube_pos = data.xpos[cube_body_id]
    box_b_pos = data.xpos[box_b_body_id]
    
    dx = abs(cube_pos[0] - box_b_pos[0])
    dy = abs(cube_pos[1] - box_b_pos[1])
    dz = abs(cube_pos[2] - 0.11875)
    speed = np.linalg.norm(data.cvel[cube_body_id])
    
    is_inside = (dx < 0.03) and (dy < 0.03) and (dz < 0.01)
    is_at_rest = speed < 0.01
    
    return is_inside and is_at_rest

def get_failure_type(data, model, cube_was_lifted):
    if not cube_was_lifted:
        return "missed grasp"
        
    cube_id = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_BODY, "cube")
    cube_pos = data.xpos[cube_id]
    
    if cube_pos[2] < 0.11: 
        return "dropped"
        
    return "not in box"

def evaluate_state(model, data, cube_was_lifted):
    if check_success(data, model):
        return "success"
    return get_failure_type(data, model, cube_was_lifted)

def run_single_trial(mode, randomize_amt=0.0, viewer_mode=False, view=False, record=False):
    model = mujoco.MjModel.from_xml_path("runs/phase4/scene.xml")
    data = mujoco.MjData(model)

    if randomize_amt > 0:
        cube_id = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_BODY, "cube")
        jnt_adr = model.body_jntadr[cube_id]
        qpos_adr = model.jnt_qposadr[jnt_adr]
        data.qpos[qpos_adr] += np.random.uniform(-randomize_amt, randomize_amt)
        data.qpos[qpos_adr+1] += np.random.uniform(-randomize_amt, randomize_amt)
    
    home_qpos = np.array([0, -np.pi/4, 0, -3*np.pi/4, 0, np.pi/2, np.pi/4, 0.04, 0.04])
    data.qpos[:9] = home_qpos
    data.ctrl[:7] = home_qpos[:7]
    data.ctrl[7] = 255
    mujoco.mj_forward(model, data)
    
    frames = []
    viewer = mujoco.viewer.launch_passive(model, data) if view else None
    cam = mujoco.MjvCamera()
    opt = mujoco.MjvOption()
    mujoco.mjv_defaultCamera(cam)
    mujoco.mjv_defaultOption(opt)
    
    # Set a good camera angle showing the box walls clearly
    cam.azimuth = 140.0
    cam.elevation = -30.0
    cam.distance = 1.2
    cam.lookat[:] = [0.55, -0.05, 0.1]

    if view:
        viewer = mujoco.viewer.launch_passive(model, data)
        viewer.cam.azimuth = cam.azimuth
        viewer.cam.elevation = cam.elevation
        viewer.cam.distance = cam.distance
        viewer.cam.lookat[:] = cam.lookat
    else:
        viewer = None
        
    renderer = None
    if record:
        renderer = mujoco.Renderer(model, 720, 1280)
    
    cube_id = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_BODY, "cube")
    start_cube_pos = np.copy(data.xpos[cube_id])
    c_start_str = f"[{start_cube_pos[0]:.3f}, {start_cube_pos[1]:.3f}]"
    
    configuration = mink.Configuration(model)
    configuration.update(data.qpos.copy())
    
    end_effector_task = mink.FrameTask(
        frame_name="hand",
        frame_type="body",
        position_cost=100.0,
        orientation_cost=100.0
    )
    
    posture_task = mink.PostureTask(model, cost=1e-4)
    posture_task.set_target_from_configuration(configuration)
    tasks = [end_effector_task, posture_task]
    
    rot_down = transforms3d.euler.euler2mat(np.pi, 0, 0)
    actuator_id = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_ACTUATOR, "actuator8")
    

    
    hit_wall = False
    
    render_fps = 30
    steps_per_render = max(1, int((1.0 / render_fps) / model.opt.timestep))
    step_counter = [0]
    last_render_time = [time.time()]

    def step_sim():
        nonlocal hit_wall
        data.qfrc_applied[:7] = data.qfrc_bias[:7]
        mujoco.mj_step(model, data)
        step_counter[0] += 1
        
        for i in range(data.ncon):
            con = data.contact[i]
            geom1_name = mujoco.mj_id2name(model, mujoco.mjtObj.mjOBJ_GEOM, con.geom1) or ""
            geom2_name = mujoco.mj_id2name(model, mujoco.mjtObj.mjOBJ_GEOM, con.geom2) or ""
            
            body1 = model.geom_bodyid[con.geom1]
            body2 = model.geom_bodyid[con.geom2]
            body1_name = mujoco.mj_id2name(model, mujoco.mjtObj.mjOBJ_BODY, body1) or ""
            body2_name = mujoco.mj_id2name(model, mujoco.mjtObj.mjOBJ_BODY, body2) or ""
            
            is_cube_or_hand_1 = (body1_name == "cube" or "finger" in body1_name or "hand" in body1_name)
            is_cube_or_hand_2 = (body2_name == "cube" or "finger" in body2_name or "hand" in body2_name)
            
            is_wall_1 = "box_B_wall" in geom1_name
            is_wall_2 = "box_B_wall" in geom2_name
            
            if (is_cube_or_hand_1 and is_wall_2) or (is_cube_or_hand_2 and is_wall_1):
                hit_wall = True
                
        if step_counter[0] % steps_per_render == 0:
            if viewer:
                viewer.sync()
                # real time delay
                elapsed = time.time() - last_render_time[0]
                expected = 1.0 / render_fps
                if elapsed < expected:
                    time.sleep(expected - elapsed)
                last_render_time[0] = time.time()
                
            if record:
                renderer.update_scene(data, camera=cam)
                pixels = renderer.render()
                frames.append(pixels.copy())

    def move_to_target(target_pos, gripper_ctrl, duration, steps_per_sec=500):
        start_pos = configuration.get_transform_frame_to_world("hand", "body").translation().copy()
        num_steps = max(1, int(duration * steps_per_sec))
        
        data.ctrl[actuator_id] = gripper_ctrl
        for i in range(num_steps):
            alpha = (i + 1) / num_steps
            current_target_pos = start_pos + (target_pos - start_pos) * alpha
            target_tf = mink.SE3.from_rotation_and_translation(mink.SO3.from_matrix(rot_down), current_target_pos)
            end_effector_task.set_target(target_tf)
            
            vel = mink.solve_ik(configuration, tasks, model.opt.timestep, "daqp", 1e-3)
            configuration.integrate_inplace(vel, model.opt.timestep)
            data.ctrl[:7] = configuration.q[:7]
            step_sim()
            
        for _ in range(50): step_sim()

    with open("runs/phase3/trajectory_3d.json", "r") as f:
        traj = json.load(f)
        
    xs = [t["cube"][0] for t in traj]
    ys = [t["cube"][1] for t in traj]
    zs = [t["cube"][2] for t in traj]
    
    xs_smooth = gaussian_filter1d(xs, sigma=3.0)
    ys_smooth = gaussian_filter1d(ys, sigma=3.0)
    zs_smooth = gaussian_filter1d(zs, sigma=3.0)
    
    zs_smooth[0] = 0.0
    zs_smooth[-1] = 0.0
    zs_smooth = np.clip(zs_smooth, 0.0, None)
    
    traj_start_pos = np.array([xs_smooth[0], ys_smooth[0], zs_smooth[0]])
    Z_GRASP_OFFSET = 0.103 
    
    if mode == "anchored":
        offset = start_cube_pos - (traj_start_pos + np.array([0, 0, 0.11875]))
    elif mode == "warped":
        start_offset = start_cube_pos - (traj_start_pos + np.array([0, 0, 0.11875]))
        raw_end_pos = np.array([xs_smooth[-1], ys_smooth[-1], zs_smooth[-1]]) + np.array([0, 0, 0.11875])
        box_b_center = np.array([0.4665, -0.0362, 0.11875])
        end_offset = box_b_center - raw_end_pos
        offset = start_offset # just for first point
    else:
        offset = np.array([0.45, -0.1, 0.11875]) - (traj_start_pos + np.array([0, 0, 0.11875]))

    if mode == "warped":
        first_traj_pt = np.array([xs_smooth[0], ys_smooth[0], zs_smooth[0]]) + np.array([0, 0, 0.11875]) + start_offset
    else:
        first_traj_pt = np.array([xs_smooth[0], ys_smooth[0], zs_smooth[0]]) + np.array([0, 0, 0.11875]) + offset
    
    target = np.copy(first_traj_pt)
    target[2] += 0.2
    move_to_target(target, 255.0, 1.0)
    
    target[2] = first_traj_pt[2] + Z_GRASP_OFFSET 
    move_to_target(target, 255.0, 1.0)

    for i in range(500):
        data.ctrl[actuator_id] = 255.0 - (255.0 * (i / 500.0))
        vel = mink.solve_ik(configuration, tasks, model.opt.timestep, "daqp", 1e-3)
        configuration.integrate_inplace(vel, model.opt.timestep)
        data.ctrl[:7] = configuration.q[:7]
        step_sim()
        
    data.ctrl[actuator_id] = 0.0
    for _ in range(200):
        vel = mink.solve_ik(configuration, tasks, model.opt.timestep, "daqp", 1e-3)
        configuration.integrate_inplace(vel, model.opt.timestep)
        data.ctrl[:7] = configuration.q[:7]
        step_sim()
        
    cube_was_lifted = False
    hit_wall = False # reset wall hits before trajectory playback

    num_keypoints = 10
    indices = np.linspace(0, len(traj)-1, num_keypoints).astype(int)
    time_per_segment = 4.0 / (num_keypoints - 1)
    
    for count, idx in enumerate(indices[1:]):
        raw_pt = np.array([xs_smooth[idx], ys_smooth[idx], zs_smooth[idx]]) + np.array([0, 0, 0.11875])
        if mode == "warped":
            alpha = (count + 1) / (len(indices) - 1)
            current_offset = start_offset * (1 - alpha) + end_offset * alpha
            pt = raw_pt + current_offset
        else:
            pt = raw_pt + offset
            
        target_pos = np.array([pt[0], pt[1], pt[2] + Z_GRASP_OFFSET + 0.02])
        
        move_to_target(target_pos, 0.0, time_per_segment)
        
        if data.xpos[cube_id][2] > 0.125:
            cube_was_lifted = True

    for i in range(300):
        data.ctrl[actuator_id] = 255.0 * (i / 300.0)
        vel = mink.solve_ik(configuration, tasks, model.opt.timestep, "daqp", 1e-3)
        configuration.integrate_inplace(vel, model.opt.timestep)
        data.ctrl[:7] = configuration.q[:7]
        step_sim()
        
    if mode == "warped":
        raw_last = np.array([xs_smooth[-1], ys_smooth[-1], zs_smooth[-1]]) + np.array([0, 0, 0.11875])
        last_pt = raw_last + end_offset
    else:
        last_pt = np.array([xs_smooth[-1], ys_smooth[-1], zs_smooth[-1]]) + np.array([0, 0, 0.11875]) + offset
        
    target_pos = np.copy(last_pt)
    target_pos[2] += 0.2
    move_to_target(target_pos, 255.0, 1.0)

    for _ in range(500): step_sim()

    result = evaluate_state(model, data, cube_was_lifted)
    
    if record and len(frames) > 0:
        import imageio
        imageio.mimsave("runs/phase4/warped_demo.mp4", frames, fps=30, quality=5)
        print("Saved runs/phase4/warped_demo.mp4")

    if viewer:
        print("Trial finished. Close the viewer window to exit.")
        while viewer.is_running():
            viewer.sync()
            time.sleep(0.1)
        viewer.close()
    
    return result, c_start_str, hit_wall

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", type=str, default="fixed", choices=["fixed", "anchored", "warped"])
    
    parser.add_argument("--randomization", type=float, default=0.0)
    parser.add_argument("--view", action="store_true", help="Run one trial in passive viewer")
    parser.add_argument("--record", action="store_true", help="Record one trial to warped_demo.mp4")
    parser.add_argument("--eval", action="store_true")
    args = parser.parse_args()
    
    if args.eval:
        for rand_amt in [0.02, 0.03]:
            print(f"\nEvaluating with +/- {rand_amt*100:.0f}cm Randomization")
            print("=" * 82)
            print(f"| {'Trial':^5} | {'Version':^10} | {'Result':^10} | {'Failure Mode':<15} | {'Cube Start':^16} | {'Hit Wall?':^9} |")
            print("-" * 82)
            
            for mode in ["fixed", "anchored", "warped"]:
                success_count = 0
                np.random.seed(42 + int(rand_amt*100))
                for i in range(20):
                    res, c_start, hit_wall = run_single_trial(mode=mode, randomize_amt=rand_amt)
                    if res == "success":
                        success_count += 1
                        fail_mode = ""
                    else:
                        fail_mode = res
                        res = "fail"
                    hit_str = "YES" if hit_wall else "NO"
                    print(f"| {i+1:5d} | {mode:^10} | {res:^10} | {fail_mode:<15} | {c_start:^16} | {hit_str:^9} |")
                print("-" * 82)
                print(f"Total {mode.capitalize()} Success (+/- {rand_amt*100:.0f}cm): {success_count}/20\n")
            
    elif not args.eval:
        out = run_single_trial(mode=args.mode, randomize_amt=args.randomization, view=args.view, record=args.record)
        print("Result:", out)
        
