# Frictional Log — prometheus

## 2026-12-20 — Build Explainer Video on Prometheus in 16:9 format (written 21 Dec, after the week)

Drafted by Claude Code from the video build folder (`claude-liam-prometheus`).

- **Work and expectation:** I turn my notes on Prometheus into a 12-beat explainer (voiced by Kokoro `am_onyx` as Liam in for Kriti), expecting it to explain how metrics get into Prometheus, what happens when an alert fires, and how it differs from Grafana.
- **What I try, by date:**
  - *21 Dec:* open by correcting a common mix-up: Prometheus doesn't draw dashboards, it collects metrics.
  - *21 Dec:* follow a metric through the system: targets, scraping, storage and queries, then exporters, client libraries and the Pushgateway.
  - *21 Dec:* finish with Alertmanager and the difference between Prometheus and Grafana.
- **Where it resists, and what I do next, by date:**
  - *21 Dec, a reason missing from the notes:* my notes say short-lived jobs push to the Pushgateway, but not why. The narration adds that they may finish before Prometheus visits. This is general knowledge, and it was pointed out to me before I approved the narration.
  - *21 Dec, a detailed table:* the notes list what is monitored in each kind of system, and that text was shortened for the six cards.
- **AI and other contributions:** Claude Code compiled the 12-beat sheet, built the Remotion scenes, and traced each claim to the notes in `FACTCHECK.md`. Audio voiced via Kokoro `am_onyx` (Liam in for Kriti). Human fellow wrote the source notes and approved the narration with pauses kept.
- **What I understand:** Prometheus pulls, so each part of a system only has to publish its numbers on a page, and one server decides when to collect them. In Carry the Couch, this is how the API, the dispatcher and Ray are all watched from one place, while Grafana only draws what Prometheus has stored.
- **Evidence:** [beat_sheet.json](beat_sheet.json)
