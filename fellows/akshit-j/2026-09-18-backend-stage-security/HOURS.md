# Weekly Hours: Backend Stage Environment Security

**Project:** MEDAS 2.0 — `medas-aggregation-backend` (dev / stage / master CI/CD)
**Report Week:** Sep 18, 2026
**Total Hours:** 22.5 hrs

---

## Weekly Hours Breakdown

| Category | Activity / Task Description | Hours |
|---|---|---:|
| **Meetings** | Monday General Meeting | 2.0 |
| **Meetings** | Thursday Aggregation & Audit Meeting | 2.0 |
| **Technical Research** | Studying Cloud Run IAM and ingress controls, Artifact Analysis container scanning, GitHub Environment protection rules and Cloud Monitoring log-based alerting for a production-like stage | 2.0 |
| **Security Review & Planning** | Reviewing the backend stage attack surface (secrets in use, public invoker access, open deploy branches, network exposure, missing alerting) and planning a layered, least-privilege security approach | 2.0 |
| **GitHub Environment Protection** | Configuring the backend `stage` Environment's protection rules (required reviewer, stage-only deployment branch) and checking that runs pause for approval and other branches are rejected | 2.5 |
| **Cloud Run Access Control** | Removing the `allUsers` invoker binding from `medas-aggregation-stage`, granting `roles/run.invoker` to the stage tester group, and verifying unauthenticated requests are refused | 2.5 |
| **Supply-Chain Scanning** | Enabling container scanning for the project and reviewing vulnerability occurrences on the latest stage backend image (Python runtime and dependencies) | 2.5 |
| **Network Ingress Restriction** | Setting the stage service's ingress to internal and verifying direct internet traffic is refused | 2.5 |
| **Monitoring & Alerting** | Creating the Cloud Monitoring 5xx error-rate alert policy and notification channel for the stage service and tuning its threshold and window | 2.5 |
| **Regression Validation** | Re-running a stage deploy and rollback through the protected Environment to confirm the pipeline still works with every control in place | 2.0 |
| **Total** | | **22.5** |

---
