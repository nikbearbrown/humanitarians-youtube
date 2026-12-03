# LiDAR, Explained — script (narration as rendered)

Voice: Kokoro `am_onyx` · Persona: Liam (in for Kriti)

Narration copied word for word from `narration_text` in [`beat_sheet.json`](beat_sheet.json).

### B00 · cold open
> Hello, this is Liam, in for Kriti, explaining LiDAR.

### B01 · body — what LiDAR is
> LiDAR, short for Light Detection and Ranging, is a remote sensing technology that measures distance with laser pulses.

### B02 · body — time of flight
> Each pulse bounces off a surface and returns. Distance is the speed of light times the round-trip time, halved, because the pulse goes there and back.

### B03 · body — point cloud
> As millions of pulses return, they map the shape and structure of a real space: a dense 3D snapshot called a point cloud.

### B04 · body — pipeline
> But raw point clouds aren't immediately usable. They go through a processing pipeline.

### B05 · body — noise and registration
> First, noise removal and registration: filter out stray and duplicate points, then align scans from different positions into one coordinate system.

### B06 · body — segmentation
> Next, segmentation and classification: algorithms read the geometry to tell surfaces apart, like floors, walls, furniture, vegetation, or equipment.

### B07 · body — meshing
> Finally, meshing and rendering: the points become a mesh of surfaces you can visualize, measure, or export into CAD, BIM, or 3D modeling tools.

### B08 · verdict
> LiDAR, in short: time laser pulses to measure distance, gather millions into a point cloud, then clean, label, and mesh it into a usable 3D model.

### B09 · your turn handoff
> Your turn: 'I have a raw LiDAR scan of a room. Walk me through cleaning it, labelling floors and walls, and turning it into a mesh, step by step.'

### B10 · outro
> LiDAR, Explained. At Nik Bear Brown.
