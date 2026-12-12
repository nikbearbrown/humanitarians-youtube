# SOURCES — "Watching an Agent in Production"

## The run every number comes from

```
cd fellows/adwait-c/2026-11-06-watching-an-agent
python3 trace.py
```

```
the trace most people write
  one record: {"step": 1, "msg": "called query_db"}
  NO   Which tool was slowest?
  NO   Did anything fail and get retried?
  NO   How big was context at the end?
  NO   Why did it choose that tool?
  NO   Did the user get a useful answer?

the trace that answers questions
  one record: {"step": 1, "tool": "query_db", "ok": true, "latency_ms": 880,
               "retry_of": null, "ctx_tokens": 540,
               "decided_because": "needed query_db to progress"}
  yes  Which tool was slowest?
  yes  Did anything fail and get retried?
  yes  How big was context at the end?
  yes  Why did it choose that tool?
  NO   Did the user get a useful answer?

from the second trace only:
  slowest step      1 (query_db, 880ms)
  failed step       [4]
  final context     3240 tokens
```

## Code shown on screen

`trace.py`, the `if thin: ... else: ...` branch inside `run_agent`, verbatim.

## Determinism

`random.seed(7)` at module level. Re-running reproduces every figure above exactly.
Latencies and token counts are generated, not measured, and the docstring says so.
