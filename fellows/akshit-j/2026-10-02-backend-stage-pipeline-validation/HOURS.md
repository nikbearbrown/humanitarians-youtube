# Weekly Hours: Backend Stage Pipeline Validation

**Project:** MEDAS 2.0 — `medas-aggregation-backend` (dev / stage / master CI/CD)
**Report Week:** Sep 19, 2026 - Oct 02, 2026
**Total Hours:** 45.0 hrs

---

## Weekly Hours Breakdown Sep 19, 2026 - Sep 25, 2026

| Category | Activity / Task Description | Hours |
|---|---|---:|
| **Meetings** | Monday General Meeting | 2.0 |
| **Meetings** | Thursday Aggregation & Audit Meeting | 2.0 |
| **Technical Research** | Studying GitHub Actions run logs and step output, and Cloud Run revision logs, as the evidence for validating a deployment step by step | 2.0 |
| **Release Preparation** | Reviewing what goes into the first stage release, confirming the `stage` Environment's variables and secrets, and choosing the `stage-v1.0.0` tag | 2.0 |
| **First Stage Release** | Pushing `stage-v1.0.0`, passing the required-reviewer approval gate, and following the setup and deploy jobs through to completion | 2.5 |
| **Step Validation — Authentication** | Confirming the Workload Identity token exchange and the service account used by the run | 2.0 |
| **Step Validation — Build** | Confirming the Docker build used the stage settings and produced the expected image tag | 2.5 |
| **Step Validation — Push** | Confirming the image landed in `medas-aggregation-stage` and reviewing its vulnerability scan results | 2.5 |
| **Step Validation — Deploy** | Confirming the new Cloud Run revision took traffic, secrets were mounted and the stage database was reachable | 3.0 |
| **Post-Deploy Smoke Checks** | Checking `/health` and core API endpoints on stage, and confirming the 5xx alert stayed quiet | 2.0 |
| **Total** | | **22.5** |

---

## Weekly Hours Breakdown Sep 26, 2026 - Oct 2, 2026

| Category | Activity / Task Description | Hours |
|---|---|---:|
| **Meetings** | Monday General Meeting | 2.0 |
| **Meetings** | Thursday Aggregation & Audit Meeting | 2.0 |
| **Technical Research** | Studying Cloud Run revisions and traffic handling to understand exactly what a rollback changes | 2.0 |
| **Rollback Validation** | Running `rollback.yaml` against `stage-v1.0.0` with `environment: stage` through the approval gate, and confirming a redeploy without rebuild | 2.5 |
| **Rollback Verification** | Checking revision history, traffic on the redeployed revision and `/health` after the rollback | 2.5 |
| **Rollback Error-Case Testing** | Testing a wrong-environment tag and a never-built version, and confirming both fail early with clear errors | 2.0 |
| **End-to-End Stage Check** | Confirming the stage frontend calls the stage backend and the backend reads only the stage database, with no dev resources in the path | 3.0 |
| **Validation Checklist** | Writing down the step-by-step release check (what to confirm at auth, build, push, deploy and after deploy) so every later release is checked the same way | 2.5 |
| **Production Environment Planning** | Planning the master environment from the stage setup: project, registry, GitHub Environment, security controls and first release | 4.0 |
| **Total** | | **22.5** |

---

**Two-week total:** 45.0 hrs
