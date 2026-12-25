# FACTCHECK — claude-liam-prometheus
Source: `rl/Prometheus.docx` (text and its "Where is Prometheus used?" table). Narration approved by author 2026-12-21.
| Beat | Claim | In the document | Status |
|---|---|---|---|
| B01 | Open-source monitoring and alerting toolkit; health and performance | "What is Prometheus?" | ✓ |
| B02 | Kubernetes, Docker, microservices, servers, databases, applications, and what each monitors | table image | ✓ shortened on the cards |
| B03 | Scrapes targets; stores in a time-series database; queries with PromQL | "Prometheus Server" | ✓ |
| B04 | Targets, collected through HTTP endpoints; Prometheus pulls | "Targets"; pull line | ✓ |
| B05 | Exporter exposes external metrics in its format; client libraries expose custom metrics (total requests, active users) | "Targets" | ✓ |
| B06 | Short-lived jobs push to the Pushgateway; Prometheus pulls from it | "Short-lived jobs" line | ✓ |
| B06 | Reason: they may finish before Prometheus visits | not in the document | general knowledge, disclosed to the author before approval |
| B07 | Alertmanager groups, deduplicates, routes, notifies by email and webhook | "Alertmanager handles" | ✓ |
| B08 | Grafana is separate, connects to Prometheus as a data source, visualizes | "Grafana" | ✓ |
| B09 | Summary of B03, B04, B07 | — | ✓ |
