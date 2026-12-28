# Weekly Report — Backfill: October 5 – 11, 2026

**Backfill.** Posted in the week of December 7, 2026, covering work done October 5 – 11, 2026. Written from that week's [hours record](../../weekly-hours/2026-10-05-weekly-hours.md) and the work folders it links.

**Name:** Likhith R.  
**Team / project:** YouTube team · Brutalist  
**Project manager:** Sanjana R.  
**Hours:** 24 · [weekly-hours/2026-10-05-weekly-hours.md](../../weekly-hours/2026-10-05-weekly-hours.md)  
**Presentation:** My project manager stated that presentations have not been required for this team to date.

## Summary

1. **Two explainer videos** (19 h), each in 16:9 (3840×2160) and native 9:16 (2160×3840): *Docker and Kubernetes for AI* and *API Gateways and Rate Limiting*.
2. **YouTube review-pipeline automation** (3 h).
3. **Meetings** (2 h).

## 1. Videos

| Video | Hours | Watch | Work folder | Proof |
|---|---:|---|---|---|
| Docker and Kubernetes for AI | 10 | [16:9](https://drive.google.com/file/d/1zq0usog23arKNvgwZs_FjeFiQj0CFyuR/view?usp=sharing) · [9:16](https://drive.google.com/file/d/1gy3LaEHyAwLriSqfzGCYNzEQ0ZXu5GcR/view?usp=sharing) | [2026-10-08-docker-and-kubernetes-for-ai/](../../2026-10-08-docker-and-kubernetes-for-ai/) | [Fact-check](../../2026-10-08-docker-and-kubernetes-for-ai/FACTCHECK.md) (signed off) · [Sources](../../2026-10-08-docker-and-kubernetes-for-ai/SOURCES.md) · [Script](../../2026-10-08-docker-and-kubernetes-for-ai/SCRIPT.md) · [Build log](../../2026-10-08-docker-and-kubernetes-for-ai/BUILD-LOG.md) · [Frictional log](../../2026-10-08-docker-and-kubernetes-for-ai/FRICTIONAL.md) |
| API Gateways and Rate Limiting | 9 | [16:9](https://drive.google.com/file/d/1qvLMdCVmZMtWk62elR9KDkrwJbkjMvNu/view?usp=sharing) · [9:16](https://drive.google.com/file/d/1MWy08GnwiHBl9dcZH8hre_m9s5HbZfkw/view?usp=sharing) | [2026-10-10-api-gateways-and-rate-limiting/](../../2026-10-10-api-gateways-and-rate-limiting/) | [Fact-check](../../2026-10-10-api-gateways-and-rate-limiting/FACTCHECK.md) (signed off) · [Sources](../../2026-10-10-api-gateways-and-rate-limiting/SOURCES.md) · [Evidence](../../2026-10-10-api-gateways-and-rate-limiting/evidence/) · [Script](../../2026-10-10-api-gateways-and-rate-limiting/SCRIPT.md) · [Build log](../../2026-10-10-api-gateways-and-rate-limiting/BUILD-LOG.md) · [Frictional log](../../2026-10-10-api-gateways-and-rate-limiting/FRICTIONAL.md) |

- **Docker and Kubernetes for AI.** A 60-second explainer on containerization for AI workloads: Docker packages a model with everything it needs so it runs the same anywhere, and Kubernetes runs many copies across machines, adding, replacing and balancing them as demand changes. Sources: Docker documentation, NVIDIA Container Toolkit documentation, Kubernetes documentation.
- **API Gateways and Rate Limiting.** A 60-second explainer on API gateways and rate limiting: one entry point in front of many services handles auth, routing and logging once, and rate limits (token bucket, sliding window) stop any one client from draining shared capacity. Sources: microservices.io API Gateway pattern, RFC 6585, RFC 2697, Cloudflare's rate-limiting write-up, Anthropic's rate-limit docs.

All videos are 12 beats, built with Brutalist (`ai-explainer`, `claude-hai`), narrated by an AI voice (Kokoro `am_onyx`). Each work folder's README has the full work report, the SHA-256 of each master and the commands to rebuild it.

## 2. Pipeline and other work

| Work | Hours | Evidence |
|---|---:|---|
| YouTube review-pipeline automation | 3 | — |
| Meetings | 2 | — |

## Records

- Hours: [weekly-hours/2026-10-05-weekly-hours.md](../../weekly-hours/2026-10-05-weekly-hours.md) · [all weeks](../../weekly-hours/README.md)
- Frictional logs: [Docker and Kubernetes for AI](../../2026-10-08-docker-and-kubernetes-for-ai/FRICTIONAL.md) · [API Gateways and Rate Limiting](../../2026-10-10-api-gateways-and-rate-limiting/FRICTIONAL.md) · [this report](FRICTIONAL.md)
- Fellow page: [likhith-r/README.md](../../README.md) · [all weekly reports](../README.md)
