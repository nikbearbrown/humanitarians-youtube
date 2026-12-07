# Frictional Log — lidar

## 2026-11-22 — Build Explainer Video on LiDAR in 16:9 and 9:16 format

Drafted by Claude Code from the video build folder (`claude-liam-lidar`) and reviewed by me.

- **Work and expectation:** In the scenario, I turn my LiDAR text into an explainer (16:9 and 9:16, voiced by Kokoro `am_onyx` as Liam in for Kriti), expecting it to explain how LiDAR measures distance and how raw scans become usable 3D models, in about a minute and a half.
- **What I try:**
  - Explain time of flight: distance is the speed of light times the round-trip time, halved.
  - Show how millions of returns form a point cloud.
  - Walk through the processing pipeline: noise removal and registration, segmentation and classification, then meshing and rendering.
- **Where it resists, and what I do next:**
  - *The overview beat:* the draft opened with a hesitant-writer overview beat. I removed it, so the video has 11 beats instead of 12.
  - *The time-of-flight formula:* in the first compile the stacked fraction typeset too small and its second row arrived late, so the visual check failed. It was changed to an inline $d = c\,t/2$, with the second row at 4.3 s.
- **AI and other contributions:** Claude Code compiled the 11-beat sheet, built the Remotion scenes, checked the time-of-flight claim against Think Autonomous, "How LiDAR Detection Works", verified the arithmetic (100 m → about 667 ns) in `FACTCHECK.md`, and ran the Gate T / Gate V checks on the 4K master (0 blockers, 0 major issues). Audio voiced via Kokoro `am_onyx` (Liam in for Kriti). Human fellow wrote the LiDAR text and approved the narration with the overview beat removed.
- **What I understand:** LiDAR measures distance by timing a light pulse there and back, and a real scanner then needs a full pipeline before its point cloud is useful. The lidar added to Carry the Couch in v15 uses the same distance-along-a-ray idea, but as 16 simulated 2D rays, so it needs none of that pipeline.
- **Evidence:** [beat_sheet.json](beat_sheet.json)
