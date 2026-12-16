# Frictional Log — ray-autoscaler

## 2026-12-13 — Build Explainer Video on the Ray Autoscaler in 16:9 format

Drafted by Claude Code from the video build folder (`claude-liam-ray-autoscaler`) and reviewed by me (Kriti). 

- **Work and expectation:** In the scenario, I turn the Anyscale blog on autoscaling into a short explainer (voiced by Kokoro `am_onyx` as Liam in for Kriti), expecting it to explain what a Ray cluster is, how the autoscaler changes its size, and what a user has to set.
- **What I try:**
  - Open with the blog's result: 4 minutes on a cluster against an estimated 12 to 18 hours in a single process.
  - Show the head node and workers, then when the autoscaler adds workers and when it shuts them down.
  - Cover the three limits, the cluster lifecycle and the three ways to monitor it.
- **Where it resists, and what I do next:**
  - *Too much in the first draft:* the 12-beat draft also covered the experiment's details and KubeRay. I cut both beats, which left 10, and reworded the title and the opening line.
  - *An estimate next to a measurement:* the 4 minutes was measured, but the 12 to 18 hours is the blog's projection, so the narration says "estimated". The "18 hours" typed on screen is the upper end of that range.
  - *An older source:* the blog is from 2021 and describes clusters launched on cloud machines, not KubeRay, so the video makes no claim about Kubernetes.
- **AI and other contributions:** Claude Code compiled the beat sheet, built the Remotion scenes, traced every claim to the blog in `FACTCHECK.md`, and ran the Gate T / Gate V checks (0 blockers, 0 major issues). Audio voiced via Kokoro `am_onyx` (Liam in for Kriti). Human fellow chose the source and the topics, cut the two beats, reworded the title and opening line, and approved the narration.
- **What I understand:** the autoscaler decides when to add or remove workers, but the user decides how far it can go: the minimum sets how much is always ready, the maximum caps the cost, and the idle timeout sets how long unused workers are kept. For Carry the Couch, these are the limits to choose when the service moves to Kubernetes.
- **Evidence:** [beat_sheet.json](beat_sheet.json)
