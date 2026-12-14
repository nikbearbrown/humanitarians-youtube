# LiDAR, Explained — Beat Sheet

**Slug:** `claude-liam-lidar` · **Persona:** Liam (in for Kriti) · **Voice:** Kokoro `am_onyx`

Generated from [`beat_sheet.json`](beat_sheet.json), which is the source of truth: edit the JSON, not this table. Start times add up each beat's rendered duration.

## 11 beats, 1:34 (94.1s)

| # | Act | Start | Dur | Pattern | Motion | Narration |
|---|---|---|---|---|---|---|
| B00 | cold open | 0:00 | 5.3s | ClaudeComposerAsk |  | Hello, this is Liam, in for Kriti, explaining LiDAR. |
| B01 | body — what LiDAR is | 0:05 | 8.4s | UpdFlow |  | LiDAR, short for Light Detection and Ranging, is a remote sensing technology that measures distance with laser pulses. |
| B02 | body — time of flight | 0:14 | 9.8s | TypesetMath |  | Each pulse bounces off a surface and returns. Distance is the speed of light times the round-trip time, halved, because the pulse goes there and back. |
| B03 | body — point cloud | 0:24 | 8.7s | UpdScorecard |  | As millions of pulses return, they map the shape and structure of a real space: a dense 3D snapshot called a point cloud. |
| B04 | body — pipeline | 0:32 | 6.2s | UpdPhases |  | But raw point clouds aren't immediately usable. They go through a processing pipeline. |
| B05 | body — noise and registration | 0:38 | 10.0s | UpdFlow |  | First, noise removal and registration: filter out stray and duplicate points, then align scans from different positions into one coordinate system. |
| B06 | body — segmentation | 0:48 | 10.8s | UpdHub |  | Next, segmentation and classification: algorithms read the geometry to tell surfaces apart, like floors, walls, furniture, vegetation, or equipment. |
| B07 | body — meshing | 0:59 | 10.1s | UpdFlow |  | Finally, meshing and rendering: the points become a mesh of surfaces you can visualize, measure, or export into CAD, BIM, or 3D modeling tools. |
| B08 | verdict | 1:09 | 10.9s | PiVerdict |  | LiDAR, in short: time laser pulses to measure distance, gather millions into a point cloud, then clean, label, and mesh it into a usable 3D model. |
| B09 | your turn handoff | 1:20 | 9.7s | ClaudeComposerAsk |  | Your turn: 'I have a raw LiDAR scan of a room. Walk me through cleaning it, labelling floors and walls, and turning it into a mesh, step by step.' |
| B10 | outro | 1:30 | 4.1s | ClaudeTitleOutro |  | LiDAR, Explained. At Nik Bear Brown. |
