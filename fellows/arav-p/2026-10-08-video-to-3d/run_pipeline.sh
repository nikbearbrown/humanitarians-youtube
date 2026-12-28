#!/bin/bash
set -e
echo "--- Starting Phase 3 Pipeline ---"
echo "1. Trimming and 2D Tracking (SAM2 + MediaPipe)"
/opt/anaconda3/envs/franka/bin/python runs/phase3/extract_cube_track_features.py
echo "2. 3D Trajectory Computation & Plotting (Rotation-Invariant Geometric Projection)"
/opt/anaconda3/envs/franka/bin/python runs/phase3/compute_3d_geometric_v2.py
echo "--- Phase 3 Pipeline Complete ---"
