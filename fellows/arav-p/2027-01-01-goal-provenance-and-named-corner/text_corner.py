import mujoco
import numpy as np
from evaluate import evaluate_controller

def controller_fn(model, data, goal_local=(0.0, 0.0)):  # CHANGE: goal_local = box-frame (x, y) drop target; (0,0) = original behaviour
    body_id = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_BODY, "hand")
    cube_geom_id = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_GEOM, "cube0_geom")
    cube_body_id = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_BODY, "cube0")
    box_id = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_BODY, "box")
    
    q_target = data.qpos[:7].copy()
    
    def get_down_mat(yaw):
        return np.array([
            [np.cos(yaw), np.sin(yaw), 0],
            [np.sin(yaw), -np.cos(yaw), 0],
            [0, 0, -1]
        ])
        
    def get_best_yaw(target_yaw, current_yaw=0.0):
        diff = target_yaw - current_yaw
        diff = (diff + np.pi/4) % (np.pi/2) - np.pi/4
        return current_yaw + diff
        
    def slerp(R1, R2, t):
        R_err = R2 @ R1.T
        angle = np.arccos(np.clip((np.trace(R_err) - 1) / 2, -1.0, 1.0))
        if angle > 1e-6:
            axis = np.array([R_err[2,1]-R_err[1,2], R_err[0,2]-R_err[2,0], R_err[1,0]-R_err[0,1]])
            axis = axis / np.linalg.norm(axis)
            import scipy.linalg
            return scipy.linalg.expm(np.array([[0, -axis[2], axis[1]],
                                               [axis[2], 0, -axis[0]],
                                               [-axis[1], axis[0], 0]]) * angle * t) @ R1
        return R1
        
    def move_to(target_pos, target_mat, gripper_ctrl, steps=400, pos_gain=0.1, wait_steps=0):
        nonlocal q_target
        start_pos = data.xpos[body_id].copy()
        start_mat = data.xmat[body_id].reshape(3, 3).copy()
        
        for i in range(steps):
            t = (i + 1) / steps
            t = t * t * (3 - 2 * t) # smoothstep
            
            curr_target_pos = start_pos + (target_pos - start_pos) * t
            curr_target_mat = slerp(start_mat, target_mat, t)
            
            pos = data.xpos[body_id]
            mat = data.xmat[body_id].reshape(3, 3)
            
            err_pos = curr_target_pos - pos
            R_err = curr_target_mat @ mat.T
            angle = np.arccos(np.clip((np.trace(R_err) - 1) / 2, -1.0, 1.0))
            if angle > 1e-6:
                axis = np.array([R_err[2,1]-R_err[1,2], R_err[0,2]-R_err[2,0], R_err[1,0]-R_err[0,1]])
                axis = axis / np.linalg.norm(axis)
                err_ori = axis * angle
            else:
                err_ori = np.zeros(3)
                
            err = np.concatenate([err_pos, err_ori])
            
            jacp = np.zeros((3, model.nv))
            jacr = np.zeros((3, model.nv))
            mujoco.mj_jacBody(model, data, jacp, jacr, body_id)
            jac = np.vstack([jacp, jacr])[:, :7]
            
            lambda_sq = 1e-2
            J_pinv = jac.T @ np.linalg.inv(jac @ jac.T + lambda_sq * np.eye(6))
            dq = J_pinv @ err
            
            norm_dq = np.linalg.norm(dq)
            if norm_dq > 0.05:
                dq = dq / norm_dq * 0.05
                
            q_target += dq * pos_gain
            data.ctrl[:7] = q_target
            data.ctrl[7] = gripper_ctrl
            mujoco.mj_step(model, data)
            
        for _ in range(wait_steps):
            data.ctrl[:7] = q_target
            data.ctrl[7] = gripper_ctrl
            mujoco.mj_step(model, data)
            
    cube_mat = data.xmat[cube_body_id].reshape(3, 3)
    cube_yaw_raw = np.arctan2(cube_mat[1, 0], cube_mat[0, 0])
    cube_yaw = get_best_yaw(cube_yaw_raw, 0.0)
    cube_down_mat = get_down_mat(cube_yaw)
    
    box_mat = data.xmat[box_id].reshape(3, 3)
    box_yaw_raw = np.arctan2(box_mat[1, 0], box_mat[0, 0])
    box_yaw = get_best_yaw(box_yaw_raw, cube_yaw)
    box_down_mat = get_down_mat(box_yaw)

    # 1. Hover above cube
    cube_pos = data.geom_xpos[cube_geom_id].copy()
    hover_cube = cube_pos.copy()
    hover_cube[2] += 0.2
    move_to(hover_cube, cube_down_mat, 255, 600, pos_gain=0.1, wait_steps=200)
    
    # 2. Lower to cube
    cube_pos = data.geom_xpos[cube_geom_id].copy()
    grasp_cube = cube_pos.copy()
    grasp_cube[2] += 0.104
    move_to(grasp_cube, cube_down_mat, 255, 600, pos_gain=0.1, wait_steps=400)
    
    # 3. Close gripper
    move_to(grasp_cube, cube_down_mat, 0, 400, pos_gain=0.1, wait_steps=600)
    
    # 4. Lift cube
    lift_cube = grasp_cube.copy()
    lift_cube[2] += 0.35
    move_to(lift_cube, cube_down_mat, 0, 800, pos_gain=0.1, wait_steps=400)
    
    # 5. Hover above box
    hand_pos_now = data.xpos[body_id]
    cube_pos_now = data.geom_xpos[cube_geom_id]
    offset = cube_pos_now - hand_pos_now
    
    box_pos = data.xpos[box_id].copy()
    box_pos = box_pos + data.xmat[box_id].reshape(3, 3) @ np.array([goal_local[0], goal_local[1], 0.0])  # CHANGE: the only change
    target_hand_pos = box_pos.copy() - offset
    
    hover_box = target_hand_pos.copy()
    hover_box[2] = box_pos[2] + 0.35
    move_to(hover_box, box_down_mat, 0, 1000, pos_gain=0.1, wait_steps=500)
    
    # 6. Lower into box
    hand_pos_now = data.xpos[body_id]
    cube_pos_now = data.geom_xpos[cube_geom_id]
    offset = cube_pos_now - hand_pos_now
    
    target_hand_pos = box_pos.copy() - offset
    drop_box = target_hand_pos.copy()
    drop_box[2] = box_pos[2] + 0.15 
    move_to(drop_box, box_down_mat, 0, 800, pos_gain=0.1, wait_steps=500)
    
    # 7. Open gripper
    move_to(drop_box, box_down_mat, 255, 100, pos_gain=0.0, wait_steps=400)
    
    # 8. Lift away
    move_to(hover_box, box_down_mat, 255, 600, pos_gain=0.1, wait_steps=100)

if __name__ == "__main__":
    evaluate_controller(controller_fn)
