# Week 2: flat trajectory

## Question
Was `trajectory_3d.json` built from a bad track?

## What was done
- Traced scripts, timestamps and contents; overlaid the trajectory on frames; compared with the Week 1 track.

## Finding
Source track can't be determined; not from `cube_track_final2.json`. The file is flat: 0.89 cm peak displacement, z = 0 everywhere, so warped 17/50 came from a hard-coded arc, not the video. Status: Valid.

## Files
- `NOTES.md`: full notes
- `overlay.py`: overlay script
- `overlay_*.jpg`: start, mid-carry and rest overlays (local only, gitignored: they are frames of the source clip)
- `plot_compare.py`: path comparison
- `compare2.py`: best-window alignment
- `path_compare.png`: both paths in cm

Archival copy: scripts use the paths of the workspace they ran in and are not expected to run from this folder. Runnable versions: `../controllers/` and `../pipeline/`.
