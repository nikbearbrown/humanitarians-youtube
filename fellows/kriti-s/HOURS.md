# Weekly hours — Kriti S.

Logged weekly, in the week it happened. Weeks 1–10 have 20 hours each: 16 on engineering and research, 4 on reporting (progress video, explainer and documentation). Weeks 11 to 14 have 20 hours each: 15 on engineering and research and 5 on reporting, which includes 1 hour of auditing with the Frictional tool.

| Week | Project work | Eng. hrs | Topic explainer | Reporting hrs | Total |
|---|---|---|---|---|---|
| 21–27 Sep | [Week 1 — groundwork, memory types, experimental design](2026-09-27-week1-project-update/README.md) | 16 | [Pi agent architecture](2026-09-27-pi-agent-architecture/README.md) | 4 | 20 |
| 28 Sep – 4 Oct | [Week 2 — pinned baseline, persistent logging, six memory designs](2026-10-04-week2-project-update/README.md) | 16 | [Causal memory](2026-10-04-pi-agent-causal-memory/README.md) | 4 | 20 |
| 5–11 Oct | [Week 3 — SQLite WAL store, SWE-rebench evaluation](2026-10-11-week3-project-update/README.md) | 16 | [Contrastive episodic memory](2026-10-11-contrastive-episodic-memory/README.md) | 4 | 20 |
| 12–18 Oct | [Week 4 — subsystem hooks, in-flight backtracking](2026-10-18-week4-project-update/README.md) | 16 | [Counterfactual learning](2026-10-18-mathematical-counterfactual-learning/README.md) | 4 | 20 |
| 19–25 Oct | [Week 5 — clean E1–E7 ablation, leakage audit](2026-10-25-week5-project-update/README.md) | 16 | [Novelty dampening](2026-10-25-novelty-dampening/README.md) | 4 | 20 |
| 26–31 Oct | [Week 6 — Carry the Couch Milestone 1, physics verification](2026-10-31-week-6-project-update/README.md) | 16 | [Deep Sets in MARL](2026-10-31-deep-sets/README.md) | 4 | 20 |
| 2–8 Nov | [Week 7 — Carry the Couch Milestone 2: layout ladder, baselines, MAPPO pipeline](2026-11-08-week-7-project-update/README.md) | 16 | [RL Foundations](2026-11-08-rl-foundations/README.md) | 4 | 20 |
| 9–15 Nov | [Week 8 — rebuilding MAPPO over runs v1–v12](2026-11-15-week-8-project-update/README.md) | 16 | [MAPPO](2026-11-15-mappo/README.md) | 4 | 20 |
| 16–22 Nov | [Week 9 — v13 L1 target, frozen-weights baseline, lidar (v15)](2026-11-22-week-9-project-update/README.md) | 16 | [LiDAR](2026-11-22-lidar/README.md) | 4 | 20 |
| 23–29 Nov | [Week 10 — solid walls, route reward, v16, zero-shot team-size transfer](2026-11-29-week-10-project-update/README.md) | 16 | [Zero-shot, few-shot and streaming RL](2026-11-29-zero-few-streaming-rl/README.md) | 4 | 20 |
| 30 Nov – 6 Dec | [Week 11 — Milestone 3 close-out (3D demo, role analysis) and the first step of a production simulation service](2026-12-06-week-11-project-update/README.md) | 15 | [KubeRay](2026-12-06-kuberay/README.md) | 5 | 20 |
| 7–13 Dec | [Week 12 — Phase 1 of the production simulation service: job queue, Ray execution, live 3D web page, containers](2026-12-13-week-12-project-update/README.md) | 15 | [Ray autoscaler](2026-12-13-ray-autoscaler/README.md) | 5 | 20 |
| 14–20 Dec | [Week 13 — Phase 2 of the production simulation service: Kubernetes, autoscaling, monitoring, load test, one-command checks](2026-12-20-week-13-project-update/README.md) | 15 | [Prometheus](2026-12-20-prometheus/README.md) | 5 | 20 |
| 21–27 Dec | [Week 14 — own repository with checks on every pull request, complete web page, AWS base, new finance research project](2026-12-27-week-14-project-update/README.md) | 15 | [AWS services](2026-12-27-aws-services/README.md) | 5 | 20 |
| **To date** | | **220** | | **60** | **280** |

**Eng. hrs** is engineering and research on the memory architectures and multi-agent physics simulations. **Reporting hrs** is the weekly progress report, explainer production, documentation and, in weeks 11 to 14, the Frictional tool audit.

Evidence for each week's work (reports, videos, Frictional logs) is in [README.md](README.md).

## Weekly breakdown

### Week 1 · 21–27 Sep

| Activity | Hours | Record / artifact |
|---|---|---|
| Deconstruct Pi agent architecture, event loop, and pre-tool execution hooks | 4 | [Architecture deconstruction](2026-09-27-week1-project-update/README.md#41-the-pi-agent-event-loop) |
| Define experimental parameters, context window limits, and 5-seed evaluation plan | 4 | [Parameter definition](2026-09-27-week1-project-update/README.md#42-experimental-parameter-definition) |
| Draft initial memory scoping and 5-phase engineering roadmap for frozen LLMs | 4 | [Memory scoping roadmap](2026-09-27-week1-project-update/README.md#6-generated-deliverables--output-artifacts) |
| Inspect Pi codebase packages (`ai`, `agent`, `coding-agent`, `tui`) and verify local build | 4 | [Codebase inspection](2026-09-27-week1-project-update/README.md#3-codebase-architecture--file-manifest) |
| Weekly progress reports and explainer adaptation | 2 | [Progress report & beat sheet](2026-09-27-week1-project-update/beat_sheet.json) |
| Organize links and documentation | 2 | [Evidence index](2026-09-27-week1-project-update/README.md) |
| **Total** | **20** | **16 engineering + 4 reporting hours** |

### Week 2 · 28 Sep – 4 Oct

| Activity | Hours | Record / artifact |
|---|---|---|
| Establish Phase 0 isolated environment and permanent logging sandbox under `pi_test/iacon_pi/` | 4 | [Phase 0 Sandbox](2026-10-04-week2-project-update/README.md#1-executive-summary--engineering-scope) · [Module Manifest](2026-10-04-week2-project-update/README.md#3-codebase-architecture--file-manifest) |
| Formalize 6-paradigm cognitive memory taxonomy and comparative dimensions against Pi baseline | 4 | [Comparative Architecture](2026-10-04-week2-project-update/README.md#41-pi-baseline-vs-proposed-memory-architectures) · [Master Document](2026-10-04-week2-project-update/Episodic%20and%20Causal%20Memory%20Architectures.docx) |
| Scope 3 Episodic Memory designs: Contrastive Pairs ($\tau^+/\tau^-$), Subtask Milestone DAGs, and Closed-Loop Retrieval | 4 | [Episodic Architecture](2026-10-04-week2-project-update/README.md#41-pi-baseline-vs-proposed-memory-architectures) · [Episodic Spec](2026-10-04-week2-project-update/Episodic%20and%20Causal%20Memory%20Architectures.docx) |
| Scope 3 Causal Memory designs: SCM Dependency Graphs, Interventional Pruning ($P(Y \mid do(X))$), and Failure-Repair Graphs | 4 | [Causal Architecture](2026-10-04-week2-project-update/README.md#41-pi-baseline-vs-proposed-memory-architectures) · [Causal Spec](2026-10-04-week2-project-update/Episodic%20and%20Causal%20Memory%20Architectures.docx) |
| Weekly progress reports and explainer adaptation | 2 | [Progress report & beat sheet](2026-10-04-week2-project-update/beat_sheet.json)  |
| Organize links, evidence indexing, and documentation | 2 | [Evidence index](2026-10-04-week2-project-update/README.md) · [Deliverables](2026-10-04-week2-project-update/README.md#6-generated-deliverables--output-artifacts) |
| **Total** | **20** | **16 engineering + 4 reporting hours** |


### Week 3 · 5–11 Oct

| Activity | Hours | Record / artifact |
|---|---|---|
| Build and validate deterministic algorithmic Python test harness across 5 pinned seeds | 4 | [Deterministic harness](2026-10-11-week3-project-update/README.md#1-executive-summary--engineering-scope) |
| Implement high-performance SQLite WAL memory store with transactional CRUD and conflict pruning | 4 | [SQLite WAL memory store](2026-10-11-week3-project-update/README.md#1-executive-summary--engineering-scope) |
| Ingest Nebius SWE-rebench trajectories and execute 3-arm comparative evaluations | 4 | [Multi-arm evaluation](2026-10-11-week3-project-update/README.md#41-multi-arm-benchmark-design) |
| Diagnose semantic embedding similarity trap and formulate counterfactual re-architecture | 4 | [Embedding trap analysis](2026-10-11-week3-project-update/README.md#42-benchmark-configuration-matrix) |
| Weekly progress reports and explainer adaptation | 2 | [Progress report & beat sheet](2026-10-11-week3-project-update/beat_sheet.json) |
| Organize links and documentation | 2 | [Evidence index](2026-10-11-week3-project-update/README.md) |
| **Total** | **20** | **16 engineering + 4 reporting hours** |

### Week 4 · 12–18 Oct

| Activity | Hours | Record / artifact |
|---|---|---|
| Mathematical formalization of counterfactual divergence and pivot step ($k^*$) | 4 | [Mathematical formulation](2026-10-18-week4-project-update/README.md#1-executive-summary--engineering-scope) |
| Implement Pi subsystem lifecycle hooks and in-flight backtrack buffers | 4 | [Subsystem hooks](2026-10-18-week4-project-update/README.md#41-in-flight-step--backtrack-tracking-architecture) |
| Develop true online autonomous harvesting of divergent pivot steps | 4 | [Autonomous harvesting](2026-10-18-week4-project-update/README.md#1-executive-summary--engineering-scope) |
| Ingest 40 OpenHands trajectories and run 3-arm benchmark in swe-rigrous-eval | 4 | [Benchmark suite](2026-10-18-week4-project-update/README.md#43-the-40-trajectory-benchmark-suite-matrix) |
| Weekly progress reports and explainer adaptation | 2 | [Progress report & beat sheet](2026-10-18-week4-project-update/beat_sheet.json) |
| Organize links and documentation | 2 | [Evidence index](2026-10-18-week4-project-update/README.md) |
| **Total** | **20** | **16 engineering + 4 reporting hours** |

### Week 5 · 19–25 Oct

| Activity | Hours | Record / artifact |
|---|---|---|
| Investigate evaluation leakage and implement ground-truth isolation | 4 | [Leakage audit](2026-10-25-week5-project-update/README.md#1-executive-summary--engineering-scope) |
| Design 5-phase applicability filtering and novelty dampening mechanism | 4 | [Phase architecture](2026-10-25-week5-project-update/README.md#42-execution-phase-retrieval-matrix) |
| Execute and evaluate clean E1–E7 ablation matrix (N=200 tasks) | 5 | [Ablation matrix](2026-10-25-week5-project-update/README.md#41-the-e1e7-clean-ablation-matrix--experimental-analysis) |
| Formalize McNemar's paired test and compute statistical significance | 3 | [Statistical protocol](2026-10-25-week5-project-update/README.md#44-statistical-significance-protocol-mcnemars-paired-test) |
| Weekly progress reports and explainer adaptation | 2 | [Progress report & beat sheet](2026-10-25-week5-project-update/beat_sheet.json) |
| Organize links and documentation | 2 | [Evidence index](2026-10-25-week5-project-update/README.md) |
| **Total** | **20** | **16 engineering + 4 reporting hours** |

### Week 6 · 26–31 Oct

| Activity | Hours | Record / artifact |
|---|---|---|
| Implement 2D multi-body planar physics in VMAS (`src/env/couch_transport.py`) | 4 | [Simulation physics](2026-10-31-week-6-project-update/README.md#41-simulation-architecture--physical-mechanics) |
| Integrate Deep Sets pooling and private stochastic symmetry-breaking noise | 4 | [Coordination architecture](2026-10-31-week-6-project-update/README.md#observation-space-24d) |
| Author unit test suite (Tests 1–6) including coupled differential thrust/rotation | 4 | [Verification suite](2026-10-31-week-6-project-update/README.md#43-verification-suite--test-results) |
| Design 6-category action taxonomy and integrate `ActionTracker` bout metrics | 4 | [Action diagnostics](2026-10-31-week-6-project-update/README.md#actiontracker-diagnostics) |
| Weekly progress reports and Deep Sets explainer adaptation | 2 | [Progress report & beat sheet](2026-10-31-week-6-project-update/beat_sheet.json) |
| Organize links and documentation (`PROJECT_PLAN`, `Phases`, `Self_Notes`) | 2 | [Evidence index](2026-10-31-week-6-project-update/README.md) |
| **Total** | **20** | **16 engineering + 4 reporting hours** |

### Week 7 · 2–8 Nov

| Activity | Hours | Record / artifact |
|---|---|---|
| Build the layout ladder L1–L5 with solid wall obstacles, wall-collision penalty and layout tests | 3 | [Layout ladder](2026-11-08-week-7-project-update/README.md#41-layout-ladder-levels-15) |
| Implement the heuristic baseline and fix the privileged scripted controller; run the 50-seed benchmark | 3 | [Baselines](2026-11-08-week-7-project-update/README.md#42-baselines) |
| Study RL foundations and policy gradients; build the shared Deep Sets actor-critic, buffer, PPO update and curriculum trainer (46 tests) | 6 | [MAPPO model](2026-11-08-week-7-project-update/README.md#43-shared-policy-mappo-model) · [Training stack](2026-11-08-week-7-project-update/README.md#44-training-stack-and-curriculum) |
| Fix the reward hacking, run `mappo_ladder_s0`, diagnose the failure and runtime, and review the setup | 4 | [Training run](2026-11-08-week-7-project-update/README.md#46-training-run-mappo_ladder_s0) · [Setup review](2026-11-08-week-7-project-update/README.md#47-setup-review) |
| Weekly progress reports and explainer adaptation | 2 | [Progress report & beat sheet](2026-11-08-week-7-project-update/beat_sheet.json) · [RL Foundations](2026-11-08-rl-foundations/README.md) |
| Organize links and documentation | 2 | [Evidence index](2026-11-08-week-7-project-update/README.md) |
| **Total** | **20** | **16 engineering + 4 reporting hours** |

### Week 8 · 9–15 Nov

| Activity | Hours | Record / artifact |
|---|---|---|
| Study the Milestone 2 code line by line (observation, masking, sorting) and write the code reference; review the first run | 3 | [Concepts studied](2026-11-15-week-8-project-update/README.md#concepts-studied) · [First-run review](2026-11-15-week-8-project-update/README.md#41-reviewing-the-first-run) |
| Implement the first-run fixes (gated contact bonus, noise floor, parallel seeds) and run v1–v4 | 3 | [Changes before v1](2026-11-15-week-8-project-update/README.md#42-changes-before-v1) · [Runs v1–v4](2026-11-15-week-8-project-update/README.md#43-runs-v1v4-3-seeds-each-2-agents) |
| Diagnose stalled episodes, add the positioning reward and spawn fixes, and run v5–v12 | 6 | [Stall diagnosis](2026-11-15-week-8-project-update/README.md#44-stall-diagnosis) · [Runs v5–v12](2026-11-15-week-8-project-update/README.md#45-runs-v5v12) |
| Same-test comparison on 900 episodes, the team-size test with 3–12 agents, and the results report | 4 | [Same-test comparison](2026-11-15-week-8-project-update/README.md#46-same-test-comparison-on-l1-900-episodes) · [Team-size test](2026-11-15-week-8-project-update/README.md#47-team-size-test) |
| Weekly progress reports and explainer adaptation | 2 | [Progress report & beat sheet](2026-11-15-week-8-project-update/beat_sheet.json) · [MAPPO](2026-11-15-mappo/README.md) |
| Organize links and documentation | 2 | [Evidence index](2026-11-15-week-8-project-update/README.md) |
| **Total** | **20** | **16 engineering + 4 reporting hours** |

### Week 9 · 16–22 Nov

| Activity | Hours | Record / artifact |
|---|---|---|
| Break down v12's failures and design v13 (tolerance curriculum, precision reward, goal hold, value-target normalisation) | 3 | [Failure breakdown](2026-11-22-week-9-project-update/README.md#41-failure-breakdown-of-v12-900-episodes) · [v13 design](2026-11-22-week-9-project-update/README.md#42-v13-design) |
| Train v13, run the leakage check and the hidden-seed test | 4 | [v13 results](2026-11-22-week-9-project-update/README.md#43-v13-results-same-900-episode-test-as-v12) |
| Step 0 fixes, couch calibration, frozen-weights baseline (L1–L5 × N = 1–12) and the L3 bug diagnosis | 5 | [Step 0 and calibration](2026-11-22-week-9-project-update/README.md#44-step-0-fixes-and-couch-calibration) · [Baseline](2026-11-22-week-9-project-update/README.md#45-frozen-weights-baseline-20-kg) · [L3 bug](2026-11-22-week-9-project-update/README.md#46-l3-corridor-bug) |
| Implement lidar and mixed-layout training, train v15, and analyse the L1 steering failure (65 tests) | 4 | [v15](2026-11-22-week-9-project-update/README.md#47-v15-lidar-and-mixed-layout-training) |
| Weekly progress reports and explainer adaptation | 2 | [Progress report & beat sheet](2026-11-22-week-9-project-update/beat_sheet.json) · [LiDAR](2026-11-22-lidar/README.md) |
| Organize links and documentation | 2 | [Evidence index](2026-11-22-week-9-project-update/README.md) |
| **Total** | **20** | **16 engineering + 4 reporting hours** |

### Week 10 · 23–29 Nov

| Activity | Hours | Record / artifact |
|---|---|---|
| Solvability check, discovery of the passable walls, solid walls and per-layout time limits | 1 | [Passable walls](2026-11-29-week-10-project-update/README.md#41-solvability-check-the-walls-were-passable) · [Solid walls](2026-11-29-week-10-project-update/README.md#42-solid-walls-and-longer-time-limits) |
| Route-based progress reward and the v16 design: warm start with zero-weight lidar inputs, staged layouts (91 tests) | 6 | [Route reward](2026-11-29-week-10-project-update/README.md#43-route-based-progress-reward) · [v16 design](2026-11-29-week-10-project-update/README.md#44-v16-design) |
| Train v16 (3 seeds) and diagnose the L2 failures | 5 | [v16 results](2026-11-29-week-10-project-update/README.md#45-v16-training-and-results) · [L2 diagnosis](2026-11-29-week-10-project-update/README.md#46-l2-diagnosis) |
| Zero-shot team-size sweeps (20 kg and 10 kg per agent) and baselines across team sizes | 4 | [Sweeps](2026-11-29-week-10-project-update/README.md#47-zero-shot-team-size-sweeps) · [Baselines](2026-11-29-week-10-project-update/README.md#48-baselines-across-team-sizes-27-nov) |
| Weekly progress reports and explainer adaptation | 2 | [Progress report & beat sheet](2026-11-29-week-10-project-update/beat_sheet.json) · [Zero-shot, few-shot and streaming RL](2026-11-29-zero-few-streaming-rl/README.md) |
| Organize links and documentation | 2 | [Evidence index](2026-11-29-week-10-project-update/README.md) |
| **Total** | **20** | **16 engineering + 4 reporting hours** |

### Week 11 · 30 Nov – 6 Dec

| Activity | Hours | Record / artifact |
|---|---|---|
| Check Milestone 3 against the project plan; build, publish and present the interactive 3D demo of v16 | 4 | [Milestone 3 status](2026-12-06-week-11-project-update/README.md#41-milestone-3-status) · [3D demo](2026-12-06-week-11-project-update/README.md#42-interactive-3d-demo-of-v16) |
| Role analysis of v16 across 40 layout × team-size cells; upload the project to the team repository | 2 | [Role analysis](2026-12-06-week-11-project-update/README.md#43-role-analysis) · [What was implemented](2026-12-06-week-11-project-update/README.md#what-was-implemented-this-week) |
| Deployment research, design brainstorm, choice of the production stack, and the full and quick-start plans | 7 | [Deployment research](2026-12-06-week-11-project-update/README.md#44-deployment-research) · [Stack and plan](2026-12-06-week-11-project-update/README.md#45-production-stack-and-phased-plan) |
| Build the simulation core (Phase 1, Step 1) with its tests and the speed test | 2 | [Simulation core](2026-12-06-week-11-project-update/README.md#46-simulation-core-phase-1-step-1) · [Speed test](2026-12-06-week-11-project-update/README.md#47-speed-test) · [Verification](2026-12-06-week-11-project-update/README.md#48-verification-suite) |
| Weekly progress reports and explainer adaptation | 2 | [Progress report & beat sheet](2026-12-06-week-11-project-update/beat_sheet.json) · [KubeRay](2026-12-06-kuberay/README.md) |
| Organize links and documentation | 2 | [Evidence index](2026-12-06-week-11-project-update/README.md) |
| Audit with the Frictional tool | 1 | [Frictional log](2026-12-06-week-11-project-update/FRICTIONAL.md) · [KubeRay Frictional log](2026-12-06-kuberay/FRICTIONAL.md) |
| **Total** | **20** | **15 engineering + 5 reporting hours** |

### Week 12 · 7–13 Dec

| Activity | Hours | Record / artifact |
|---|---|---|
| Plan and build step 2: job API, PostgreSQL queue, dispatcher, Ray actors and the reliability features | 5 | [Path of one job](2026-12-13-week-12-project-update/README.md#41-the-path-of-one-job) · [Job states](2026-12-13-week-12-project-update/README.md#42-job-states) · [Reliability features](2026-12-13-week-12-project-update/README.md#43-reliability-features-stage-i1) |
| Run the Docker-based tests, fix the Ray start-up problem, and work through the manual failure checks | 5 | [Failure testing](2026-12-13-week-12-project-update/README.md#44-failure-testing) · [Verification](2026-12-13-week-12-project-update/README.md#49-verification-suite) |
| Diagnose and fix the two queue bugs, with 2 new tests | 1 | [Queue bugs](2026-12-13-week-12-project-update/README.md#45-two-queue-bugs-fixed) |
| Build and check the live 3D web page | 3 | [Web page](2026-12-13-week-12-project-update/README.md#46-live-3d-web-page-step-3) |
| Put the service into six containers and run the final six-job check | 1 | [Containers](2026-12-13-week-12-project-update/README.md#47-containers-step-4) |
| Weekly progress reports and explainer adaptation | 2 | [Progress report & beat sheet](2026-12-13-week-12-project-update/beat_sheet.json) · [Ray autoscaler](2026-12-13-ray-autoscaler/README.md) |
| Organize links, documentation and audit with Frictional tool | 3 | [Evidence index](2026-12-13-week-12-project-update/README.md) |
| **Total** | **20** | **15 engineering + 5 reporting hours** |

### Week 13 · 14–20 Dec

| Activity | Hours | Record / artifact |
|---|---|---|
| Plan Phase 2 in four steps; set up the kind cluster with KubeRay and run its four checks | 5 | [Phase 2 status](2026-12-20-week-13-project-update/README.md#41-phase-2-status) · [Cluster](2026-12-20-week-13-project-update/README.md#42-the-cluster-step-1) |
| Move the whole service onto the cluster with one Helm chart, fix the memory and start-up problems, and confirm autoscaling | 4 | [Whole service](2026-12-20-week-13-project-update/README.md#43-the-whole-service-on-the-cluster-step-2) · [Two problems](2026-12-20-week-13-project-update/README.md#44-two-problems-found-in-the-first-run) · [Autoscaling](2026-12-20-week-13-project-update/README.md#45-autoscaling) |
| Set up Prometheus and the Grafana dashboard, write the k6 test, and run the smoke and load tests | 4 | [Monitoring](2026-12-20-week-13-project-update/README.md#46-monitoring-step-3) · [Load test](2026-12-20-week-13-project-update/README.md#47-load-test) |
| Build the one-command checks (`make ci`) and run all four checks | 2 | [Checks](2026-12-20-week-13-project-update/README.md#48-one-command-checks-step-4) |
| Weekly progress reports and explainer adaptation | 2 | [Progress report & beat sheet](2026-12-20-week-13-project-update/beat_sheet.json) · [Prometheus](2026-12-20-prometheus/README.md) |
| Organize links, documentation and audit with Frictional tool | 3 | [Evidence index](2026-12-20-week-13-project-update/README.md) |
| **Total** | **20** | **15 engineering + 5 reporting hours** |

### Week 14 · 21–27 Dec

| Activity | Hours | Record / artifact |
|---|---|---|
| Brainstorm the finance project, compare five research areas, scope the research question, and share the title with the project managers | 5 | [Finance project](2026-12-27-week-14-project-update/README.md#48-new-research-project-in-finance) |
| A3 part 1: build the model into the image, add S3 replay storage, make the images safer, run the Docker checks, and create and test the AWS base with Terraform | 5 | [Images and storage](2026-12-27-week-14-project-update/README.md#45-images-and-storage-a3-part-1) · [AWS base](2026-12-27-week-14-project-update/README.md#47-the-aws-base) |
| Finish the web page (episode tiles, job list, queue position) and add its automatic checks, including the browser test | 3 | [Web page](2026-12-27-week-14-project-update/README.md#43-the-complete-web-page-a1) · [Page checks](2026-12-27-week-14-project-update/README.md#44-automatic-checks-for-the-page-a2) |
| Move the project to its own repository, set up the GitHub checks, and fix the failing test | 1 | [Checks on GitHub](2026-12-27-week-14-project-update/README.md#42-checks-on-github) |
| Compare Render, Amplify and AWS, review costs, and approve the AWS plan | 1 | [Running on AWS](2026-12-27-week-14-project-update/README.md#46-running-on-aws-the-decisions) |
| Weekly progress reports and explainer adaptation | 2 | [Progress report & beat sheet](2026-12-27-week-14-project-update/beat_sheet.json) · [AWS services](2026-12-27-aws-services/README.md) |
| Organize links, documentation and audit with Frictional tool | 3 | [Evidence index](2026-12-27-week-14-project-update/README.md) |
| **Total** | **20** | **15 engineering + 5 reporting hours** |
