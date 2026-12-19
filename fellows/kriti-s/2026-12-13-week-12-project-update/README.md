# Week 12: Carry the Couch Milestone 4 — Phase 1 of the Production Simulation Service: Job Queue, Ray Execution, Live 3D Web Page, and Containers

- **Week:** 7 – 13 Dec 2026
- **Group:** RL Environment
- **Project:** Carry the Couch
- **Primary systems investigated:** FastAPI Job API, PostgreSQL as the Job Queue, Ray Core Actors, Valkey Pub/Sub for Live Frames, Leases and Retries, Failure Testing, React + Three.js Live View, Docker Compose
- **Code:** [Nenyax-AI/learning-environments/carry-the-couch](https://github.com/Nenyax-AI/team-work/pull/49) (steps 2–4 of Phase 1 Milestone 4)
- **Progress video:** [Progress video](https://drive.google.com/file/d/1K3fkHUw0ml6-WFLaodeHTRakeDqKo9tP/view?usp=sharing)
- **Slides:** [Weekly update slides](slides.html)
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)
- **This week's explainer:** [Ray Autoscaler: Clusters That Grow and Shrink with the Work](../2026-12-13-ray-autoscaler/README.md)
- **Beat sheet:** [beatsheet.md](beatsheet.md) · [beat_sheet.json](beat_sheet.json) · **Narration:** [script.md](script.md)

## Summary

The week completed **Phase 1 of the production simulation service**. Last week's simulation core is now surrounded by a job API, a PostgreSQL queue, a dispatcher that runs each job on a Ray actor, a 3D web page that shows a run live, and six containers that start with one command. The reliability features planned for stage I1 (leases, retries, time limits, cancellation, queue expiry and replay files) were built in from the start. The service was then broken on purpose: after the dispatcher was killed, and after a Ray actor was killed, the job was picked up again as attempt 2. Testing also exposed two queue bugs, both fixed. In the final check, one run played live in the browser while five more were submitted, and all six succeeded. Across the week's 34 saved runs, the robots reached the goal in **383 of 393 episodes (97%)**.

## 1. Executive Summary & Engineering Scope

Week 12 finishes Phase 1 (steps 2, 3 and 4) of **Milestone 4**, the production infrastructure for the simulator, for the **Carry the Couch Together** project. Phase 2 (Kubernetes, monitoring, load test and CI) has not started.

### Core Research Question
> **Can a team of homogeneous agents—sharing identical neural network weights, relying strictly on local perception, and lacking agent IDs or predefined roles—learn to cooperatively transport a heavy, couch-shaped load through tight obstacles and corridors, and does a shared policy trained with small teams ($N = 2\text{--}4$) generalize zero-shot to large swarms ($N = 8\text{--}12$) across procedural layouts without retraining?**

### Concepts studied
- **A database as a queue:** dispatchers claim jobs from one PostgreSQL table with `SELECT … FOR UPDATE SKIP LOCKED`, so the queue and the job record cannot disagree and no extra broker is needed.
- **Leases and attempts:** a dispatcher keeps renewing its lease on a job; if it dies, the lease runs out and the job goes back to the queue, up to 3 attempts.
- **Ray Core actors vs Ray Serve:** a job streams frames for seconds to about a minute, which fits a long-lived actor better than Ray Serve's short request/response calls.
- **Pub/Sub has no history:** Valkey delivers live frames quickly but stores none, so the start and result messages are also kept as keys for viewers who connect late.
- **Claimed is not running:** a job that has been picked up has not necessarily started, so the service needs a separate state and a signal from the simulation itself.

### What was implemented this week
1. **Step 2:** the job API, queue, dispatcher and Ray actors, with all of stage I1.
2. **Failure testing and two queue fixes.**
3. **Step 3:** the live 3D web page (`frontend/`).
4. **Step 4:** six containers started with one command (`compose.yaml`).

---

## 3. Codebase Architecture & File Manifest

### New and changed files

```text
rl/
├── service/
│   ├── api/
│   │   ├── app.py                    # FastAPI: jobs, WebSocket stream, health checks, metrics
│   │   └── Dockerfile                # Small image without torch or Ray
│   ├── dispatcher/
│   │   ├── main.py                   # Claims jobs; leases, retries, time limits, started events
│   │   ├── actor.py                  # SimulationActor (Ray, 1 CPU)
│   │   ├── executor.py               # One job: Valkey messages, replay file, cancel checks
│   │   └── Dockerfile                # Ray + simulation image
│   ├── jobstore.py                   # All SQL for the queue and the job states
│   ├── migrations/versions/          # 0001_jobs, 0002_queued_at (Alembic)
│   ├── models.py · settings.py · migrate.py
│   └── contracts.md                  # Job states, messages, Valkey keys, replay format
├── frontend/                         # React + TypeScript + Three.js page, served by nginx
│   └── src/                          # JobForm, StatusCard, LiveView, ResultCard, scene, playback
├── compose.yaml                      # The whole service in six containers
├── compose.dev.yaml                  # Only PostgreSQL and Valkey, for development
├── data/replays/                     # 34 saved runs
├── tests/
│   ├── test_service_executor.py      # 5 tests
│   ├── test_service_jobstore.py      # 15 tests
│   ├── test_service_api.py           # 13 tests
│   └── test_service_dispatcher.py    # 7 tests
└── docs/
    ├── adr/                          # 4 design decision records
    ├── service_step2_howto.md        # Run guide: API, queue and Ray
    └── service_step4_howto.md        # Run guide: containers
```

### Module Responsibilities

| Module | Responsibility |
|---|---|
| `service/api/app.py` | Submit, list, read and cancel jobs; stream live frames over a WebSocket; health checks and metrics. |
| `service/dispatcher/main.py` | Claim jobs from PostgreSQL, run each on a Ray actor (two kept loaded), and handle leases, retries and time limits. |
| `service/dispatcher/executor.py` | Run one job inside the actor: publish messages to Valkey, write the replay file and check for cancellation. |
| `service/jobstore.py` | Every queue and job-state change, each as one guarded SQL update. |
| `frontend/` | Job form, job status and cancel, live 3D view and result panel. |

---

## 4. Technical Implementation Details

### 4.1 The Path of One Job

| Step | Component | What happens |
|---|---|---|
| 1 | API (FastAPI) | Checks the request and stores the job |
| 2 | PostgreSQL | Holds the job in the queue |
| 3 | Dispatcher | Claims the job and hands it to a Ray actor |
| 4 | Ray actor (1 CPU) | Runs the simulation core from week 11 |
| 5 | Valkey | Carries live frames to the API, which sends them to the browser over a WebSocket |

### 4.2 Job States

`queued → starting → running → succeeded | failed | cancelled`, with `expired` for jobs that wait in the queue too long.

- **A job is `running` only when the simulation confirms it.** The actor reports, over Valkey, that the simulation began.
- **If that signal is lost, the job is marked `failed`,** not succeeded, because its start was never confirmed.
- **Finished results are read from Valkey first, then PostgreSQL.** This closes a gap in the plan where a viewer could wait forever for a result that had already been sent.

### 4.3 Reliability Features (Stage I1)

| Feature | Setting |
|---|---|
| Lease on a running job | Renewed every 10 s, runs out after 60 s |
| Attempts after a crash | Up to 3 |
| Start limit / run limit | 120 s / 600 s |
| Queue limit | 100 jobs, then HTTP 429 |
| Queue expiry | 10 minutes |
| Cancellation | Queued jobs at once; running jobs stop at the actor's next check |
| Replay file | Compressed, saved only when the job succeeds |

### 4.4 Failure Testing

Manual checks with the API, the dispatcher, PostgreSQL and Valkey running:

| Check | Result |
|---|---|
| One job from submit to result | Passed. `starting` was too short to see. |
| Live frames and WebSocket | Passed. A live viewer received all 485 messages, the same number as in the replay file; a late viewer got the stored start and result. |
| Five jobs at once | Passed, in two separate rounds |
| Cancel a running job | Passed |
| Dispatcher stopped with Ctrl-C | Passed. The job went back to the queue and finished without using up an attempt. |
| Dispatcher killed | The job was picked up again once its lease ran out, as attempt 2. |
| Ray actor killed | Passed. The job was retried and finished as attempt 2. |
| Queue limit, expiry, health and metrics | Working |

### 4.5 Two Queue Bugs Fixed

Both were in `service/jobstore.py`:

| Bug | Cause | Fix |
|---|---|---|
| Retried jobs could expire too early | The 10-minute queue limit counted from when the job was submitted | It counts from when the job last entered the queue (new `queued_at` column, migration `0002`) |
| A running job could still show an old error | The error from the earlier interruption was never removed | The error is cleared when the job is claimed |

Two job store tests were added for these fixes.

### 4.6 Live 3D Web Page (Step 3)

- **3D instead of flat:** the quick plan had a flat view. Most of week 11's 3D demo could be reused, and its "Top" camera also gives the flat view.
- **Job form:** layout, team size and episodes, with the same limits as the API.
- **Live view:** the arena, walls, couch, robots and goal, with Angled, Top and Follow cameras. Frames are buffered first, then played at 20 per second; the delay is 2 s for L4 with 8 robots and 14 s for L5 with 12.
- **Status and result:** job state, episodes done, errors and retries, a cancel button, then the success rate, 95% confidence interval and mean time to goal.
- **Screen sizes:** checked from 320 to 1920 px wide.

### 4.7 Containers (Step 4)

| Container | What it does |
|---|---|
| `postgres`, `valkey` | Job database and queue; live frames |
| `ray-head` | Runs the simulations, up to 4 at once by default |
| `dispatcher` | Moves jobs from the queue to Ray |
| `api` | FastAPI, in a small image without torch or Ray |
| `frontend` | The web page, served by nginx |

- **Ray's secret token:** Ray kept crashing at start-up because this version needs a secret token shared between its containers. Compose now creates the token and keeps it in a private volume, so the check stays on.
- **Final check:** one run was started in the browser and five more were submitted while it played. The page kept playing the first run, and all six jobs succeeded.

### 4.8 Results from the Saved Runs

| Job | Jobs | Episodes that reached the goal |
|---|---|---|
| L4, 8 robots, 5–11 episodes | 27 | 255 of 263 (97%) |
| L5, 12 robots, 20 episodes | 6 | 119 of 120 (99%) |
| L2, 12 robots, 10 episodes | 1 | 9 of 10 |
| **Total** | **34** | **383 of 393 (97%)** |

These are the runs used to test the service, not a new evaluation of v16.

- **Speed outside containers:** L5 with 12 robots, the slowest combination, ran at about 20 steps per second, which is real time.
- **Speed in containers:** the six L4 jobs ran at about 25–32 steps per second, faster than real time even with four running at once. L5 with 12 robots has not been run in containers yet.

### 4.9 Verification Suite

- **Service tests:** 40 (5 executor, 15 job store, 13 API, 7 dispatcher), including the 2 added for the queue fixes. Pytest was run after the fixes and recorded no failures.
- **Web page:** 12 playback tests pass. 23 saved runs were also played through the playback code at their original speed, and none stalled.

### 4.10 Known Limits

- The live view shows only the run started from that page. Jobs submitted elsewhere run in the background and are not listed; a job list is planned for stage I2.
- What comes next is not decided: the job list first, or straight to Phase 2.

---

## 5. Execution Guide & Reproducibility

### 1. The Whole Service
```bash
# Needs models/v16_s0_serving.pt; builds the images on the first run
docker compose up --build -d
# Ready when the log says "ready: up to 4 jobs at once"
docker compose logs -f dispatcher
# Then open http://localhost:8080
# Stop it (keeps the jobs and the replays)
docker compose down
```

### 2. Service Tests
```bash
# Docker must be running, or all but the executor tests are skipped
.venv/bin/python -m pytest -q tests/test_service_executor.py tests/test_service_jobstore.py tests/test_service_api.py tests/test_service_dispatcher.py
```

---

## 6. Generated Deliverables & Output Artifacts

1. **Team repository:** steps 2-4 on the branch `carry-the-couch-week12` in `Nenyax-AI/team-work`.
2. **Service:** `service/api/`, `service/dispatcher/`, `service/jobstore.py`, `service/migrations/`, `service/contracts.md`.
3. **Web page:** `frontend/`.
4. **Containers:** `compose.yaml`, `compose.dev.yaml` and the three Dockerfiles.
5. **Documents:**  `docs/service_step2_howto.md`, `docs/service_step4_howto.md`.
6. **Tests and replays:** `tests/test_service_*.py`, `frontend/src/playback.test.ts`, `data/replays/` (34 runs - present locally and not in repo).
7. **Slides:** [Weekly update slides](slides.html)

## Attribution and Contribution

Work by Kriti S.: weekly results structured into a 12-beat update (`claude-liam-couch-week-twelve`), narration reviewed and approved with pauses kept, voiced via Kokoro `am_onyx` (Liam in for Kriti). Direction and review by Kriti S.: asking for step 2 to be planned before it was built; deciding the job-state rules, that finished results are read from Valkey first, and that all of I1 is built with step 2; running the Docker-based tests, the manual failure checks and the final check; approving both queue fixes; and choosing the 3D view. AI assistance: the service, the web page, the containers, the tests and the run guides were produced in Claude Code working sessions that I directed and reviewed.
