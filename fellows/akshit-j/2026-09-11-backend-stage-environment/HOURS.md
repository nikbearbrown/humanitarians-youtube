# Weekly Hours: Backend Stage Environment and MEDAS-docs

**Project:** MEDAS 2.0 — `medas-aggregation-backend` (dev / stage / master CI/CD)
**Report Week:** Sep 11, 2026
**Total Hours:** 23.0 hrs

---

## Weekly Hours Breakdown

| Category | Activity / Task Description | Hours |
|---|---|---:|
| **Meetings** | Monday General Meeting | 2.0 |
| **Meetings** | Thursday Aggregation & Audit Meeting | 2.0 |
| **Planning & Design** | Reviewing the tag-driven `deploy.yaml` / `rollback.yaml` routing and the Workload Identity provider's repository-scoped trust to plan stage provisioning inside the shared GCP project `medas-499121` | 1.5 |
| **GCP Infrastructure Provisioning** | Creating and verifying the dedicated `medas-aggregation-stage` Artifact Registry repository (us-east1), isolated from dev's images | 1.5 |
| **Secrets & Data Isolation** | Adding a stage-only database secret in Secret Manager pointing at the stage MongoDB Atlas cluster, and confirming a stage deploy cannot resolve dev's database secret in the shared project | 2.0 |
| **GitHub Environment Configuration** | Creating the `stage` GitHub Environment (WIF secrets; `REPOSITORY`, `SERVICE`, `LOG_LEVEL` and shared variables) and diffing it against dev before the first run | 1.5 |
| **Deployment Validation** | First `stage-v0.1.0` tag deploy end to end (environment resolution, build and push, Cloud Run deploy), Cloud Run invoker binding for public access, and `/health` verification | 2.5 |
| **Rollback Validation** | Running `rollback.yaml` against `stage-v0.1.0` with `environment: stage`: tag-prefix validation, image-existence check, redeploy without rebuild | 1.5 |
| **Documentation — Architecture** | Mapping MEDAS components, repositories and ownership in `architecture-and-repo-landscape.md`, including which code is live versus the new CI/CD repos | 2.5 |
| **Documentation — Setup Guides** | Writing the step-by-step GCP environment guide (APIs, Artifact Registry, service account roles, WIF, Secret Manager, GitHub Environments, verification, troubleshooting) and the MongoDB Atlas environment guide | 3.0 |
| **Documentation — How-To & Incidents** | Writing the `mongodump`/`mongorestore` seeding how-to with safety notes, and incident reports 01 (stale MongoDB URI) and 02 (index name mismatch) | 2.0 |
| **Documentation — Roadmap** | Building the living `pending-items-roadmap.md` (code, GCP, Atlas, data strategy, consolidation) and setting next steps | 1.0 |
| **Total** | | **23.0** |

---
