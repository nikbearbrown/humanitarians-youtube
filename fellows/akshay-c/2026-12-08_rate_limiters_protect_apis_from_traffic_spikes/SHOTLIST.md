# SHOTLIST - How Rate Limiters Protect APIs from Traffic Spikes

| Beat | Act | Visual Subject | Motion Type | Primary Source |
|---|---|---|---|---|
| B00 | PROBLEM | Thundering Herd: Unbounded traffic spike saturating API workers and DB connections | annotate | manim |
| B01 | CONCEPT | Edge Rate Limiting: Gating requests and returning HTTP 429 before backend hit | annotate | manim |
| B02 | FIXED_WINDOW | Fixed Window Counter: Adjacent window boundary burst allowing 2x traffic | annotate | manim |
| B03 | SLIDING_WINDOW | Sliding Window Counter: Weighted rolling calculation preventing 2x spikes | annotate | manim |
| B04 | TOKEN_BUCKET | Token Bucket: Constant refill rate, burst capacity, and 429 when empty | annotate | manim |
| B05 | LEAKY_BUCKET | Leaky Bucket: Fixed FIFO queue smoothing bursty arrivals to constant outflow | annotate | manim |
| B06 | DISTRIBUTED | Distributed Redis Limiter: Multiple gateway nodes sharing atomic Redis Lua script | annotate | manim |
| B07 | PRODUCTION | Production Headers & Backoff: X-RateLimit headers, HTTP 429, and jittered backoff | hold | manim |
| B08 | OUTRO | Branded Humanitarians AI closing title card | hold | remotion |
