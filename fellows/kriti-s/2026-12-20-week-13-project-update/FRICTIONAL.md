# Frictional Log

## 2026-12-20 — Week 13 Entry, covering 14–20 Dec 2026 (retrospective: written 21 Dec)

**Record provenance:** Reflecting on moving the production simulation service to Kubernetes (Phase 2)

**Timing:** Written after the week from the activity summary and the proof logs. The dates below show when each part was done. Steps 1 and 2 were committed on 17 and 18 Dec; steps 3 and 4 were committed on 21 Dec, after they were run.

- **Work and expectation:** Move the whole service from Docker Compose to a local Kubernetes cluster, let Ray add and remove workers by itself, and measure how the service behaves with up to 20 users.
- **What I tried, by date:**
  - *15 Dec:* planned Phase 2 in four steps and chose to start with the cluster, without building the job list first.
  - *16 Dec:* set up the kind cluster with KubeRay and ran the four step 1 checks, recorded in a terminal log. All passed.
  - *17 Dec:* pushed step 1. Had the Helm chart for the whole service written.
  - *18 Dec:* installed the whole service on the cluster, submitted five jobs together, and watched Ray add and remove a worker.
  - *19–20 Dec:* planned step 3, then had the monitoring, the dashboard, the k6 test and the one-command checks written.
  - *21 Dec (early hours, after the week ended):* ran the monitoring checks, the smoke test, the load test and the full checks.
- **Where it resisted, and what I did next, by date:**
  - *16 Dec, disk space:* only 15 GB was free, and Docker's storage took 66 GB. I removed only the OpenSearch images, the build cache and old unnamed images, and kept the other projects' data.
  - *18 Dec, the Ray head kept being stopped:* its 2 GiB memory limit was too low, since it used about 2.5 GB. The limit was raised to 4 GiB.
  - *18 Dec, the dispatcher restarted every 3 minutes:* its health check didn't allow for the wait while Ray starts. It now gets up to 10 minutes to start.
  - *18 Dec, errors that weren't errors:* `Terminating` and `Error` lines appeared at the end of the run. They were the extra worker being removed, not failed jobs.
  - *20 Dec, no checks on GitHub:* the workflow file would sit outside my assigned project folder, so I left it out. The goal "CI passes on a pull request" stays open.
  - *21 Dec (early hours), Docker stopped responding:* the Mac's swap space was almost full and Docker commands never returned. Restarting the Mac at 1:35 AM fixed it, and the same cluster came back.
  - *21 Dec (early hours), overwritten proof:* three recordings used the same file name, so the output of the monitoring install and the update was lost. The tests were recorded in full, and two short logs were copied by hand and labelled as copies.
- **AI and other contributions:** Claude Code planned the four steps, wrote the cluster files, Helm chart, monitoring settings, dashboard, load test, checks and run guides, diagnosed the two step 2 problems, compiled the 12-beat sheet, and executed the build of the video. Audio voiced via Kokoro `am_onyx` (Liam in for Kriti). Human fellow ran every cluster command, the load test and the full checks, recorded the proof logs, chose the worker limits, decided that time to first frame includes the queue, kept the memory limits until they were measured, limited the linter to `service/` and `tests/`, and approved the narration.
- **What I understand now:** most of this week's work was around the service's code, not in it. Both problems in the first run came from limits I had to set, one for memory and one for start-up time, not from bugs in the simulation. The load test showed where users wait: at most 4 jobs run at once, so with 20 users the time goes into the queue. The numbers describe my laptop, not a real cluster.
- **Evidence:** [beat_sheet.json](beat_sheet.json) · [README.md §4.4](README.md#44-two-problems-found-in-the-first-run) · [README.md §4.7](README.md#47-load-test) · [README.md §4.8](README.md#48-one-command-checks-step-4)
