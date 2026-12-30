# Week 17: CI/CD Pipelines & Automated Smoke Testing for Production AI

**Series:** STEM AI Explainer
**Runtime target:** 2:45
**Format:** 3840 × 2160 (4K UHD), 24 fps. Dual Render: 16:9 AND 9:16.

### SCENE 1 — HOOK
**VISUAL** — Ground fill. A developer pushes a tiny one-line config change on Friday afternoon. A green "Works on My Machine" sticker peels off to reveal a burning production dashboard.
**ON SCREEN:** `WORKS ON MY MACHINE ≠ PRODUCTION READY`
**VO:**
Hi, I am Onkar Bhujbal. "It works on my machine" is the most expensive sentence in software engineering. In AI systems—where one stray Windows package, a broken environment variable, or a missing `/metrics` route can silently blind your monitoring—manual testing does not scale. Today, we are breaking down CI/CD Pipelines and Automated Smoke Testing for production AI.

### SCENE 2 — WHAT CONTINUOUS INTEGRATION (CI) ACTUALLY DOES
**VISUAL** — A Pull Request slides onto a conveyor belt inside a clean cloud factory (`Ubuntu Runner`). It passes through three automated gates: `1. Build Containers` → `2. Boot & Wait for Healthy` → `3. Run Smoke Tests`.
**VO:**
Continuous Integration—or CI—means every single code change is automatically built and tested on a fresh, neutral server before it is allowed to merge. Because the CI runner starts from zero with no cached laptop quirks, it instantly catches missing dependencies, broken Dockerfiles, and OS mismatches before users ever see them.

### SCENE 3 — UNIT TESTS VS. BLACK-BOX SMOKE TESTS
**VISUAL** — Split screen. Left: `Unit Test` inspecting a single gear on a workbench (fast, mocked). Right: `Smoke Test` turning the ignition key on the fully assembled car (`Nginx` → `FastAPI` → `Redis` → `SQLite`).
**VO:**
Unit tests check isolated Python functions in milliseconds, usually with fake mocked databases. They are essential—but they cannot tell you if Nginx is misrouting `/api/`, or if your container fails to boot. Black-box smoke tests boot the real containers and send live HTTP requests through the front door, proving the entire system actually works together.

### SCENE 4 — FAIL-FAST QUALITY GATES
**VISUAL** — A broken commit hits Gate 3 (`GET /metrics -> 404`). A red stop bar drops down, blocking the merge button and printing the container logs directly onto the Pull Request.
**VO:**
When a smoke test fails, CI becomes an automatic safety gate. The merge is blocked, logs are captured on the spot, and broken code never reaches production.

### SCENE 5 — SCAFFOLDED TASK & CLOSE
**VISUAL** — Hard cut to mono text.
`TASK: Automate your verification, not just your deployment.`
**VO:**
Build clean, test the live stack, and let CI guard your main branch.
Liam, for Onkar Bhujbal and Humanitarians AI.