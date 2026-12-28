# Ray Autoscaler — script (narration as rendered)

Voice: Kokoro `am_onyx` · Persona: Liam (in for Kriti)

Narration copied word for word from `narration_text` in [`beat_sheet.json`](beat_sheet.json).

### B00 · cold open
> Hello! This is Liam, in for Kriti, explaining Ray Autoscalers.

### B01 · overview (BLUF)
> In one test, a Ray cluster finished an image job in four minutes. A single process would have needed an estimated twelve to eighteen hours.

### B02 · body: ray cluster
> A Ray cluster is a group of machines working as one. A head node manages the cluster, and worker nodes supply the extra computing power.

### B03 · body: autoscaler
> The Ray autoscaler runs on the head node. When the work needs more than the cluster has, it adds workers. When workers sit idle, it shuts them down.

### B04 · body: limits
> You set the limits: a minimum number of workers to keep ready, a maximum to cap the size, and how long a worker may sit idle.

### B05 · body: lifecycle
> The lifecycle starts with setup: install Ray and describe the cluster in one file. One command then launches the head node, and autoscaling takes over.

### B06 · body: monitoring
> While it runs, you can monitor it three ways: a live dashboard, the autoscaler's logs, and status tags in the cloud console.

### B07 · verdict
> Ray autoscaling: describe the cluster once, let it grow with the work, and let it shrink when the work is done.

### B08 · your turn handoff
> Your turn: 'I have a slow Python job that processes thousands of files. How would I run it on an autoscaling Ray cluster, and what limits should I set?'

### B09 · outro
> Ray Autoscaler. At Nik Bear Brown.
