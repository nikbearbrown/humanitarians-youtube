# Carry the Couch, Week Thirteen — Beat Sheet

**Slug:** `claude-liam-couch-week-thirteen` · **Persona:** Liam (in for Kriti) · **Voice:** Kokoro `am_onyx`

Generated from [`beat_sheet.json`](beat_sheet.json), which is the source of truth: edit the JSON, not this table. Start times add up each beat's rendered duration.

## 12 beats, 1:46 (105.8s)

| # | Act | Start | Dur | Pattern | Motion | Narration |
|---|---|---|---|---|---|---|
| B00 | cold open | 0:00 | 6.8s | ClaudeComposerAsk |  | Hello! This is Liam, in for Kriti, sharing the week thirteen update on the Carry the Couch project. |
| B01 | overview (BLUF) | 0:07 | 10.0s | BrutalistHesitantWriter |  | Week thirteen moved the simulation service onto a local Kubernetes cluster, where it completed every job of a twenty-user load test. |
| B02 | body: four steps | 0:17 | 8.9s | UpdPhases |  | Phase two was built in four steps: the cluster, the whole service on it, monitoring with a load test, and one command that checks everything. |
| B03 | body: cluster and Helm | 0:26 | 10.1s | UpdFlow |  | First came a small cluster with KubeRay managing Ray. Then one Helm chart installed the whole service, and five jobs submitted together all succeeded. |
| B04 | body: two fixes | 0:36 | 10.5s | UpdFlow |  | The first run exposed two problems. The Ray head ran out of memory, so its limit was doubled. The dispatcher restarted too soon, so it now gets longer to start. |
| B05 | body: autoscaling | 0:46 | 8.7s | UpdCompare |  | Autoscaling works. When jobs piled up, Ray added a second worker pod by itself, and removed it about two minutes later. |
| B06 | body: monitoring | 0:55 | 9.0s | UpdFlow |  | Prometheus now watches all six parts of the service, and a Grafana dashboard shows the queue, the running jobs and the workers live. |
| B07 | body: load test | 1:04 | 11.7s | UpdScorecard |  | Then came the load test: up to twenty users over ten minutes. All three hundred forty-five jobs succeeded, and ninety-five percent showed their first frame within about twenty-five seconds. |
| B08 | body: checks | 1:16 | 8.6s | UpdChecklist |  | Finally, one command runs every check. All one hundred forty-seven tests passed, and a mistake planted on purpose was caught. |
| B09 | verdict | 1:24 | 8.4s | PiVerdict |  | Week thirteen: the service runs on Kubernetes, scales by itself, and handled twenty users without a failed job. |
| B10 | your turn handoff | 1:33 | 8.6s | ClaudeComposerAsk |  | Your turn: 'My service runs on a local Kubernetes cluster. How do I design a load test that shows where it slows down?' |
| B11 | outro | 1:41 | 4.4s | ClaudeTitleOutro |  | Carry the Couch, Week Thirteen. At Nik Bear Brown. |
