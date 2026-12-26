# Never Breaks A Request

- **Status:** reviewed and signed off by Rishabh
- **Series:** Building a Research Assistant · Part 15 (Stage 6A)
- **Channel:** @HumanitariansAI · **Voice:** Kokoro `af_sarah` · **Greeting:** Greetings (slug pick)
- **Long:** 3840×2160 · 6:59 · 22 beats — `research-assistant-part-15.mp4`
- **Short:** 2160×3840 · 0:59 · 7 beats — `short/research-assistant-part-15-short.mp4`
- **Backfilled video**
- **Week:** 21–25 Dec 2026 (commit days Dec 22 · Dec 23)
- **Evidence of commit:** [`d263bfe`](https://github.com/RishabhHM/AI-Research-Assistant/commit/d263bfee79af89f039e4311614556f6cdf9cd3c5) · **Drive:** https://drive.google.com/drive/folders/1nRO8jVtkJRe2BVJ43S521z9sjgp0z_pC
- **Report:** [REPORT.md](REPORT.md) · **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)

## Subject
Stage 6A, Dec 22–23: a bigger model measured on last week's answer-quality set (87% against 88%, a tie,
slower), so the small model stays; one request ID on every JSON log line, in a response header and as the
seed of the trace; self-hosted Langfuse measured against a memory bar set first, over it, then capped; every
step of `/ask`, `/search` and the stream traced; and tracing that can never break a request, proven by
tests written first that all failed.

## Notes
- Covers work done from Dec 21–25 (commits on Dec 22–23).
