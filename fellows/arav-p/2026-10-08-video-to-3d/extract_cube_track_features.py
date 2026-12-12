import cv2
import os
import torch
import numpy as np
import json
from sam2.build_sam import build_sam2_video_predictor
import mediapipe as mp

frame_dir = "runs/phase3/frames_sam2_exact"
# Note: frames are already extracted and trimmed to 66 frames.
num_frames = len([f for f in os.listdir(frame_dir) if f.endswith(".jpg")])
print(f"Found {num_frames} frames.")

# 1. SAM 2 Cube Tracking
print("Running SAM 2 Cube Tracking...")
device = "mps" if torch.backends.mps.is_available() else "cpu"
predictor = build_sam2_video_predictor(
    "sam2_hiera_t.yaml", 
    "runs/phase3/checkpoints/sam2_hiera_tiny.pt", 
    device=device
)
inference_state = predictor.init_state(video_path=frame_dir)

cube_box = np.array([330, 450, 490, 640], dtype=np.float32)
predictor.add_new_points_or_box(
    inference_state=inference_state, frame_idx=0, obj_id=1, box=cube_box
)

cube_masks = [None] * num_frames
orig_W, orig_H = 1080, 1920

for out_frame_idx, out_obj_ids, out_mask_logits in predictor.propagate_in_video(inference_state):
    c_mask_logits = out_mask_logits[0, 0].cpu().numpy()
    if c_mask_logits.shape != (orig_H, orig_W):
        c_mask_logits = cv2.resize(c_mask_logits, (orig_W, orig_H), interpolation=cv2.INTER_LINEAR)
    cube_masks[out_frame_idx] = c_mask_logits > 0.0

print("Extracting metrics...")
cube_track = []
cxs = []
cys = []

fps = 60.0

# 2. Hand tracking + Feature extraction
mp_hands = mp.solutions.hands
pad_left = 300
pad_right = 300

with mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=2,
    model_complexity=1,
    min_detection_confidence=0.1,
    min_tracking_confidence=0.1
) as hands:
    for i in range(num_frames):
        frame = cv2.imread(os.path.join(frame_dir, f"{i:05d}.jpg"))
        
        c_mask = cube_masks[i]
        cx, cy, cw, ch = None, None, None, None
        area = None
        angle = None
        
        if c_mask is not None and np.any(c_mask):
            c_contours, _ = cv2.findContours(c_mask.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
            ys, xs = np.where(c_mask)
            cx, cy = int(np.mean(xs)), int(np.mean(ys))
            cw = int(np.max(xs) - np.min(xs))
            ch = int(np.max(ys) - np.min(ys))
            area = int(np.sum(c_mask))
            
            # Find largest contour to get minAreaRect
            if len(c_contours) > 0:
                largest_c = max(c_contours, key=cv2.contourArea)
                rect = cv2.minAreaRect(largest_c)
                # minAreaRect returns (center(x, y), (width, height), angle of rotation)
                angle = rect[2]
            else:
                angle = 0.0

            cxs.append(cx)
            cys.append(cy)
        else:
            cxs.append(cxs[-1] if len(cxs) > 0 else 0)
            cys.append(cys[-1] if len(cys) > 0 else 0)
            
        padded_frame = cv2.copyMakeBorder(frame, 0, 0, pad_left, pad_right, cv2.BORDER_CONSTANT, value=[0, 0, 0])
        padded_H, padded_W = padded_frame.shape[:2]
        
        img_rgb = cv2.cvtColor(padded_frame, cv2.COLOR_BGR2RGB)
        res = hands.process(img_rgb)
        
        hx, hy = None, None
        if res.multi_hand_landmarks:
            best_hand_idx = -1
            best_dist = float('inf')
            target_x = cx if cx is not None else 410
            target_y = cy if cy is not None else 545
            for idx, hand_landmarks in enumerate(res.multi_hand_landmarks):
                lm = hand_landmarks.landmark[0]
                px_orig = int(lm.x * padded_W) - pad_left
                py_orig = int(lm.y * padded_H)
                dist = (px_orig - target_x)**2 + (py_orig - target_y)**2
                if dist < best_dist:
                    best_dist = dist
                    best_hand_idx = idx

            if best_hand_idx != -1 and best_dist < 1500**2:
                lm = res.multi_hand_landmarks[best_hand_idx].landmark[0]
                hx = int(lm.x * padded_W) - pad_left
                hy = int(lm.y * padded_H)

        cube_track.append({
            "frame": i, 
            "time_sec": i/fps,
            "cx": cx, "cy": cy, 
            "cw": cw, "ch": ch,
            "area": area,
            "angle": angle,
            "hx": hx, "hy": hy
        })

# Detect Grasp and Release
grasp_frame = 0
start_pos = (cxs[0], cys[0])
for i in range(num_frames):
    dist = np.sqrt((cxs[i] - start_pos[0])**2 + (cys[i] - start_pos[1])**2)
    if dist > 10.0:
        grasp_frame = i
        break

release_frame = num_frames - 1
end_pos = (cxs[-1], cys[-1])
for i in range(num_frames - 1, -1, -1):
    dist = np.sqrt((cxs[i] - end_pos[0])**2 + (cys[i] - end_pos[1])**2)
    if dist > 10.0:
        release_frame = i + 1
        break

if release_frame >= num_frames:
    release_frame = num_frames - 1

for track in cube_track:
    if track["frame"] == grasp_frame:
        track["event"] = "grasp"
    elif track["frame"] == release_frame:
        track["event"] = "release"
    else:
        track["event"] = None

with open("runs/phase3/cube_track.json", "w") as f:
    json.dump(cube_track, f, indent=2)
print("Saved runs/phase3/cube_track.json")
