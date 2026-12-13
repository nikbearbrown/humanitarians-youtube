# Weekly Hours: Two-Week Progress Review: MEDAS Dev Fix

**Project:** MEDAS 2.0 — backend deployment automation and MEDAS Dev backend fix
**Report Week:** Aug 17, 2026 - Aug 30, 2026
**Total Hours:** 45.0 hrs

---

## Weekly Hours Breakdown Aug 17, 2026 - Aug 23, 2026

| Category | Activity / Task Description | Hours |
|---|---|---:|
| **Meetings** | Monday General Meeting | 2.0 |
| **Meetings** | Thursday Aggregation & Audit Meeting | 2.0 |
| **Repository Setup** | Creating `TayyarH/medas-aggregation-frontend` and pushing the initial code (Aug 19) so the frontend CI/CD work could start | 2.5 |
| **Access Management** | Granting a teammate GCP dev project permissions and repository collaborator access | 1.5 |
| **Deployment Automation** | Dev setup for the backend: Docker image build and Cloud Run deploy triggered automatically when a git tag is created | 5.0 |
| **Frontend CI/CD Support** | Supporting the teammate's frontend Dockerfile and Cloud Run deploy workflow (landed Aug 20) | 3.5 |
| **Environment Planning** | Planning the dev and stage environments with Jiang | 3.0 |
| **Stage Planning** | Scoping the backend stage setup I take on next | 3.0 |
| **Total** | | **22.5** |

---

## Weekly Hours Breakdown Aug 24, 2026 - Aug 30, 2026

| Category | Activity / Task Description | Hours |
|---|---|---:|
| **Meetings** | Monday General Meeting | 2.0 |
| **Meetings** | Thursday Aggregation & Audit Meeting | 2.0 |
| **Incident Diagnosis** | Dev backend crash-looping (Service Unavailable on every request): checking secrets in Secret Manager, reading Cloud Run logs and the pymongo traceback | 4.0 |
| **Root Cause Analysis** | Tracing the crash to `MONGODB_URI` pointing at a terminated cluster, with `init_database()` running at import time | 2.0 |
| **Dev Database** | Creating a separate dev MongoDB with Prof. Tayyar Haitham and seeding it with example test data (no real patient data) | 3.5 |
| **Fix & Verification** | New `MONGODB_URI` secret version; verifying `/health` and `POST /auth/login` → 200 on Aug 27 | 2.0 |
| **Documentation** | Creating the MEDAS-docs repository for incidents and setup instructions; writing incident 01 | 3.0 |
| **Unblocking Testing** | Confirming the dev setup was usable again for Jiang's testing | 2.0 |
| **Next Steps** | Planning automated stage deploys for the backend | 2.0 |
| **Total** | | **22.5** |

---

**Two-week total:** 45.0 hrs
