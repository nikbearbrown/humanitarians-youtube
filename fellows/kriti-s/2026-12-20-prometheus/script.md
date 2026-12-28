# Prometheus, Explained — script (narration as rendered)

Voice: Kokoro `am_onyx` · Persona: Liam (in for Kriti)

Narration copied word for word from `narration_text` in [`beat_sheet.json`](beat_sheet.json).

### B00 · cold open
> Hello! This is Liam, in for Kriti, explaining Prometheus.

### B01 · overview (BLUF)
> Prometheus is an open-source toolkit that monitors the health and performance of your systems, and raises alerts when something goes wrong.

### B02 · body: where it is used
> It can watch almost anything: Kubernetes pods, Docker containers, microservices, servers, databases and applications.

### B03 · body: the server
> The Prometheus server does three jobs. It scrapes metrics from its targets, stores them in a time-series database, and answers queries written in PromQL.

### B04 · body: targets
> A target is anything Prometheus collects from. It pulls the numbers itself, by visiting an HTTP endpoint on each one.

### B05 · body: exporters and libraries
> Some systems don't speak its format, so an exporter translates for them. For your own code, client libraries expose custom metrics, like total requests or active users.

### B06 · body: Pushgateway
> Short-lived jobs may finish before Prometheus visits. They push their metrics to the Pushgateway, and Prometheus pulls from there.

### B07 · body: Alertmanager
> When an alert fires, Alertmanager takes over. It groups related alerts, removes repeats, and routes each one to the right person by email or webhook.

### B08 · body: Grafana
> Grafana is a separate tool. Prometheus collects and stores the metrics; Grafana connects to it and turns them into dashboards.

### B09 · verdict
> Prometheus: it pulls metrics, stores them over time, and tells you when something needs attention.

### B10 · your turn handoff
> Your turn: 'I run a web app with a database and a nightly batch job. What should Prometheus monitor, and which parts need an exporter or the Pushgateway?'

### B11 · outro
> Prometheus, Explained. At Nik Bear Brown.
