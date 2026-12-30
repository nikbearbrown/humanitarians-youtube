"""kit-v2 shared goal grounding. Turns the phrase "top-left" into a box-frame corner by projecting the
box's inner corners into the camera-mapping overhead camera. Uses ONLY the box pose (data.xpos/xmat of body "box").
It does NOT import or read the kit's target (no evaluate.target_signs / TOP_LEFT_SIGNS).
Camera (camera-mapping convention, unsnapped): 0.45 m above box centre, looking straight down (-z),
image up = world (1,0,0) (away from robot), image right = up x z = world (0,-1,0), fovy 45, 720x720."""
import numpy as np, mujoco
UP = np.array([1.0, 0, 0]); Z = np.array([0, 0, 1.0]); RIGHT = np.cross(UP, Z); FOVY = 45.0; W = H = 720; CAM_H = 0.45
WORDS = {"top-left": (-1, -1), "top-right": (1, -1), "bottom-left": (-1, 1), "bottom-right": (1, 1)}  # (pixel x side, pixel y side)

def project(pw, box_pos):
    cam = box_pos + np.array([0, 0, CAM_H]); Rc = np.column_stack([RIGHT, UP, Z]); pc = Rc.T @ (pw - cam)
    f = 0.5 * H / np.tan(np.radians(FOVY) / 2)
    return np.array([W / 2 + f * pc[0] / -pc[2], H / 2 - f * pc[1] / -pc[2]])

def corner_for(phrase, model, data, half=0.06):
    """Return (sign_x, sign_y) in the box frame of the inner corner that appears at `phrase` in the camera."""
    want = WORDS[phrase]
    b = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_BODY, "box"); bp = data.xpos[b].copy(); bm = data.xmat[b].reshape(3, 3)
    hits = []
    for sx in (1, -1):
        for sy in (1, -1):
            px = project(bp + bm @ np.array([half * sx, half * sy, 0.01]), bp)
            side = (1 if px[0] > W / 2 else -1, 1 if px[1] > H / 2 else -1)
            if side == want: hits.append((sx, sy))
    assert len(hits) == 1, hits
    return hits[0]

def target_local(phrase, model, data):
    sx, sy = corner_for(phrase, model, data); return (0.03 * sx, 0.03 * sy)   # quadrant centre toward that corner
