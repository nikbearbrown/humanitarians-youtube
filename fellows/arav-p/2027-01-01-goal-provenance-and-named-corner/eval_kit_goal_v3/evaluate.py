# ============================================================================
# IMAGE -> BOX-FRAME MAPPING (goal = TOP-LEFT quadrant)  -- READ FIRST
# Top-down camera: image x grows RIGHT, image y grows DOWN (pixel convention).
# Evidence available:
#  * week01/NOTES.md: cube rests at image offset ~(-96,-97) px from the box
#    floor centre, i.e. LEFT (-x_img) and UP (-y_img) = the top-left corner.
#  * eval_kit/ (checked: grep for camera/image/pixel finds nothing) defines NO
#    camera and NO image axes. The box frame is just the body frame of "box"
#    (random yaw in sample_env). So the existing kit gives NO evidence for how
#    image axes map onto box-frame x/y.
# Therefore the mapping is AMBIGUOUS. It is NOT derived; it is an ASSUMPTION:
#    robot-eye top-down view, robot base at image bottom, looking forward:
#       image UP    = +x_box  (forward / away from robot)
#       image LEFT  = +y_box  (MuJoCo right-handed, z up: +y is left of +x)
#    => TOP-LEFT quadrant = (local x > 0, local y > 0), i.e. signs (+1,+1).
# The alternative (image right = +y, as with a flipped/mirrored camera) would
# give (+1,-1). Change TOP_LEFT_SIGNS below if the camera mapping is confirmed
# otherwise; everything else follows from it. Note box yaw is random per seed,
# so "top-left" is defined in the BOX frame, not in the world/image frame.
# ============================================================================
# ============================================================================
# eval_kit_goal_v2 (Week 8). Derived from eval_kit_goal/ (v1, untouched).
# eval_kit_goal_v3 (Week 9) = v2 with ONLY success() changed: all 4 footprint corners of the cube in the target quadrant.
# Changes vs v1 ONLY:
#  1. Box yaw limited to +-YAW_LIMIT_DEG (single constant) in sample_env.
#  2. Target quadrant = the box inner corner that appears TOP-LEFT in the
#     Week 7 overhead camera "video_view" (scene.xml). The camera is placed by
#     place_video_camera(): 0.45 m above the box centre, looking straight down,
#     image UP = world (1,0,0) (away from the robot), image RIGHT = world (0,-1,0).
#     target_signs() projects the 4 inner corners (+-0.06,+-0.06) through that
#     MuJoCo camera (pinhole, fovy) and picks the one left of and above the
#     image centre. No yaw formula is used.
# Everything else (physics, labels, priority order) is unchanged from v1.
# ============================================================================
YAW_LIMIT_DEG = 30.0
CAM_HEIGHT = 0.45
CAM_UP_WORLD = (1.0, 0.0, 0.0)

import mujoco
import numpy as np
from pathlib import Path
from scipy.spatial.transform import Rotation as R

PHYSICS_PARAMS = {
    'friction': [2.0, 0.05, 0.0001],
    'solimp': [0.95, 0.99, 0.001, 0.5, 2],
    'solref': [0.01, 1.0],
    'timestep': 0.002
}

def get_tilt(cube_mat, box_mat):
    rel_mat = box_mat.T @ cube_mat
    z_dots = np.abs(rel_mat[2, :])
    tilt_rad = np.arccos(np.clip(np.max(z_dots), -1.0, 1.0))
    return np.degrees(tilt_rad)

def in_box_xy(local_pos):
    return abs(local_pos[0]) < 0.06 and abs(local_pos[1]) < 0.06

def place_video_camera(model, data):
    cid = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_CAMERA, "video_view")
    bid = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_BODY, "box")
    u = np.array(CAM_UP_WORLD); z = np.array([0, 0, 1.0]); r = np.cross(u, z)
    model.cam_pos[cid] = data.xpos[bid] + np.array([0, 0, CAM_HEIGHT])
    q = np.zeros(4); mujoco.mju_mat2Quat(q, np.column_stack([r, u, z]).flatten()); model.cam_quat[cid] = q
    mujoco.mj_kinematics(model, data); mujoco.mj_camlight(model, data)
    return cid

def project(model, data, cid, pw, W=720, H=720):
    """Pinhole projection of world point pw into camera cid -> pixel (x right, y down)."""
    cp = data.cam_xpos[cid]; cm = data.cam_xmat[cid].reshape(3, 3)
    pc = cm.T @ (pw - cp)                      # camera frame: x right, y up, looking along -z
    f = 0.5 * H / np.tan(np.radians(model.cam_fovy[cid]) / 2)
    return np.array([W / 2 + f * pc[0] / -pc[2], H / 2 - f * pc[1] / -pc[2]])

def target_signs(model, data):
    """Box-frame (sign_x, sign_y) of the inner corner that is top-left in video_view."""
    cid = place_video_camera(model, data)
    bid = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_BODY, "box")
    bp = data.xpos[bid]; bm = data.xmat[bid].reshape(3, 3)
    hits = []
    for sx in (1, -1):
        for sy in (1, -1):
            px = project(model, data, cid, bp + bm @ np.array([0.06 * sx, 0.06 * sy, 0.01]))
            if px[0] < 360 and px[1] < 360: hits.append((sx, sy))
    assert len(hits) == 1, hits
    return hits[0]

def in_top_left_quadrant(local_pos, signs):
    return (in_box_xy(local_pos)
            and signs[0] * local_pos[0] > 0
            and signs[1] * local_pos[1] > 0)

def success(model, data):
    box_id = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_BODY, "box")
    box_pos = data.xpos[box_id]
    box_mat = data.xmat[box_id].reshape(3, 3)
    
    cube_geom_id = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_GEOM, "cube0_geom")
    pos = data.geom_xpos[cube_geom_id]
    
    cube_body_id = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_BODY, "cube0")
    cube_mat = data.xmat[cube_body_id].reshape(3, 3)
    
    jnt_id = model.body_jntadr[cube_body_id]
    dof_adr = model.jnt_dofadr[jnt_id]
    vel = data.qvel[dof_adr:dof_adr+3]
    
    rel_pos = pos - box_pos
    local_pos = box_mat.T @ rel_pos
    
    # v3 (Week 9): all four corners of the cube's footprint must be inside the target quadrant.
    # Half-size from the cube geom in the model; footprint orientation from the cube's rotation in the box frame.
    signs = target_signs(model, data)
    half = model.geom_size[cube_geom_id][:2]
    rel_rot = box_mat.T @ cube_mat
    corners = [local_pos + rel_rot @ np.array([cx * half[0], cy * half[1], 0.0]) for cx in (1, -1) for cy in (1, -1)]
    in_quadrant = all(in_top_left_quadrant(c, signs) for c in corners)
    target_z = 0.02875
    good_z = abs(local_pos[2] - target_z) <= 0.005
    tilt = get_tilt(cube_mat, box_mat)
    good_tilt = tilt < 10.0
    at_rest = (np.linalg.norm(vel) < 0.05)
    
    return in_quadrant and good_z and good_tilt and at_rest

def sample_env(seed, model, data):
    rng = np.random.RandomState(seed)
    
    table_id = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_GEOM, "table")
    table_pos = model.geom_pos[table_id]
    table_size = model.geom_size[table_id]
    
    while True:
        box_x = rng.uniform(0.3, 0.7)
        box_y = rng.uniform(-0.2, 0.2)
        box_yaw = rng.uniform(-np.radians(YAW_LIMIT_DEG), np.radians(YAW_LIMIT_DEG))
        
        if np.sqrt(box_x**2 + box_y**2) < 0.3:
            continue
            
        box_id = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_BODY, "box")
        model.body_pos[box_id] = [box_x, box_y, 0]
        model.body_quat[box_id] = [np.cos(box_yaw/2), 0, 0, np.sin(box_yaw/2)]
        
        placed = False
        for _ in range(100):
            cx = rng.uniform(0.25, 0.75)
            cy = rng.uniform(-0.25, 0.25)
            
            dist_to_box = np.sqrt((cx - box_x)**2 + (cy - box_y)**2)
            if dist_to_box < 0.15: 
                continue
                
            dist_to_base = np.sqrt(cx**2 + cy**2)
            if dist_to_base < 0.2:
                continue
                
            cube_id = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_BODY, "cube0")
            j_id = model.body_jntadr[cube_id]
            idx = model.jnt_qposadr[j_id]
            
            data.qpos[idx:idx+2] = [cx, cy]
            data.qpos[idx+2] = 0.01875
            yaw = rng.uniform(-np.pi, np.pi)
            data.qpos[idx+3:idx+7] = [np.cos(yaw/2), 0, 0, np.sin(yaw/2)]
            placed = True
            break
            
        if placed:
            break
            
    data.qpos[:7] = model.key("home_scene").qpos[:7]

def evaluate_controller(controller_fn):
    model = mujoco.MjModel.from_xml_path(str(Path(__file__).parent / "scene.xml"))
    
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
        "Wrong quadrant": 0,
        "Perched or tilted": 0,
        "Inside but not at rest": 0,
        "Box moved": 0,
        "Crash": 0
    }
    
    for seed in range(50):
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
                            if c_pos_local[2] > 0.035:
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
        
        is_success = success(model, data) and not box_moved and not crashed
        
        cube_geom_id = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_GEOM, "cube0_geom")
        pos = data.geom_xpos[cube_geom_id]
        box_mat = data.xmat[box_id].reshape(3, 3)
        local_pos = box_mat.T @ (pos - final_box_pos)
        pos_str = f"[{local_pos[0]:.3f}, {local_pos[1]:.3f}, {local_pos[2]:.3f}]"
        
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
            else:
                cube_body_id = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_BODY, "cube0")
                cube_mat = data.xmat[cube_body_id].reshape(3, 3)
                in_bounds_xy = in_box_xy(local_pos)
                target_z = 0.02875
                good_z = abs(local_pos[2] - target_z) <= 0.005
                tilt = get_tilt(cube_mat, box_mat)
                good_tilt = tilt < 10.0
                
                if not in_bounds_xy:
                    fail_type = "Landed outside box"
                    failure_counts["Landed outside box"] += 1
                elif good_z and good_tilt and not in_top_left_quadrant(local_pos, target_signs(model, data)) and np.linalg.norm(data.qvel[model.jnt_dofadr[model.body_jntadr[cube_body_id]]:][:3]) < 0.05:
                    fail_type = "Wrong quadrant"
                    failure_counts["Wrong quadrant"] += 1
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

