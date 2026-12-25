import mujoco
import mujoco.viewer
import time
import numpy as np

def success(data, model):
    cube_body_id = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_BODY, "cube")
    box_b_body_id = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_BODY, "box_b")
    
    cube_pos = data.xpos[cube_body_id]
    box_b_pos = data.xpos[box_b_body_id]
    
    dx = abs(cube_pos[0] - box_b_pos[0])
    dy = abs(cube_pos[1] - box_b_pos[1])
    dz = cube_pos[2] - box_b_pos[2]
    
    cube_vel = data.cvel[cube_body_id]
    speed = np.linalg.norm(cube_vel)
    
    is_inside = (dx < 0.08) and (dy < 0.08) and (0 < dz < 0.1)
    is_at_rest = speed < 0.01
    
    print(f"Cube pos: {cube_pos}, Box B pos: {box_b_pos}, speed: {speed}")
    return is_inside and is_at_rest

if __name__ == "__main__":
    model = mujoco.MjModel.from_xml_path('runs/phase1/scene.xml')
    data = mujoco.MjData(model)

    # Let the cube drop and settle
    for _ in range(200):
        mujoco.mj_step(model, data)
        
    print("Success:", success(data, model))

    print("Launching viewer... (Close the window to exit)")
    with mujoco.viewer.launch_passive(model, data) as viewer:
        while viewer.is_running():
            mujoco.mj_step(model, data)
            viewer.sync()
            time.sleep(model.opt.timestep)
