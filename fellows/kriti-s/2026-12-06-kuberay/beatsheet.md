# KubeRay, Explained — Beat Sheet

**Slug:** `claude-liam-kuberay` · **Persona:** Liam (in for Kriti) · **Voice:** Kokoro `am_onyx`

Generated from [`beat_sheet.json`](beat_sheet.json), which is the source of truth: edit the JSON, not this table. Start times add up each beat's rendered duration.

## 12 beats, 1:47 (107.1s)

| # | Act | Start | Dur | Pattern | Motion | Narration |
|---|---|---|---|---|---|---|
| B00 | cold open | 0:00 | 4.9s | ClaudeComposerAsk |  | Hello! This is Liam, in for Kriti, explaining KubeRay. |
| B01 | overview (BLUF) | 0:05 | 10.6s | BrutalistHesitantWriter |  | Ray and Kubernetes both schedule work. Ray schedules tasks and actors; Kubernetes schedules pods, and has no idea what a Ray cluster is. |
| B02 | body — the glue problem | 0:16 | 9.5s | UpdCompare |  | Without KubeRay, every team hand-writes the same glue: deployments for the head and workers, a service, job scripts, and its own recovery logic. |
| B03 | body — where KubeRay sits | 0:25 | 12.4s | UpdConceptGrid |  | KubeRay is an open-source operator that sits between them. Data scientists just write Python for Ray; infra engineers keep running Kubernetes with tools like Prometheus and Grafana. |
| B04 | body — three custom resources | 0:37 | 9.1s | UpdConceptGrid |  | It adds three custom resources: RayCluster for a long-running cluster, RayJob for a batch job, and RayService for serving models. |
| B05 | body — operator pattern | 0:47 | 10.0s | UpdFlow |  | It follows the Kubernetes operator pattern. You create a RayCluster resource; the operator watches it, reconciles, and creates the head pod and worker pods. |
| B06 | body — autoscaling | 0:57 | 9.2s | UpdCompare |  | With Ray's autoscaler, the cluster adds GPU worker pods only when tasks need them, and deletes them when they don't, which saves money. |
| B07 | body — RayJob | 1:06 | 8.8s | UpdFlow |  | A RayJob creates a cluster, submits the job once it's ready, and deletes the cluster when the job finishes, so nothing sits idle. |
| B08 | body — RayService | 1:15 | 11.4s | UpdChecklist |  | A RayService runs model serving around the clock. Upgrades start a new cluster and switch traffic with zero downtime, and serving continues even while the head pod restarts. |
| B09 | verdict | 1:26 | 7.4s | PiVerdict |  | KubeRay: scientists think in Ray, engineers think in Kubernetes, and nobody rebuilds the glue. |
| B10 | your turn handoff | 1:33 | 9.5s | ClaudeComposerAsk |  | Your turn: 'I have a Ray script that runs on my laptop. Should it run on Kubernetes as a RayCluster, a RayJob, or a RayService, and why?' |
| B11 | outro | 1:43 | 4.1s | ClaudeTitleOutro |  | KubeRay, Explained. At Nik Bear Brown. |
