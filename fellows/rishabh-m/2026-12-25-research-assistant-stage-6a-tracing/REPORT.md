# Stage 6A — tracing and logs: why an answer was slow or wrong, without re-running it

**Week:** 21–25 Dec 2026 · commit days Dec 22 · Dec 23
**Project:** AI Research Assistant — production RAG over arXiv papers
**Repository:** https://github.com/RishabhHM/AI-Research-Assistant
**Evidence of commit:** [`d263bfe`](https://github.com/RishabhHM/AI-Research-Assistant/commit/d263bfee79af89f039e4311614556f6cdf9cd3c5)

- **Drive:** https://drive.google.com/drive/folders/1nRO8jVtkJRe2BVJ43S521z9sjgp0z_pC
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)
- **Video:** `research-assistant-part-15.mp4` (16:9, 6:59) · `short/research-assistant-part-15-short.mp4` (9:16, 0:59) — *backfilled video*
- **Previous:** [Stage 5B](../2026-12-18-research-assistant-stage-5b-streaming-quality/)

## What this stage was for

Stage 6 answers "why was that answer slow or wrong?" and "is the system healthy today?" without re-running
anything. 6A settles Stage 5's open model question, then gives every request one ID that ties its log lines
to a trace of each step of `/ask`, with the exact prompt, answer and Ollama's timings. Guiding rule:
**observability never breaks a request.** Metrics, a dashboard, alerts and feedback follow in 6B.

## What was built (6 commits)

| Step | What it does |
|---|---|
| 1 · Measure `llama3.1:8b` | Same 24 questions, 5 passages; eval runs named by model so the baseline isn't overwritten; 3B kept — `358c2d9` |
| 2 · JSON logs with a request ID | ContextVar request ID on every line; plain ASGI middleware, one summary line per request (status, duration, search fallback); `X-Request-ID`; a caller's ID reused only if safe — `4e043f3` |
| 3a · Langfuse self-hosted | Behind an `observability` profile, 6 containers, variables prefixed, only the UI published, telemetry off; ClickHouse's self-logging off and capped at 1.5 GB; `/health` checks the keys with an authenticated call — `2205692` |
| 3b · Trace `/ask` | retrieve → search → embed query, llm (prompt, answer, tokens, load / read / write times), citations; trace ID derived from the request ID — `9703c92` |
| 4 · Trace `/search` and the stream | Stream steps started and ended by hand, one `finally` for finished / failed / abandoned; time to first token; `X-Trace-Id` — `dc9f83d` |
| 5 · Tests | Request IDs and logs (13), trace structure with the real SDK and an in-memory exporter (18); every SDK call guarded so a broken tracer never breaks a request — `d263bfe` |

## Measurements that set the design

| What | Finding |
|---|---|
| `llama3.2:3b` vs `llama3.1:8b` | citation support 88% vs 87% (a tie on ~30 sentences); median 4.5 vs 5.3 s; 8B 2.5× the memory; same failure kind |
| Langfuse memory (bar 2.5 GiB, set first) | idle 2.35 GiB; full stack 2.87 (ClickHouse 1.79, logging itself); capped: 2.13; with traces: 2.34 |
| Cold `/ask` | 3.53 s = load 0.84 + prompt read 1.98 + write 0.59; warm, same question: prompt read 0.014 s |
| Stream | time to first token 0.21 s of 0.34 s; a client leaving after 5 tokens → `llm` WARNING |
| Tests | "never breaks" tests written first: all 11 failed before the guard; 187 tests after |

## Results

- Every request's log lines, trace and response headers share one ID; a reported answer leads straight to its trace.
- Langfuse stopped → answers still 200 in normal times, `/health` degraded, those traces lost (not buffered).
- Live logs after the rewrite: 0 context errors, 0 tracing failures, 0 detach errors.
- Next: 6B metrics, dashboard and alerts; 6C the "does passage [n] say this?" check.
