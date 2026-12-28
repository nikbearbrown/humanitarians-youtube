# Frictional Log — kuberay

## 2026-12-06 — Build Explainer Video on KubeRay in 16:9 format

Drafted by Claude Code from the video build folder (`claude-liam-kuberay`) and reviewed by me.

- **Work and expectation:** In the scenario, I turn the KubeRay slides and the Anyscale blog into a 12-beat explainer (voiced by Kokoro `am_onyx` as Liam in for Kriti), expecting it to explain why Ray needs an operator on Kubernetes and which resource fits which job, in under two minutes.
- **What I try:**
  - Show the gap: Ray schedules tasks and actors, Kubernetes schedules pods, and teams hand-write the glue between them.
  - Place KubeRay as the operator in between, and walk through RayCluster, RayJob and RayService.
  - Explain the operator pattern (watch, reconcile, create pods) and autoscaling of worker pods.
- **Where it resists, and what I do next:**
  - *Too many labels:* in frame review, B02's four "glue" chips overflowed, so they were cut to "Deployments" and "scripts" under the subject "setup"; B06's chips were relabelled "head pod" and "+2 GPU".
  - *A fourth resource left out:* the blog also lists RayCronJob, but the slides describe three custom resources, so the video covers RayCluster, RayJob and RayService only.
  - *Choosing what to cover:* only slides 4–15 of the 46-slide deck were used.
- **AI and other contributions:** Claude Code compiled the 12-beat sheet, built the Remotion scenes, traced every claim to the slides or the blog in `FACTCHECK.md`, and ran the Gate T / Gate V checks on the 4K master (0 blockers, 0 major issues). Audio voiced via Kokoro `am_onyx` (Liam in for Kriti). Human fellow chose the sources and approved the narration with pauses kept.
- **What I understand:** KubeRay lets each side keep its own model: scientists think in Ray and engineers think in Kubernetes. For Carry the Couch, a RayJob-style lifecycle and autoscaling worker pods match a service that runs whole simulation jobs and should cost nothing when idle.
- **Evidence:** [beat_sheet.json](beat_sheet.json)
