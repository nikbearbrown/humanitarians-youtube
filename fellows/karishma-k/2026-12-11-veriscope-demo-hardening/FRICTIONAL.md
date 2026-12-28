# Friction Log — VeriScope Demo Hardening

**Project:** Madison — VeriScope  
**Week:** December 5–11, 2026

## Focus of the week

- Make the local demonstration repeatable.
- Add fast verification of the main API path.
- Document the current system and the work required for a client-ready product.

## What was tried and expected

- **Repeatable scenarios:** expected known examples to make the client walkthrough consistent.
- **Launcher and import fixes:** expected the API and dashboard to start from a predictable project structure.
- **Smoke tests:** expected quick checks to catch failures in health, scoring, and model-information paths before a demo.

## Points of resistance and response

### Startup depended on the execution location

- **What happened:** dashboard and API imports were sensitive to how the application was launched.
- **Response:** fixed project-root imports and added a repeatable launcher.
- **Evidence:** [commit abd2cd0](https://github.com/SKKarishma20/instagram-authenticity-tool/commit/abd2cd0) and [commit 7be99e0](https://github.com/SKKarishma20/instagram-authenticity-tool/commit/7be99e0).

### A successful demo needed fast verification

- **What happened:** manual clicking alone did not provide a repeatable pre-demo health check.
- **Response:** added three API smoke tests for health, scoring, and model scope.
- **Result:** all three tests passed on December 11.
- **Evidence:** [test file](https://github.com/SKKarishma20/instagram-authenticity-tool/blob/main/tests/test_smoke.py).

### Prototype status could be overstated without one source of truth

- **What happened:** capabilities, validation results, limitations, and future production work were spread across several files and discussions.
- **Response:** created a consolidated project-status document and production roadmap.
- **Evidence:** [PROJECT_STATUS.md](https://github.com/SKKarishma20/instagram-authenticity-tool/blob/main/PROJECT_STATUS.md).

## AI and other contributions

Codex assisted with implementation, testing, documentation structure, and the Humanitarians AI video workflow. I reviewed the project scope and retained the limitations that distinguish an offline risk-review prototype from a live fake-account detector.

## Understood now

- A demonstration should be reproducible, not dependent on manual setup memory.
- Smoke tests provide a readiness signal but do not replace deeper testing.
- Client-facing documentation must clearly separate completed prototype capabilities from production work.

## Still unresolved

- Approved production data source and permissions.
- Client-reviewed labels and threshold calibration.
- Secure hosting, authentication, monitoring, and deployment.
