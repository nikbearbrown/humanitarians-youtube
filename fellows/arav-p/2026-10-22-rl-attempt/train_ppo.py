import os
import time
import json
import argparse
import numpy as np
import mujoco
import mink
import transforms3d
from scipy.ndimage import gaussian_filter1d
import gymnasium as gym

from stable_baselines3 import PPO
from stable_baselines3.common.vec_env import SubprocVecEnv, DummyVecEnv
from stable_baselines3.common.env_util import make_vec_env
from stable_baselines3.common.callbacks import BaseCallback, EvalCallback

BASELINE_RESULTS = {
    0: ("FAIL", "missed grasp"),
    1: ("FAIL", "missed grasp"),
    2: ("FAIL", "missed grasp"),
    3: ("SUCCESS", ""),
    4: ("SUCCESS", ""),
    5: ("FAIL", "missed grasp"),
    6: ("FAIL", "wall clip on entry"),
    7: ("SUCCESS", ""),
    8: ("SUCCESS", ""),
    9: ("SUCCESS", ""),
    10: ("FAIL", "wall clip on entry"),
    11: ("SUCCESS", ""),
    12: ("SUCCESS", ""),
    13: ("FAIL", "missed grasp"),
    14: ("FAIL", "missed grasp"),
    15: ("SUCCESS", ""),
    16: ("SUCCESS", ""),
    17: ("FAIL", "wall clip on entry"),
    18: ("FAIL", "dropped"),
    19: ("FAIL", "missed grasp"),
    20: ("SUCCESS", ""),
    21: ("SUCCESS", ""),
    22: ("SUCCESS", ""),
    23: ("SUCCESS", ""),
    24: ("SUCCESS", ""),
    25: ("FAIL", "wall clip on entry"),
    26: ("FAIL", "missed grasp"),
    27: ("FAIL", "dropped"),
    28: ("SUCCESS", ""),
    29: ("FAIL", "wall clip on entry"),
    30: ("FAIL", "missed grasp"),
    31: ("FAIL", "wall clip on entry"),
    32: ("SUCCESS", ""),
    33: ("FAIL", "dropped"),
    34: ("SUCCESS", ""),
    35: ("FAIL", "missed grasp"),
    36: ("SUCCESS", ""),
    37: ("FAIL", "missed grasp"),
    38: ("FAIL", "dropped"),
    39: ("SUCCESS", ""),
    40: ("FAIL", "wall clip on entry"),
    41: ("SUCCESS", ""),
    42: ("FAIL", "missed grasp"),
    43: ("FAIL", "missed grasp"),
    44: ("FAIL", "dropped"),
    45: ("SUCCESS", ""),
    46: ("FAIL", "dropped"),
    47: ("FAIL", "wall clip on entry"),
    48: ("SUCCESS", ""),
    49: ("SUCCESS", "")
}

class TimeLimitCallback(BaseCallback):
    def __init__(self, time_limit_sec, verbose=0):
        super().__init__(verbose)
        self.time_limit_sec = time_limit_sec
        self.start_time = None
    def _on_training_start(self, locals_=None, globals_=None):
        self.start_time = time.time()
    def _on_step(self):
        if time.time() - self.start_time > self.time_limit_sec:
            if self.verbose > 0:
                print(f"Time limit of {self.time_limit_sec}s reached. Stopping training.")
            return False
        return True

class FrankaWarpedEnv(gym.Env):
    def __init__(self, mode="train"):
        super().__init__()
        self.mode = mode
        # Action: dx, dy, dz, dyaw
        self.action_space = gym.spaces.Box(low=-1.0, high=1.0, shape=(4,), dtype=np.float32)
        
        # Obs: cube (x,y,z), cube yaw (sin,cos), box (x,y), gripper (x,y,z), gripper width, progress [0,1]
        self.observation_space = gym.spaces.Box(low=-10.0, high=10.0, shape=(12,), dtype=np.float32)
        
        self.model = mujoco.MjModel.from_xml_path("runs/phase5/scene.xml")
        self.data = mujoco.MjData(self.model)
        
        self.cube_id = mujoco.mj_name2id(self.model, mujoco.mjtObj.mjOBJ_BODY, "cube")
        self.jnt_adr = self.model.body_jntadr[self.cube_id]
        self.qpos_adr = self.model.jnt_qposadr[self.jnt_adr]
        
        self.box_b_id = mujoco.mj_name2id(self.model, mujoco.mjtObj.mjOBJ_BODY, "box_B")
        self.actuator_id = mujoco.mj_name2id(self.model, mujoco.mjtObj.mjOBJ_ACTUATOR, "actuator8")
        
        with open("runs/phase3/trajectory_3d.json", "r") as f:
            traj = json.load(f)
            
        xs, ys, zs = [t["cube"][0] for t in traj], [t["cube"][1] for t in traj], [t["cube"][2] for t in traj]
        self.xs_smooth = gaussian_filter1d(xs, 3.0)
        self.ys_smooth = gaussian_filter1d(ys, 3.0)
        self.zs_smooth = gaussian_filter1d(zs, 3.0)
        self.zs_smooth[0] = self.zs_smooth[-1] = 0.0
        self.zs_smooth = np.clip(self.zs_smooth, 0.0, None)
        
        self.traj_len = len(self.xs_smooth)
        self.Z_GRASP_OFFSET = 0.103
        
    def _is_valid_start(self, c_x, c_y, b_x, b_y):
        if not (0.469 <= c_x <= 0.831) or not (-0.281 <= c_y <= 0.281): return False
        if not (0.49 <= b_x <= 0.81) or not (-0.26 <= b_y <= 0.26): return False
        if np.sqrt(c_x**2 + c_y**2) > 0.85 or np.sqrt(b_x**2 + b_y**2) > 0.85: return False
        if np.sqrt((c_x - b_x)**2 + (c_y - b_y)**2) < (0.04 + 0.01875 + 0.05): return False
        return True

    def _sample_train_state(self):
        while True:
            c_x = 0.45 + np.random.uniform(-0.40, 0.40)
            c_y = -0.1 + np.random.uniform(-0.40, 0.40)
            b_x = 0.4665 + np.random.uniform(-0.40, 0.40)
            b_y = -0.0362 + np.random.uniform(-0.40, 0.40)
            if self._is_valid_start(c_x, c_y, b_x, b_y):
                break
        theta = np.random.uniform(-np.pi, np.pi)
        return c_x, c_y, b_x, b_y, theta

    def _get_exact_baseline_state(self, seed):
        np.random.seed(seed)
        while True:
            c_x = 0.45 + np.random.uniform(-0.40, 0.40)
            c_y = -0.1 + np.random.uniform(-0.40, 0.40)
            b_x = 0.4665 + np.random.uniform(-0.40, 0.40)
            b_y = -0.0362 + np.random.uniform(-0.40, 0.40)
            if self._is_valid_start(c_x, c_y, b_x, b_y):
                break
        np.random.seed(seed)
        theta = np.random.uniform(-np.pi, np.pi)
        return c_x, c_y, b_x, b_y, theta

    def reset(self, seed=None, options=None):
        super().reset(seed=seed)
        if seed is not None:
            np.random.seed(seed)
            
        if self.mode == "eval" and seed is not None and seed < 50:
            c_x, c_y, b_x, b_y, theta = self._get_exact_baseline_state(seed)
        else:
            c_x, c_y, b_x, b_y, theta = self._sample_train_state()
                
        self.model.body_pos[self.box_b_id][0] = b_x
        self.model.body_pos[self.box_b_id][1] = b_y
        
        self.data.qpos[self.qpos_adr] = c_x
        self.data.qpos[self.qpos_adr+1] = c_y
        
        self.cube_yaw = theta
        self.data.qpos[self.qpos_adr+3:self.qpos_adr+7] = [np.cos(theta/2), 0, 0, np.sin(theta/2)]
        
        home_qpos = np.array([0, -np.pi/4, 0, -3*np.pi/4, 0, np.pi/2, np.pi/4, 0.04, 0.04])
        self.data.qpos[:9] = home_qpos
        self.data.ctrl[:7] = home_qpos[:7]
        self.data.ctrl[7] = 255
        mujoco.mj_forward(self.model, self.data)
        
        self.start_cube_pos = np.copy(self.data.xpos[self.cube_id])
        
        self.configuration = mink.Configuration(self.model)
        self.configuration.update(self.data.qpos.copy())
        self.end_effector_task = mink.FrameTask("hand", "body", position_cost=100.0, orientation_cost=100.0)
        self.posture_task = mink.PostureTask(self.model, cost=1e-4)
        self.posture_task.set_target_from_configuration(self.configuration)
        self.tasks = [self.end_effector_task, self.posture_task]
        
        self.base_yaw = theta % (np.pi / 2)
        if self.base_yaw > np.pi / 4:
            self.base_yaw -= np.pi / 2
        
        traj_start_pos = np.array([self.xs_smooth[0], self.ys_smooth[0], self.zs_smooth[0]])
        self.start_offset = self.start_cube_pos - (traj_start_pos + np.array([0, 0, 0.11875]))
        raw_end_pos = np.array([self.xs_smooth[-1], self.ys_smooth[-1], self.zs_smooth[-1]]) + np.array([0, 0, 0.11875])
        box_b_center = np.array([b_x, b_y, 0.11875])  
        self.end_offset = box_b_center - raw_end_pos
        
        self._run_pre_lift()
        
        self.step_count = 0
        self.traj_idx = 1
        
        self.accumulated_dx = 0.0
        self.accumulated_dy = 0.0
        self.accumulated_dz = 0.0
        self.accumulated_dyaw = 0.0
        self.hit_wall_in_episode = False
        
        return self._get_obs(), {}

    def _step_sim(self):
        self.data.qfrc_applied[:7] = self.data.qfrc_bias[:7]
        mujoco.mj_step(self.model, self.data)

    def _move_to_target(self, target_pos, gripper_ctrl, duration, steps_per_sec=500, yaw_offset=0.0):
        start_pos = self.configuration.get_transform_frame_to_world("hand", "body").translation().copy()
        num_steps = max(1, int(duration * steps_per_sec))
        self.data.ctrl[self.actuator_id] = gripper_ctrl
        
        rot_down = transforms3d.euler.euler2mat(np.pi, 0, self.base_yaw + yaw_offset)
        
        for i in range(num_steps):
            alpha = (i + 1) / num_steps
            current_target_pos = start_pos + (target_pos - start_pos) * alpha
            target_tf = mink.SE3.from_rotation_and_translation(mink.SO3.from_matrix(rot_down), current_target_pos)
            self.end_effector_task.set_target(target_tf)
            vel = mink.solve_ik(self.configuration, self.tasks, self.model.opt.timestep, "daqp", 1e-3)
            self.configuration.integrate_inplace(vel, self.model.opt.timestep)
            self.data.ctrl[:7] = self.configuration.q[:7]
            self._step_sim()

    def _run_pre_lift(self):
        first_traj_pt = np.array([self.xs_smooth[0], self.ys_smooth[0], self.zs_smooth[0]]) + np.array([0, 0, 0.11875]) + self.start_offset
        
        target = np.copy(first_traj_pt)
        target[2] += 0.2
        self._move_to_target(target, 255.0, 1.0)
        
        target[2] = first_traj_pt[2] + self.Z_GRASP_OFFSET 
        self._move_to_target(target, 255.0, 1.0)

        for i in range(500):
            self.data.ctrl[self.actuator_id] = 255.0 - (255.0 * (i / 500.0))
            vel = mink.solve_ik(self.configuration, self.tasks, self.model.opt.timestep, "daqp", 1e-3)
            self.configuration.integrate_inplace(vel, self.model.opt.timestep)
            self.data.ctrl[:7] = self.configuration.q[:7]
            self._step_sim()
            
        self.data.ctrl[self.actuator_id] = 0.0
        for _ in range(200):
            vel = mink.solve_ik(self.configuration, self.tasks, self.model.opt.timestep, "daqp", 1e-3)
            self.configuration.integrate_inplace(vel, self.model.opt.timestep)
            self.data.ctrl[:7] = self.configuration.q[:7]
            self._step_sim()

    def _get_obs(self):
        cube_pos = self.data.xpos[self.cube_id]
        
        quat = self.data.qpos[self.qpos_adr+3:self.qpos_adr+7]
        yaw = transforms3d.euler.quat2euler(quat)[2]
        c_sin = np.sin(4 * yaw)
        c_cos = np.cos(4 * yaw)
        
        box_pos = self.data.xpos[self.box_b_id]
        grip_pos = self.configuration.get_transform_frame_to_world("hand", "body").translation()
        grip_w = self.data.qpos[7] + self.data.qpos[8]
        prog = self.traj_idx / (self.traj_len - 1)
        
        obs = np.concatenate([
            cube_pos,
            [c_sin, c_cos],
            box_pos[:2],
            grip_pos,
            [grip_w],
            [prog]
        ]).astype(np.float32)
        return obs

    def step(self, action):
        dx, dy, dz, dyaw = action
        
        dx = float(np.clip(dx, -1.0, 1.0)) * 0.03
        dy = float(np.clip(dy, -1.0, 1.0)) * 0.03
        dz = float(np.clip(dz, -1.0, 1.0)) * 0.03
        dyaw = float(np.clip(dyaw, -1.0, 1.0)) * np.radians(15)
        
        self.accumulated_dx += dx
        self.accumulated_dy += dy
        self.accumulated_dz += dz
        self.accumulated_dyaw += dyaw
        
        idx = self.traj_idx
        raw_pt = np.array([self.xs_smooth[idx], self.ys_smooth[idx], self.zs_smooth[idx]]) + np.array([0, 0, 0.11875])
        alpha = idx / (self.traj_len - 1)
        current_offset = self.start_offset * (1 - alpha) + self.end_offset * alpha
        pt = raw_pt + current_offset
        
        base_target_pos = np.array([pt[0], pt[1], pt[2] + self.Z_GRASP_OFFSET + 0.01])
        target_pos = base_target_pos + np.array([self.accumulated_dx, self.accumulated_dy, self.accumulated_dz])
        
        # 66 frames for 4 seconds -> 0.06s per frame
        self._move_to_target(target_pos, 0.0, 0.06, yaw_offset=self.accumulated_dyaw)
        
        wall_contact = False
        for i in range(self.data.ncon):
            con = self.data.contact[i]
            g1 = mujoco.mj_id2name(self.model, mujoco.mjtObj.mjOBJ_GEOM, con.geom1) or ""
            g2 = mujoco.mj_id2name(self.model, mujoco.mjtObj.mjOBJ_GEOM, con.geom2) or ""
            b1 = self.model.geom_bodyid[con.geom1]
            b2 = self.model.geom_bodyid[con.geom2]
            n1 = mujoco.mj_id2name(self.model, mujoco.mjtObj.mjOBJ_BODY, b1) or ""
            n2 = mujoco.mj_id2name(self.model, mujoco.mjtObj.mjOBJ_BODY, b2) or ""
            
            is_cube_or_hand_1 = (n1 == "cube" or "finger" in n1 or "hand" in n1)
            is_cube_or_hand_2 = (n2 == "cube" or "finger" in n2 or "hand" in n2)
            is_wall_1 = "box_B_wall" in g1
            is_wall_2 = "box_B_wall" in g2
            if (is_cube_or_hand_1 and is_wall_2) or (is_cube_or_hand_2 and is_wall_1):
                wall_contact = True
                self.hit_wall_in_episode = True
                
        cube_pos = self.data.xpos[self.cube_id]
        grip_pos = self.configuration.get_transform_frame_to_world("hand", "body").translation()
        
        dist = np.linalg.norm(cube_pos - pt)
        reward = -float(dist)
        
        if wall_contact:
            reward -= 2.0
            
        if cube_pos[2] < 0.11:
            reward -= 5.0
            return self._get_obs(), reward, True, False, {"fail_reason": "dropped"}
            
        if np.linalg.norm(grip_pos - cube_pos) > 0.15:
            reward -= 5.0
            fail_reason = "missed grasp" if self.traj_idx < 15 else "dropped"
            return self._get_obs(), reward, True, False, {"fail_reason": fail_reason}
            
        self.traj_idx += 1
        
        done = False
        info = {}
        if self.traj_idx >= self.traj_len:
            self._move_to_target(target_pos, 255.0, 0.5, yaw_offset=self.accumulated_dyaw)
            for _ in range(300):
                self._step_sim()
                
            dx = abs(self.data.xpos[self.cube_id][0] - self.data.xpos[self.box_b_id][0])
            dy = abs(self.data.xpos[self.cube_id][1] - self.data.xpos[self.box_b_id][1])
            dz = abs(self.data.xpos[self.cube_id][2] - 0.11875)
            speed = np.linalg.norm(self.data.cvel[self.cube_id])
            
            if dx < 0.03 and dy < 0.03 and dz < 0.01 and speed < 0.01:
                reward += 10.0
                info["fail_reason"] = "success"
            else:
                if self.hit_wall_in_episode:
                    info["fail_reason"] = "wall clip on entry"
                else:
                    info["fail_reason"] = "not in box"
            done = True
            
        return self._get_obs(), reward, done, False, info

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--eval_only", action="store_true")
    args = parser.parse_args()
    
    os.makedirs("runs/phase5/ppo_log", exist_ok=True)
    os.makedirs("runs/phase5/best_model", exist_ok=True)
    
    if not args.eval_only:
        print("Starting PPO Training...")
        env = make_vec_env(FrankaWarpedEnv, n_envs=8, env_kwargs={"mode": "train"}, vec_env_cls=SubprocVecEnv, seed=1000)
        
        eval_env_cb = make_vec_env(FrankaWarpedEnv, n_envs=1, env_kwargs={"mode": "train"}, seed=5000)
        eval_callback = EvalCallback(
            eval_env_cb, 
            best_model_save_path='./runs/phase5/best_model/',
            log_path='./runs/phase5/best_model/', 
            eval_freq=10000,
            deterministic=True, 
            render=False,
            verbose=1
        )
        
        # Limit training to 85 minutes
        time_limit = TimeLimitCallback(85 * 60, verbose=1)
        
        model = PPO("MlpPolicy", env, policy_kwargs=dict(net_arch=[64, 64]), verbose=1, 
                    tensorboard_log="./runs/phase5/ppo_log/", n_steps=512, batch_size=64)
                    
        # Requesting 400,000 timesteps (~15-20 min execution with 8 envs)
        model.learn(total_timesteps=400_000, callback=[eval_callback, time_limit])
        model.save("runs/phase5/best_model/final_model")
        print("Training complete.")
    
    print("\nLoading best model for Evaluation...")
    best_model_path = "./runs/phase5/best_model/best_model.zip"
    if os.path.exists(best_model_path):
        model = PPO.load(best_model_path)
    else:
        model = PPO.load("runs/phase5/best_model/final_model.zip")
        
    eval_env = FrankaWarpedEnv(mode="eval")
    
    print("\n=============================================")
    print("Evaluating Residual RL on Seeds 0-49")
    print("=============================================")
    print("| Trial | Baseline Status | Baseline Fail Mode | RL Status | RL Fail Mode       |")
    print("|-------|-----------------|--------------------|-----------|--------------------|")
    
    success_rl = 0
    failures_rl = {}
    
    for seed in range(50):
        obs, info = eval_env.reset(seed=seed)
        done = False
        while not done:
            action, _ = model.predict(obs, deterministic=True)
            obs, reward, done, trunc, info = eval_env.step(action)
            
        fail_reason_rl = info.get("fail_reason", "unknown")
        
        base_status, base_fail = BASELINE_RESULTS[seed]
        
        if fail_reason_rl == "success":
            success_rl += 1
            rl_status = "SUCCESS"
            rl_fail = ""
        else:
            rl_status = "FAIL   "
            rl_fail = fail_reason_rl
            failures_rl[rl_fail] = failures_rl.get(rl_fail, 0) + 1
            
        print(f"| {seed:3d}   | {base_status:15s} | {base_fail:18s} | {rl_status:9s} | {rl_fail:18s} |")
        
    print(f"\nFinal RL Success Rate: {success_rl}/50 ({(success_rl/50)*100:.1f}%)")
    print("\nRL Failure Breakdown:")
    for f_type, count in failures_rl.items():
        print(f"  - {f_type}: {count}")
