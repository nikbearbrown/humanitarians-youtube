# Carry the Couch, Week Thirteen — script (narration as rendered)

Voice: Kokoro `am_onyx` · Persona: Liam (in for Kriti)

Narration copied word for word from `narration_text` in [`beat_sheet.json`](beat_sheet.json).

### B00 · cold open
> Hello! This is Liam, in for Kriti, sharing the week thirteen update on the Carry the Couch project.

### B01 · overview (BLUF)
> Week thirteen moved the simulation service onto a local Kubernetes cluster, where it completed every job of a twenty-user load test.

### B02 · body: four steps
> Phase two was built in four steps: the cluster, the whole service on it, monitoring with a load test, and one command that checks everything.

### B03 · body: cluster and Helm
> First came a small cluster with KubeRay managing Ray. Then one Helm chart installed the whole service, and five jobs submitted together all succeeded.

### B04 · body: two fixes
> The first run exposed two problems. The Ray head ran out of memory, so its limit was doubled. The dispatcher restarted too soon, so it now gets longer to start.

### B05 · body: autoscaling
> Autoscaling works. When jobs piled up, Ray added a second worker pod by itself, and removed it about two minutes later.

### B06 · body: monitoring
> Prometheus now watches all six parts of the service, and a Grafana dashboard shows the queue, the running jobs and the workers live.

### B07 · body: load test
> Then came the load test: up to twenty users over ten minutes. All three hundred forty-five jobs succeeded, and ninety-five percent showed their first frame within about twenty-five seconds.

### B08 · body: checks
> Finally, one command runs every check. All one hundred forty-seven tests passed, and a mistake planted on purpose was caught.

### B09 · verdict
> Week thirteen: the service runs on Kubernetes, scales by itself, and handled twenty users without a failed job.

### B10 · your turn handoff
> Your turn: 'My service runs on a local Kubernetes cluster. How do I design a load test that shows where it slows down?'

### B11 · outro
> Carry the Couch, Week Thirteen. At Nik Bear Brown.
