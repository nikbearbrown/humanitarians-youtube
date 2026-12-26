# Frictional log — AI Research Assistant, Stage 6A (tracing and logs)

## 2026-12-25 — one ID per request, every step traced, and tracing that can't break a request

- **Drive:** https://drive.google.com/drive/folders/1nRO8jVtkJRe2BVJ43S521z9sjgp0z_pC
- **Evidence of commit:** [`d263bfe`](https://github.com/RishabhHM/AI-Research-Assistant/commit/d263bfee79af89f039e4311614556f6cdf9cd3c5)

**What I was working on.** Settling Stage 5's open question (does a bigger model cite better?), then making
every answer explainable: request IDs in JSON logs, self-hosted Langfuse, traces of `/ask`, `/search` and
the stream, and tests for all of it.

**What I tried, and what I expected.**
- I expected a bigger model to close the citation-support gap.
- I expected Langfuse's official Compose file to work as it was.
- I expected Langfuse to sit comfortably under my memory bar once it started.
- I expected the tracing SDK to catch its own errors, as it promises.

**Where it resisted, and what I did next.**
- **The 8B was a tie, not a fix:** 87% against 88%, slower, 2.5× the memory, and its misses were the same
  kind, stretching a paper to fit the question. The 3B stays; the passage check becomes its own section.
- **Starlette's base middleware timed streams at the headers,** so a 2.5 s stream would have been logged at
  ~0.1 s. Plain ASGI middleware sees the last chunk.
- **A flag set in the endpoint never reached the middleware:** values flow down, not up. `request.state`
  is the shared channel.
- **The official Compose file collided with mine:** it read `POSTGRES_USER` from my `.env`, published
  Postgres on my port and had telemetry on. Everything prefixed, only the UI published, telemetry off.
- **Langfuse crept over the bar** (2.87 GiB): ClickHouse was logging itself with no traces stored. System
  logs off and a 1.5 GB cap: 2.13 GiB.
- **My health check said unhealthy while the service worked:** the image has no `hostname` and the server
  binds to the container ID. Fixed with `$HOSTNAME`.
- **A step held across `yield` broke the tracing context,** so stream steps are started and ended by hand.
- **All 11 "never breaks" tests failed:** an SDK exception went straight into the request. Every SDK call is
  now guarded. The tests also found a warning logged on every step outside a trace.

**What Claude contributed, and what I did with it.**
- **Brainstorming:** I worked out each step's reasoning by brainstorming it with Claude, then wrote the
  code myself.
- **Error handling, tests and checks:** Claude helped with error handling as we had agreed, with the
  tests, and with checking the logic before each commit.
- Accepted:
  - **Keeping `llama3.2:3b`,** on the measurement.
  - **Self-hosted Langfuse,** after measuring it against a bar set first.
  - **Plain ASGI middleware** over `BaseHTTPMiddleware`.
  - **A trace ID derived from the request ID,** so no lookup table is needed.
  - **Guarding every SDK call** instead of trusting the SDK's promise.
- Rejected:
  - **The official Compose file as it was.**
  - **The 8B model:** slower and heavier for no gain.

**What I understand now, and what I still do not.**
- Understood:
  - An idle database isn't idle; measure twice, minutes apart.
  - A health check is code too: "unhealthy" while the service works means the check is wrong.
  - Context across `yield` needs care.
  - A guarantee is only mine once a test holds it.
- Not understood / not verified:
  - Whether a "does passage [n] say this?" check fixes the misses a bigger model didn't (6C).
  - Traces sent while Langfuse is down are lost; whether that needs a buffer.
