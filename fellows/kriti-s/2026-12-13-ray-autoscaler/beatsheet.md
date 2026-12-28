# Ray Autoscaler — Beat Sheet

**Slug:** `claude-liam-ray-autoscaler` · **Persona:** Liam (in for Kriti) · **Voice:** Kokoro `am_onyx`

Generated from [`beat_sheet.json`](beat_sheet.json), which is the source of truth: edit the JSON, not this table. Start times add up each beat's rendered duration.

## 10 beats, 1:24 (83.6s)

| # | Act | Start | Dur | Pattern | Motion | Narration |
|---|---|---|---|---|---|---|
| B00 | cold open | 0:00 | 5.4s | ClaudeComposerAsk |  | Hello! This is Liam, in for Kriti, explaining Ray Autoscalers. |
| B01 | overview (BLUF) | 0:05 | 9.9s | BrutalistHesitantWriter |  | In one test, a Ray cluster finished an image job in four minutes. A single process would have needed an estimated twelve to eighteen hours. |
| B02 | body: ray cluster | 0:15 | 9.5s | UpdHub |  | A Ray cluster is a group of machines working as one. A head node manages the cluster, and worker nodes supply the extra computing power. |
| B03 | body: autoscaler | 0:25 | 9.7s | UpdCompare |  | The Ray autoscaler runs on the head node. When the work needs more than the cluster has, it adds workers. When workers sit idle, it shuts them down. |
| B04 | body: limits | 0:34 | 8.4s | UpdChecklist |  | You set the limits: a minimum number of workers to keep ready, a maximum to cap the size, and how long a worker may sit idle. |
| B05 | body: lifecycle | 0:43 | 10.2s | UpdPhases |  | The lifecycle starts with setup: install Ray and describe the cluster in one file. One command then launches the head node, and autoscaling takes over. |
| B06 | body: monitoring | 0:53 | 8.4s | UpdConceptGrid |  | While it runs, you can monitor it three ways: a live dashboard, the autoscaler's logs, and status tags in the cloud console. |
| B07 | verdict | 1:02 | 7.7s | PiVerdict |  | Ray autoscaling: describe the cluster once, let it grow with the work, and let it shrink when the work is done. |
| B08 | your turn handoff | 1:09 | 10.3s | ClaudeComposerAsk |  | Your turn: 'I have a slow Python job that processes thousands of files. How would I run it on an autoscaling Ray cluster, and what limits should I set?' |
| B09 | outro | 1:20 | 4.0s | ClaudeTitleOutro |  | Ray Autoscaler. At Nik Bear Brown. |
