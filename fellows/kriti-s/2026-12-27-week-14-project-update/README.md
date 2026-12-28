# Week 14: Carry the Couch Milestone 4 — Own Repository with Checks on Every Pull Request, a Complete Web Page, and the AWS Base; New Finance Research Project

- **Week:** 21 – 27 Dec 2026
- **Group:** RL Environment
- **Project:** Carry the Couch
- **Primary systems investigated:** GitHub Actions Checks, Live Job List and Episode Tiles, Types Generated from the API, ESLint, Vitest and Playwright, Replay Storage in S3, Terraform, AWS (S3, ECR, IAM), Offline Reinforcement Learning for Finance (project selection)
- **Code:** [KritiShahi/Carry-The-Couch](https://github.com/KritiShahi/Carry-The-Couch)
- **Progress video:** [Progress video](https://drive.google.com/file/d/1rq2tpUA4ZZVMXER2tz-G5NvSmm3hfVv4/view?usp=sharing). Correction: the video says the repository is private but now it is public.
- **Slides:** [Weekly update slides](slides.html)
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)
- **This week's explainer:** [AWS Services: What Each One Does](../2026-12-27-aws-services/README.md)
- **Beat sheet:** [beatsheet.md](beatsheet.md) · [beat_sheet.json](beat_sheet.json) · **Narration:** [script.md](script.md)

## Summary

The week moved **Carry the Couch** to its own repository, where GitHub now runs the same checks as `make ci` on every pull request. The first run failed on one test, a rounding error in the test and not in the service, and it was fixed the same day. The web page is now complete: every episode has its own tile, and a job list shows the latest 20 jobs, so any job can be opened and a new one started while another runs. The page also has its own checks, including a browser test that submits a real job. To prepare for AWS, the trained model was built into the image, replays can be stored in S3, and Terraform created the first **12 AWS resources**. `make ci` ended with **all 161 Python tests and 16 page tests passed**, none skipped. On 23 December, a new research project was also chosen in finance: **Risk-Constrained Offline Reinforcement Learning for Sequential Corporate Debt Restructuring**.

## 1. Executive Summary & Engineering Scope

Week 14 continues **Milestone 4**, the production infrastructure for the simulator, for the **Carry the Couch Together** project. It follows a new plan that finishes the remaining improvement stages (I2 to I7) and runs the service on AWS for testing. The week also selected the next research project, in finance (§4.8).

### Core Research Question
> **Can a team of homogeneous agents—sharing identical neural network weights, relying strictly on local perception, and lacking agent IDs or predefined roles—learn to cooperatively transport a heavy, couch-shaped load through tight obstacles and corridors, and does a shared policy trained with small teams ($N = 2\text{--}4$) generalize zero-shot to large swarms ($N = 8\text{--}12$) across procedural layouts without retraining?**

### Concepts studied
- **Checks on every pull request:** the same script runs on the Mac and on GitHub, so both give the same answer. A skipped test counts as a failure on GitHub, because a skipped check proves nothing.
- **Generated types:** the page's types come from the API's own description, so the two can't drift apart unnoticed.
- **Infrastructure as code:** Terraform describes the AWS resources in files, so they can be reviewed before they are created.
- **Access without stored keys:** GitHub gets permission to publish images through a role, not through a saved password or key. Explained in this week's [AWS services explainer](../2026-12-27-aws-services/README.md).
- **Offline RL under a risk limit:** learning a policy from past data only, while keeping the chance of a bad outcome below a set threshold.

### What was implemented this week
1. **Own repository and checks on GitHub.**
2. **Step A1, the complete page:** episode tiles, job list and queue position.
3. **Step A2, page quality:** generated types, ESLint, Vitest and one browser test.
4. **Step A3, part 1:** the model in the image, replays in S3, safer images and the AWS base.
5. **Finance project:** ideas compared, one chosen, and its title shared with the project managers.

---

## 3. Codebase Architecture & File Manifest

### New and changed files

```text
rl/
├── .github/workflows/ci.yml          # Checks on every pull request; builds the images after a merge
├── deploy/aws/
│   ├── base.sh                       # Creates the AWS base
│   └── base/                         # Terraform: data bucket, image repositories, GitHub's permission
├── service/
│   ├── replay_store.py               # Replays in a local folder or in S3
│   ├── api/app.py                    # New: GET /config and POST /jobs/{id}/focus; metrics on a private port
│   └── dispatcher/Dockerfile         # Builds the v16 model into the image and checks it
├── frontend/
│   ├── src/                          # New: EpisodeTiles, JobList, usePolled, api-types
│   ├── e2e/run.spec.ts               # Browser test
│   └── eslint.config.js · playwright.config.ts
├── scripts/
│   ├── api_types.sh                  # Generates the page's types from the API
│   └── ci.sh                         # Now also runs ESLint, Vitest and the browser test
├── tests/
│   ├── test_service_replay_store.py  # 4 tests
│   └── test_page_browser.py          # Runs the browser test against the real service
└── docs/
    ├── plan_i2_i7_aws.md             # The approved plan
    ├── decisions_a1.md               # Why the page works the way it does (local file)
    └── a3_part1_howto.md             # Run guide: images, storage and the AWS base
```

### Module Responsibilities

| Module | Responsibility |
|---|---|
| `.github/workflows/ci.yml` | Run every check on a pull request; after a merge, build the three images. |
| `frontend/src/` | Show the live run, one tile per episode, and the latest 20 jobs. |
| `service/replay_store.py` | Save finished replays to a local folder or an S3 bucket. |
| `deploy/aws/base/` | Describe the AWS resources that stay between test sessions. |

---

## 4. Technical Implementation Details

### 4.1 Status

| Step | What it adds | Status |
|---|---|---|
| Checks on GitHub | The same checks as `make ci`, on every pull request | Merged 25 Dec: [PR 1](https://github.com/KritiShahi/Carry-The-Couch/pull/1), [PR 2](https://github.com/KritiShahi/Carry-The-Couch/pull/2) |
| A1. Finish the page | Episode tiles, job list, queue position | Merged 27 Dec: [PR 3](https://github.com/KritiShahi/Carry-The-Couch/pull/3) |
| A2. Page quality | Generated types, ESLint, Vitest, one browser test | Merged 27 Dec: [PR 3](https://github.com/KritiShahi/Carry-The-Couch/pull/3) |
| A3 part 1. Images, storage, AWS base | Model in the image, replays in S3, safer images, Terraform | Pushed 27 Dec: [PR 4](https://github.com/KritiShahi/Carry-The-Couch/pull/4) (open) |

### 4.2 Checks on GitHub

The workflow runs the same checks as `make ci` on an ARM machine. First run, on 25 December:

| Check | Result |
|---|---|
| Lint, serving model, frontend, chart | Passed |
| Project tests | All 91 passed |
| Service tests | 55 passed, 1 failed |

- **Cause:** the test expected exactly 7.5 seconds and got 7.4999999999999964, a tiny rounding error. The service itself was correct.
- **Fix:** the test now rounds before comparing. The pull request was merged the same evening.


### 4.3 The Complete Web Page (A1)

- **Episode tiles:** each episode is shown as running, succeeded or failed. Clicking a running one switches the live view to it.
- **Job list:** the latest 20 jobs, with status, queue position or result. Clicking a job opens it, and a new job can be started while another runs.
- **Limits from the API:** the page reads them from `GET /config` instead of keeping its own copy.
- **Live connections:** checked every 15 seconds, and a viewer who leaves a waiting job is released.


### 4.4 Automatic Checks for the Page (A2)

- **Types:** generated from the API.
- **ESLint:** found two mistakes in how the page updates its state. Both are fixed.
- **Browser test:** opens the page, submits a job, checks that it moves and checks the result, with the real database, dispatcher and Ray.
- **Versions:** TypeScript 5.9 and Node 24, because the newer TypeScript didn't work with these tools yet.

### 4.5 Images and Storage (A3, Part 1)

| Part | Change |
|---|---|
| Model | Built into the Ray image. The build stops if it isn't the expected v16 policy |
| Replays | Kept in a folder, as before, or in S3. If a replay can't be saved, the job still succeeds |
| API metrics | Moved to a private port, so `/api/metrics` is no longer open to visitors |
| API and page images | Run as a normal user and can't change their own files |

| Check on 27 December | Result |
|---|---|
| `make ci` | `CI PASSED`: all 161 Python tests and 16 page tests, none skipped |
| `/api/metrics` from outside | `404`, as intended |
| Metrics on the private port | Working. The first try was refused; after another try it worked |
| Model inside the image | Found |

### 4.6 Running on AWS: the Decisions

Render, AWS Amplify and AWS were compared as places to run the service. Amplify could host only the web page.

| Question | Decision |
|---|---|
| How to run on AWS | A Kubernetes cluster (EKS), created for each test session and deleted afterwards |
| Database and Valkey | Inside the cluster |
| Order of work | Essentials first, then the first AWS session, then the rest |

**Cost was the main reason.** A cluster that is always on was estimated at about $375 to $440 a month before tax, and a four-hour session at about $2 to $2.50 plus some extra AWS fees.

### 4.7 The AWS Base

- **Created with Terraform:** 12 resources, including a private data bucket, three image repositories and permission for GitHub to publish images. None are charged by the hour; only storage costs money.
- **Sign-in:** a separate IAM user is used instead of the root account, and no access keys are stored on the Mac.
- **Bucket test:** a test file was written, read and removed successfully.

### 4.8 New Research Project in Finance

On 23 December, ideas for the next project were brainstormed with ChatGPT, in three steps:

1. **Broad search:** ideas for RL in finance, from trading and portfolio management to insurance, corporate finance, compliance and trade finance.
2. **Comparison of five related areas:** debt restructuring, bankruptcy resolution, distressed debt management, corporate turnaround and debt collection. Debt collection already had several RL studies, while little direct RL work was found on debt restructuring.
3. **Scoping one question:** how to restructure a company's debt so that creditors recover more while the risk of a later default stays limited.

The comparison is ChatGPT's own assessment of the papers it found, not a systematic literature review. The final title was shared with the project managers:

> **Risk-Constrained Offline Reinforcement Learning for Sequential Corporate Debt Restructuring**

**Research question:** Can an offline, risk-constrained RL agent learn adaptive corporate debt restructuring policies that maximize the discounted present value of creditor recovery while maintaining the probability of subsequent corporate default below a specified risk threshold?

**Research objectives:**
1. Develop a financial simulation environment calibrated using historical corporate financial statements, bankruptcy records and macroeconomic data.
2. Formulate sequential debt restructuring as a constrained Markov decision process.
3. Benchmark conventional RL and offline RL algorithms for restructuring optimization.
4. Develop a risk-constrained policy that balances creditor recovery with corporate survival.
5. Evaluate the learned policies under economic shocks, unseen companies and alternative restructuring scenarios.

**Expected outcome:** a reproducible RL framework that identifies state-dependent restructuring strategies and quantifies the trade-off between creditor recovery and future default risk.

---

## 5. Execution Guide & Reproducibility

### 1. All Checks
```bash
make ci           # linter, all tests, page checks, browser test and chart. Needs Docker running
```

### 2. The Service with the New Images
```bash
docker compose up --build -d      # then open http://localhost:8080
curl -s -o /dev/null -w '%{http_code}\n' http://localhost:8080/api/metrics   # 404: the metrics are private
docker compose down               # keeps the jobs and the replays
```

### 3. The AWS Base
```bash
# Needs the AWS command line, Terraform and an IAM user. Follow docs/a3_part1_howto.md
make aws-base
```

---

## 6. Generated Deliverables & Output Artifacts

1. **Repository:** [KritiShahi/Carry-The-Couch](https://github.com/KritiShahi/Carry-The-Couch), with the nine earlier commits of the project folder kept.
2. **Checks:** `.github/workflows/ci.yml`, `scripts/ci.sh`, `scripts/api_types.sh`.
3. **Web page:** `frontend/src/`, `frontend/e2e/run.spec.ts`.
4. **Storage and images:** `service/replay_store.py`, `service/dispatcher/Dockerfile`, `service/api/Dockerfile`, `frontend/Dockerfile`.
5. **AWS base:** `deploy/aws/base/`, `deploy/aws/base.sh`.
6. **Documents:** `docs/plan_i2_i7_aws.md`, `docs/a3_part1_howto.md`, and `docs/decisions_a1.md` (local file).
7. **Finance project:** title, research question, objectives and expected outcome (§4.8).

## Attribution and Contribution

Work by Kriti S.: weekly results structured into a 12-beat update (`claude-liam-couch-week-fourteen`), narration reviewed and approved with pauses kept, voiced via Kokoro `am_onyx` (Liam in for Kriti). Direction and review by Kriti S.: moving the project to its own repository; choosing EKS for each test session, the database inside the cluster and the order of work; choosing the TypeScript and Node versions; deciding to do the AWS work together with A3; trying the page; running the Docker checks and creating the AWS base; and choosing the finance project and sharing it with the project managers. AI assistance: the workflow, the page, the checks, the storage code, the Terraform files and the run guides were produced in Claude Code working sessions that I directed and reviewed. ChatGPT was used to brainstorm the finance project.
