# Explainer — LiDAR: From Laser Pulses to Point Clouds and 3D Models

- **Week:** 16–22 Nov 2026
- **Type:** Topic explainer
- **Explainer video:** https://drive.google.com/file/d/1NR7L5QbYsRzXLepbWO5cZZJUwRZBw8Qj/view?usp=sharing
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)
- **Beat sheet:** [beatsheet.md](beatsheet.md) · [beat_sheet.json](beat_sheet.json) · **Narration:** [script.md](script.md)

## What it covers

An 11-beat teardown (about 1.5 minutes, 16:9 and 9:16) of **LiDAR** (Light Detection and Ranging), a remote sensing technology that measures distance with laser pulses.

The explainer walks through:
1. **Time of flight:** each pulse bounces off a surface and returns; the distance is the speed of light times the round-trip time, halved, because the pulse goes there and back:
$$d = \frac{c\,t}{2}$$
   For example, a surface 100 m away returns a pulse after about 667 ns.
2. **Point clouds:** millions of returns map the shape and structure of a space into a dense 3D snapshot.
3. **The processing pipeline**, because raw point clouds are not immediately usable:
   - **Noise removal and registration:** filter stray and duplicate points, then align scans from different positions into one coordinate system.
   - **Segmentation and classification:** read the geometry to tell surfaces apart, such as floors, walls, furniture, vegetation or equipment.
   - **Meshing and rendering:** turn the points into a mesh of surfaces to visualize, measure, or export into CAD, BIM or 3D modeling tools.

**Link to Carry the Couch:** in week 9, agents could not see walls, so v15 added a simulated 16-ray lidar to each agent (2 m range, walls and arena edge, body frame, scaled 0–1), plus a 16-ray couch lidar for the critic. The project's lidar is a 2D ray cast in simulation: it uses the same idea of measuring distance along fixed directions, without the point-cloud pipeline a real 3D scanner needs.

Produced through human research direction and AI-assisted Remotion video generation voiced by Kokoro `am_onyx` (Liam in for Kriti).

## Evidence — Open Directly

- [Adapted beat sheet (11 beats)](beat_sheet.json).
- [Frictional log](FRICTIONAL.md).
- [Explainer video](https://drive.google.com/file/d/1NR7L5QbYsRzXLepbWO5cZZJUwRZBw8Qj/view?usp=sharing).
- [Progress video](https://drive.google.com/file/d/153DFBa0opg4A3iyYtCrch4RI_MiWkfxR/view?usp=sharing).

## Attribution and Contribution

Work by Kriti S.: LiDAR text structured into an 11-beat teardown (`claude-liam-lidar`), narration reviewed and approved with the hesitant-writer overview beat removed, voiced via Kokoro `am_onyx` (Liam in for Kriti). Research and review by Kriti S.: the LiDAR text on time of flight, point clouds and the processing pipeline. AI assistance: Claude Code built the beat sheet and Remotion scenes, checked the time-of-flight claim against Think Autonomous, "How LiDAR Detection Works", verified the arithmetic, and ran the Gate T / Gate V checks.
