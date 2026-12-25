# KubeRay, Explained — script (narration as rendered)

Voice: Kokoro `am_onyx` · Persona: Liam (in for Kriti)

Narration copied word for word from `narration_text` in [`beat_sheet.json`](beat_sheet.json).

### B00 · cold open
> Hello! This is Liam, in for Kriti, explaining KubeRay.

### B01 · overview (BLUF)
> Ray and Kubernetes both schedule work. Ray schedules tasks and actors; Kubernetes schedules pods, and has no idea what a Ray cluster is.

### B02 · body — the glue problem
> Without KubeRay, every team hand-writes the same glue: deployments for the head and workers, a service, job scripts, and its own recovery logic.

### B03 · body — where KubeRay sits
> KubeRay is an open-source operator that sits between them. Data scientists just write Python for Ray; infra engineers keep running Kubernetes with tools like Prometheus and Grafana.

### B04 · body — three custom resources
> It adds three custom resources: RayCluster for a long-running cluster, RayJob for a batch job, and RayService for serving models.

### B05 · body — operator pattern
> It follows the Kubernetes operator pattern. You create a RayCluster resource; the operator watches it, reconciles, and creates the head pod and worker pods.

### B06 · body — autoscaling
> With Ray's autoscaler, the cluster adds GPU worker pods only when tasks need them, and deletes them when they don't, which saves money.

### B07 · body — RayJob
> A RayJob creates a cluster, submits the job once it's ready, and deletes the cluster when the job finishes, so nothing sits idle.

### B08 · body — RayService
> A RayService runs model serving around the clock. Upgrades start a new cluster and switch traffic with zero downtime, and serving continues even while the head pod restarts.

### B09 · verdict
> KubeRay: scientists think in Ray, engineers think in Kubernetes, and nobody rebuilds the glue.

### B10 · your turn handoff
> Your turn: 'I have a Ray script that runs on my laptop. Should it run on Kubernetes as a RayCluster, a RayJob, or a RayService, and why?'

### B11 · outro
> KubeRay, Explained. At Nik Bear Brown.
