import json
import numpy as np
import matplotlib.pyplot as plt
from scipy.ndimage import gaussian_filter1d
import cv2

with open("runs/phase3/cube_track.json", "r") as f:
    track_data = json.load(f)

# At frame 0, the cube's true side length in physical space is 0.0375m (3.75 cm).
# We use the square root of the mask area as a rotation-invariant measure of side length in pixels.
area0 = track_data[0]["area"]
s0 = np.sqrt(area0)
pixels_per_m = s0 / 0.0375
m_per_pixel = 1.0 / pixels_per_m

Z0 = 0.434  # Initial distance to table from camera (m)
cx0 = track_data[0]["cx"]
cy0 = track_data[0]["cy"]

frames = [t["frame"] for t in track_data]
times = [t["time_sec"] for t in track_data]
events = [t["event"] for t in track_data]
areas = np.array([t["area"] for t in track_data], dtype=float)
angles = np.array([t["angle"] for t in track_data], dtype=float)

cxs = np.array([t["cx"] if t["cx"] is not None else cx0 for t in track_data], dtype=float)
cys = np.array([t["cy"] if t["cy"] is not None else cy0 for t in track_data], dtype=float)
hxs_raw = np.array([t["hx"] for t in track_data], dtype=float)
hys_raw = np.array([t["hy"] for t in track_data], dtype=float)

# Rotation-invariant scale: side length = sqrt(area)
# height = Z0 * (1 - s0 / s_t)
side_lengths = np.sqrt(areas)
side_lengths_smooth = gaussian_filter1d(side_lengths, sigma=2.0)

c_zs = Z0 * (1.0 - s0 / side_lengths_smooth)

# Force height to 0 at frame 0 and release frame (which is approx frame 65)
c_zs[0] = 0.0
c_zs[-1] = 0.0
c_zs = np.clip(c_zs, 0.0, None)

c_xs = (cxs - cx0) * m_per_pixel
c_ys = (cys - cy0) * m_per_pixel

# Process Hand Tracking (Drop outliers jumping > 5 cm)
h_xs, h_ys, h_zs = [], [], []
last_valid_hx, last_valid_hy = None, None
last_valid_frame_idx = -1
outlier_threshold_m = 0.05

for i in range(len(frames)):
    if np.isnan(hxs_raw[i]):
        h_xs.append(None)
        h_ys.append(None)
        h_zs.append(None)
        continue
        
    hx_m = (hxs_raw[i] - cx0) * m_per_pixel
    hy_m = (hys_raw[i] - cy0) * m_per_pixel
    hz_m = c_zs[i] + 0.05 
    
    if last_valid_hx is not None:
        frames_elapsed = i - last_valid_frame_idx
        jump = np.sqrt((hx_m - last_valid_hx)**2 + (hy_m - last_valid_hy)**2)
        if jump > outlier_threshold_m * frames_elapsed:
            hx_m, hy_m, hz_m = None, None, None
        else:
            last_valid_hx, last_valid_hy = hx_m, hy_m
            last_valid_frame_idx = i
    else:
        last_valid_hx, last_valid_hy = hx_m, hy_m
        last_valid_frame_idx = i

    h_xs.append(hx_m)
    h_ys.append(hy_m)
    h_zs.append(hz_m)

# Build JSON output (marking wrist data as unreliable)
traj_3d = []
for i in range(len(frames)):
    traj_3d.append({
        "frame": frames[i],
        "time_sec": times[i],
        "event": events[i],
        "cube": [float(c_xs[i]), float(c_ys[i]), float(c_zs[i])],
        "hand_unreliable": [float(h_xs[i]), float(h_ys[i]), float(h_zs[i])] if h_xs[i] is not None else None,
        "cube_in_plane_angle": float(angles[i])
    })

with open("runs/phase3/trajectory_3d.json", "w") as f:
    json.dump(traj_3d, f, indent=2)

# Metrics
total_displacement_m = np.sqrt((c_xs[-1] - c_xs[0])**2 + (c_ys[-1] - c_ys[0])**2)
max_lift_m = np.max(c_zs)

print(f"Total Displacement: {total_displacement_m*100:.2f} cm")
print(f"Max Lift Height (Rotation-Invariant): {max_lift_m*100:.2f} cm")

# Plot 3D trajectory
fig = plt.figure(figsize=(10, 8))
ax = fig.add_subplot(111, projection='3d')

h_plot_xs = [h for h in h_xs if h is not None]
h_plot_ys = [h for h in h_ys if h is not None]
h_plot_zs = [h for h in h_zs if h is not None]

ax.plot(c_xs, c_ys, c_zs, label="Cube", color="blue", linewidth=2)
if len(h_plot_xs) > 0:
    ax.plot(h_plot_xs, h_plot_ys, h_plot_zs, label="Hand (Wrist, Unreliable)", color="red", linewidth=2, alpha=0.5)

grasp_c = next((t["cube"] for t in traj_3d if t["event"] == "grasp"), None)
release_c = next((t["cube"] for t in traj_3d if t["event"] == "release"), None)

if grasp_c:
    ax.scatter(*grasp_c, color="green", s=100, label="Grasp", zorder=5)
if release_c:
    ax.scatter(*release_c, color="magenta", s=100, label="Release", zorder=5)

ax.invert_yaxis()
ax.set_xlabel("X (m) [World]")
ax.set_ylabel("Y (m) [World]")
ax.set_zlabel("Z (m) [Height off table]")
ax.set_title("3D Trajectory of Pick-and-Place (Rotation-Invariant Geometric Projection)")
ax.legend()
plt.savefig("runs/phase3/trajectory_3d_plot.png")
print("Saved runs/phase3/trajectory_3d_plot.png")

# Also plot the angle just to visualize the rotation artifact the user mentioned
plt.figure(figsize=(10, 4))
plt.plot(frames, angles, label="In-plane Angle")
plt.title("Cube Rotation Angle Over Time")
plt.xlabel("Frame")
plt.ylabel("Angle (degrees)")
plt.grid()
plt.savefig("runs/phase3/rotation_plot.png")
print("Saved runs/phase3/rotation_plot.png")

