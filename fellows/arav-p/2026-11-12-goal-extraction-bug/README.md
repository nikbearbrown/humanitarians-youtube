# Week 1: goal extraction bug

## Question
Why is the video-derived goal offset (-3.61 / -2.59 cm from the box centre) physically impossible?

## What was done
- Re-tracked cube and box floor with SAM 2 over all 80 frames, both prompted on frame 0.
- Overlaid tracks on frames and compared offsets.

## Finding
The old cube track followed bare table, not the cube; the goal code used frame 44, which is not the release. Cube at rest: -2.17 / -2.20 cm (top-left corner). Status: Valid.

## Files
- `NOTES.md`: full notes
- `retrack.py`: SAM 2 re-track
- `tracks.json`: per-frame cube and box tracks (used by Week 3)
- `analyze.py`: plots and offsets
- `track_plot.png`: tracks over time
- `frame_*.jpg`: overlay frames (local only, gitignored: they are frames of the source clip)
- `retrack.log`: run log

Archival copy: scripts use the paths of the workspace they ran in and are not expected to run from this folder. Runnable versions: `../controllers/` and `../pipeline/`.
