# Prometheus, Explained — Beat Sheet

**Slug:** `claude-liam-prometheus` · **Persona:** Liam (in for Kriti) · **Voice:** Kokoro `am_onyx`

Generated from [`beat_sheet.json`](beat_sheet.json), which is the source of truth: edit the JSON, not this table. Start times add up each beat's rendered duration.

## 12 beats, 1:43 (102.8s)

| # | Act | Start | Dur | Pattern | Motion | Narration |
|---|---|---|---|---|---|---|
| B00 | cold open | 0:00 | 5.1s | ClaudeComposerAsk |  | Hello! This is Liam, in for Kriti, explaining Prometheus. |
| B01 | overview (BLUF) | 0:05 | 9.9s | BrutalistHesitantWriter |  | Prometheus is an open-source toolkit that monitors the health and performance of your systems, and raises alerts when something goes wrong. |
| B02 | body: where it is used | 0:15 | 8.8s | UpdConceptGrid |  | It can watch almost anything: Kubernetes pods, Docker containers, microservices, servers, databases and applications. |
| B03 | body: the server | 0:24 | 10.4s | UpdFlow |  | The Prometheus server does three jobs. It scrapes metrics from its targets, stores them in a time-series database, and answers queries written in PromQL. |
| B04 | body: targets | 0:34 | 8.9s | UpdHub |  | A target is anything Prometheus collects from. It pulls the numbers itself, by visiting an HTTP endpoint on each one. |
| B05 | body: exporters and libraries | 0:43 | 10.9s | UpdFlow |  | Some systems don't speak its format, so an exporter translates for them. For your own code, client libraries expose custom metrics, like total requests or active users. |
| B06 | body: Pushgateway | 0:54 | 8.6s | UpdFlow |  | Short-lived jobs may finish before Prometheus visits. They push their metrics to the Pushgateway, and Prometheus pulls from there. |
| B07 | body: Alertmanager | 1:03 | 10.0s | UpdChecklist |  | When an alert fires, Alertmanager takes over. It groups related alerts, removes repeats, and routes each one to the right person by email or webhook. |
| B08 | body: Grafana | 1:13 | 8.6s | UpdCompare |  | Grafana is a separate tool. Prometheus collects and stores the metrics; Grafana connects to it and turns them into dashboards. |
| B09 | verdict | 1:21 | 7.4s | PiVerdict |  | Prometheus: it pulls metrics, stores them over time, and tells you when something needs attention. |
| B10 | your turn handoff | 1:28 | 10.0s | ClaudeComposerAsk |  | Your turn: 'I run a web app with a database and a nightly batch job. What should Prometheus monitor, and which parts need an exporter or the Pushgateway?' |
| B11 | outro | 1:38 | 4.3s | ClaudeTitleOutro |  | Prometheus, Explained. At Nik Bear Brown. |
