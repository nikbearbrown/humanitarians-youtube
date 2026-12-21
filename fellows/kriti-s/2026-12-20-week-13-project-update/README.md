# Week 13: Carry the Couch Milestone 4 — Phase 2 of the Production Simulation Service: Kubernetes, Autoscaling, Monitoring, Load Test, and One-Command Checks

- **Week:** 14 – 20 Dec 2026
- **Group:** RL Environment
- **Project:** Carry the Couch
- **Primary systems investigated:** Local Kubernetes Cluster (kind), KubeRay, Helm Chart for the Whole Service, Ray Autoscaling, Traefik Ingress, Prometheus and Grafana, k6 Load Testing, One-Command Checks (`make ci`)
- **Code:** [Nenyax-AI/learning-environments/carry-the-couch](https://github.com/Nenyax-AI/team-work/pull/54) (pull request #54: steps 1–4 of Phase 2, Milestone 4)
- **Progress video:** [Progress video](https://drive.google.com/file/d/1CyYSM5HmOw-EvdcHJFxW8iPiLI4TTDs2/view?usp=sharing)
- **Slides:** [Weekly update slides](slides.html)
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)
- **This week's explainer:** [Prometheus: Collecting Metrics from Running Systems](../2026-12-20-prometheus/README.md)
- **Beat sheet:** [beatsheet.md](beatsheet.md) · [beat_sheet.json](beat_sheet.json) · **Narration:** [script.md](script.md)

## Summary

The week completed **Phase 2 of the production simulation service**, apart from running the checks on GitHub. The service that started with Docker Compose last week now runs on a local Kubernetes cluster, installed as one Helm chart, with KubeRay managing Ray. The first run exposed two problems: the Ray head ran out of memory, and the dispatcher was restarted before Ray was ready. After both were fixed, five jobs submitted together all succeeded, and Ray added a second worker pod under load and removed it afterwards. Prometheus and Grafana now show the queue, the running jobs and the workers live. In a load test that grew from 1 to 20 users over 10 minutes, **all 345 jobs succeeded**, no request failed, and 95% of jobs showed their first frame within 25.1 s. Finally, one command, `make ci`, runs every check: all 147 Python tests passed, and a mistake planted on purpose was caught.

## 1. Executive Summary & Engineering Scope

Week 13 covers Phase 2 (steps 1 to 4) of **Milestone 4**, the production infrastructure for the simulator, for the **Carry the Couch Together** project. All four steps are in pull request #54, one commit per step.

### Core Research Question
> **Can a team of homogeneous agents—sharing identical neural network weights, relying strictly on local perception, and lacking agent IDs or predefined roles—learn to cooperatively transport a heavy, couch-shaped load through tight obstacles and corridors, and does a shared policy trained with small teams ($N = 2\text{--}4$) generalize zero-shot to large swarms ($N = 8\text{--}12$) across procedural layouts without retraining?**

### Concepts studied
- **Kubernetes on a laptop:** kind runs each Kubernetes node as a Docker container, so a cluster with several nodes can be built and deleted for free. All nodes share one machine, so the numbers describe that machine, not a real cluster.
- **Helm charts:** one chart describes every part of the service, so a single command installs or updates it.
- **What makes Ray add a worker:** Ray adds a pod only when work is waiting for a CPU. The dispatcher therefore has to start more jobs than the first worker can hold, and must not keep so many warm actors that the extra pod never becomes idle.
- **Memory limits and health checks:** a pod that goes over its memory limit is killed (`OOMKilled`), and a pod that starts too slowly for its health check is restarted, even when nothing is wrong with the code.
- **Metrics vs records:** Prometheus holds totals over time, not single jobs. Each job's details stay in PostgreSQL. Explained in this week's [Prometheus explainer](../2026-12-20-prometheus/README.md).

### What was implemented this week
1. **Step 1, the cluster:** a kind cluster with KubeRay and a small test Ray cluster.
2. **Step 2, the whole service:** one Helm chart, a Traefik Ingress and a `Makefile`, with autoscaling.
3. **Step 3, monitoring and load test:** Prometheus, a Grafana dashboard, two new timings and a k6 test.
4. **Step 4, checks:** `make ci` for the linter, tests, frontend build and chart, and `make ci-images` for the images.

---

## 3. Codebase Architecture & File Manifest

### New and changed files

```text
rl/
├── Makefile                          # cluster, images, deploy, monitoring, smoke, load, ci, ci-images
├── ruff.toml                         # Linter settings, for service/ and tests/ only
├── requirements.txt                  # Invalid line fixed
├── deploy/
│   ├── kind/
│   │   ├── cluster.yaml              # 1 control-plane node and 2 workers
│   │   ├── create_cluster.sh         # Creates the cluster with the project's path filled in
│   │   ├── smoke-raycluster.yaml     # Small test Ray cluster
│   │   ├── smoke_actor.py            # Checks that an actor loads v16 in the cluster
│   │   ├── traefik-values.yaml       # Ingress settings
│   │   └── monitoring-values.yaml    # Prometheus and Grafana settings, kept small
│   └── helm/sim-platform/            # The chart for the whole service
│       ├── values.yaml               # Images, memory limits, 1 to 2 Ray workers
│       ├── templates/                # PostgreSQL, Valkey, API, page, RayCluster, dispatcher, Ingress, monitoring
│       └── dashboards/               # "Carry the Couch" and Ray's default dashboard
├── loadtest/smoke_and_load.js        # k6 smoke test and load test
├── scripts/ci.sh                     # Every check in one command
├── service/dispatcher/main.py        # Two new timings: queue wait and time to first frame
├── tests/test_service_dispatcher_metrics.py   # 3 tests
└── docs/
    ├── phase2_step1_howto.md … phase2_step4_howto.md   # One run guide per step
    └── proof/                        # Terminal logs and dashboard screenshots
```

### Module Responsibilities

| Module | Responsibility |
|---|---|
| `deploy/kind/` | Create the local cluster and hold the settings for Traefik and the monitoring. |
| `deploy/helm/sim-platform/` | Install or update the whole service with one command, including the Ray cluster and its worker limits. |
| `loadtest/smoke_and_load.js` | Act as users: submit a job, watch its live stream, wait for the result, then start again. |
| `scripts/ci.sh` | Run every check, keep going after a failure, and end with a summary. |

---

## 4. Technical Implementation Details

### 4.1 Phase 2 Status

| Step | What it adds | Status |
|---|---|---|
| 1. Cluster | kind with KubeRay | Done 16 Dec |
| 2. Whole service on the cluster | One Helm chart, with autoscaling | Done 18 Dec |
| 3. Monitoring and load test | Prometheus, Grafana and k6 | Written 20 Dec, run early on 21 Dec |
| 4. Checks | `make ci`, on the Mac only | Written 20 Dec, run early on 21 Dec |

### 4.2 The Cluster (Step 1)

A kind cluster with 1 control-plane node and 2 workers, KubeRay, and a small test Ray cluster. All four checks passed on 16 December:

| Check | Result |
|---|---|
| A worker joins Ray with the secret token on | Passed |
| A simulation runs in a worker pod | Passed: 2 of 2 episodes reached the goal |
| An actor loads v16 | Passed |
| The replay folder can be written | Passed |

### 4.3 The Whole Service on the Cluster (Step 2)

One Helm chart installs PostgreSQL, Valkey, the API, the web page, the dispatcher, the Ray cluster and the Ingress. Traefik sends `http://localhost` to the page and `/api` to the API. After the fixes in §4.4, five jobs submitted together all succeeded (18 December).

### 4.4 Two Problems Found in the First Run

| Problem | Cause | Fix |
|---|---|---|
| The Ray head kept being stopped (`OOMKilled`) | Its 2 GiB memory limit was too low; measured use was about 2.5 GB | Limit raised to 4 GiB |
| The dispatcher restarted every 3 minutes | Its health check didn't allow for the wait while Ray starts | It now gets up to 10 minutes to start |

### 4.5 Autoscaling

- **Limits:** 1 to 2 worker pods with 2 CPUs each, so at most 4 jobs run at once. An extra worker with no simulations is removed after 60 s.
- **Two settings that make it work:** the dispatcher's job limit is 4, so that jobs can wait for a CPU and Ray sees the need for a second worker. Only one actor is kept warm, so that the second worker can become idle and be removed.
- **Result:** Ray added a second worker pod under load and removed it about two minutes later.

### 4.6 Monitoring (Step 3)

- **Prometheus:** with one Ray worker, the service has six targets, covering three parts: the API, the dispatcher and Ray (three endpoints on the head, one on each worker). All six were `up`. The web page, PostgreSQL and Valkey have no monitor of their own; only their memory use is shown, from Kubernetes.
- **Grafana** has a "Carry the Couch" dashboard with 12 panels, beside Ray's default dashboard.
- **Two new timings** in the dispatcher: queue wait, and time to first frame. Time to first frame starts when the job is submitted, so it includes the queue.
- **Ray's secret token stays on:** Prometheus reads it from the same Secret as the rest of the chart.

### 4.7 Load Test

Run in the early hours of 21 December, with k6, the browser and the cluster all on the same laptop. Each user submits a small job (layout 1, 3 or 4, with 2 to 4 robots and 5 episodes), watches it live, waits for the result and starts again.

| Measure | Smoke test (1 user) | Load test (1 to 20 users, 10 minutes) |
|---|---|---|
| Jobs succeeded | 3 of 3 | **345 of 345** |
| Failed requests | 0 | 0 |
| Time to first frame, 95% of jobs within | 0.38 s (limit 5 s) | **25.1 s** (limit 60 s) |
| Time to first frame, average | 0.15 s | 11.5 s |
| Time from submit to finish, average | 4.2 s | 18.2 s |

- **Why users wait:** at most 4 jobs run at once, so with up to 20 users most jobs wait in the queue. The queue grew to 15 and then emptied.
- **Autoscaling under load:** Ray went from 1 to 2 workers during the test and back to 1 afterwards, with no pod in trouble.
- **Memory:** the Ray head used about 2.9 GiB of its 4 GiB limit. It was steady, but worth watching.

### 4.8 One-Command Checks (Step 4)

`make ci` runs the linter, all tests, the frontend build and the chart checks. It ends with `CI PASSED`, `CI FAILED`, or `CI INCOMPLETE` when tests were skipped.

| Check | Result |
|---|---|
| Everything passes | Passed: all 147 Python tests ran, none skipped (91 project, 56 service), plus the 12 playback tests |
| A mistake is caught | Passed: a planted unused import made it fail |
| Dependencies install from scratch | Passed, after an invalid line in `requirements.txt` was fixed. Tested with `requirements.txt` and `setup_env.sh` in an empty folder, not a full copy of the project |
| All three images build | Passed |


---

## 5. Execution Guide & Reproducibility

### 1. The Service on the Cluster
```bash
# Needs Docker, kind, helm and kubectl. Build the images first
docker compose build
make cluster      # kind cluster, KubeRay and Traefik (once)
make images       # load the images onto the workers
make monitoring   # Prometheus and Grafana
make deploy       # install or update the service, then open http://localhost
```

### 2. Load Test and Dashboard
```bash
make grafana      # http://localhost:3000/d/carry-the-couch
make smoke        # 1 user, 3 jobs
make load         # 1 to 20 users over 10 minutes
```

### 3. Checks
```bash
make ci           # linter, all tests, frontend build and chart. Needs Docker running
make ci-images    # builds the three images
```

---

## 6. Generated Deliverables & Output Artifacts

1. **Team repository:** pull request [#54](https://github.com/Nenyax-AI/team-work/pull/54) in `Nenyax-AI/team-work`, one commit per step (`e98ab03`, `ba18c16`, `46aec3a`, `3c11fe9`).
2. **Cluster and chart:** `deploy/kind/`, `deploy/helm/sim-platform/`, `Makefile`.
3. **Monitoring and load test:** `deploy/kind/monitoring-values.yaml`, `deploy/helm/sim-platform/dashboards/`, `loadtest/smoke_and_load.js`.
4. **Checks:** `scripts/ci.sh`, `ruff.toml`.
5. **Run guides:** `docs/phase2_step1_howto.md` to `docs/phase2_step4_howto.md`.
6. **Proof:** `docs/proof/` (terminal logs for each step and Grafana screenshots).
7. **Guide to everything built so far:** `Production_Execution_Carry_The_Couch.pdf`, with a Markdown version (local files).

## Attribution and Contribution

Work by Kriti S.: weekly results structured into a 12-beat update (`claude-liam-couch-week-thirteen`), narration reviewed and approved with pauses kept, voiced via Kokoro `am_onyx` (Liam in for Kriti). Direction and review by Kriti S.: going straight to the cluster without building the job list first; choosing the worker limits and how the dispatcher joins Ray; deciding that time to first frame starts at submission; keeping the memory limits and measuring before changing them; limiting the linter to `service/` and `tests/`; leaving the GitHub checks out for now; and running every cluster command, the load test and the full checks. AI assistance: the cluster files, the Helm chart, the monitoring, the load test, the checks and the run guides were produced in Claude Code working sessions that I directed and reviewed.
