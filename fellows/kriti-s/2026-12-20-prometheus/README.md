# Explainer — Prometheus: Collecting Metrics from Running Systems

- **Week:** 14 – 20 Dec 2026
- **Type:** Topic explainer
- **Explainer video:** [Explainer video](https://drive.google.com/file/d/1DVthirw_HXnhJGJkx-iTk0WraRp0y9PV/view?usp=sharing)
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)
- **Beat sheet:** [beatsheet.md](beatsheet.md) · [beat_sheet.json](beat_sheet.json) · **Narration:** [script.md](script.md)

## What it covers

A 12-beat explainer (about 1 minute 43 seconds, 16:9) of **Prometheus**, an open-source toolkit that monitors the health and performance of systems and raises alerts when something goes wrong.

The explainer walks through:
1. **Where it is used:** Kubernetes pods, Docker containers, microservices, servers, databases and applications.
2. **The Prometheus server:** it scrapes metrics from its targets, stores them in a time-series database, and answers queries written in PromQL.
3. **Targets:** anything Prometheus collects from. It pulls the numbers itself, by visiting an HTTP endpoint on each one.
4. **Getting metrics in:**

| Source | How its metrics reach Prometheus |
|---|---|
| **External system** that doesn't speak Prometheus's format | An **exporter** translates for it |
| **Your own code** | A **client library** exposes custom metrics, such as total requests or active users |
| **Short-lived job** that may finish before Prometheus visits | It pushes to the **Pushgateway**, and Prometheus pulls from there |

5. **Alertmanager:** groups related alerts, removes repeats, and routes each one to the right person by email or webhook.
6. **Grafana is a separate tool:** Prometheus collects and stores the metrics; Grafana connects to it and turns them into dashboards.

**Link to Carry the Couch:** in [week 13](../2026-12-20-week-13-project-update/README.md), Prometheus collects from 6 targets of the simulation service (the API, the dispatcher and Ray), and a Grafana dashboard shows the queue, the running jobs and the workers live. The project does not use Alertmanager yet.

Source: my own notes, `Prometheus.docx`, including a table of where Prometheus is used.
Produced through human research direction and AI-assisted Remotion video generation voiced by Kokoro `am_onyx` (Liam in for Kriti).

## Evidence — Open Directly

- [Adapted beat sheet (12 beats)](beat_sheet.json).
- [Frictional log](FRICTIONAL.md).
- [Explainer video](https://drive.google.com/file/d/1DVthirw_HXnhJGJkx-iTk0WraRp0y9PV/view?usp=sharing).
- [Progress video](https://drive.google.com/file/d/1CyYSM5HmOw-EvdcHJFxW8iPiLI4TTDs2/view?usp=sharing).

## Attribution and Contribution

Work by Kriti S.: my notes on Prometheus structured into a 12-beat explainer (`claude-liam-prometheus`), narration reviewed and approved with pauses kept, voiced via Kokoro `am_onyx` (Liam in for Kriti). Research and review by Kriti S.: writing the source notes on the server, targets, exporters, client libraries, the Pushgateway, Alertmanager and Grafana. AI assistance: Claude Code built the beat sheet and Remotion scenes and traced each claim to the notes.
