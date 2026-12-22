# FACTCHECK — "An Agent That Cannot Have a Hunch"

Source of truth is the `ai-incident-diagnosis-agent` working tree. Every figure comes from
reading that repository or running its test suite; see `SOURCES.md`.

| # | Claim (beat) | Verdict | Basis |
|---|---|---|---|
| 1 | Six tools, named as shown (B02) | **ACCURATE** | `list_pods`, `get_events`, `get_pod_logs`, `query_prometheus`, `search_runbooks` per the project README's numbered flow, plus the report step. All exposed through the MCP server. |
| 2 | "A run passes only if signals matched AND the expected runbook was cited" (B04) | **ACCURATE** | `benchmark/benchmark.py`: `return (signal_ok and runbook_ok), notes`. Shown verbatim. |
| 3 | Six scenarios mapping to six runbooks (B05) | **ACCURATE** | `SCENARIOS` in `src/incident_agent/scenarios/fixtures.py`: oom_killed, crashloop_config, cpu_throttling, image_pull, high_error_rate, disk_pressure. Each `expected_runbook` resolves to a file in `runbooks/`. |
| 4 | Six runbooks on disk (B05) | **ACCURATE** | `runbooks/`: cpu-throttling.md, crashloopbackoff.md, disk-pressure.md, high-error-rate.md, image-pull.md, oom-killed.md. |
| 5 | "image_pull has no application logs" (B06) | **ACCURATE** | `tests/test_scenarios.py::test_image_pull_has_no_app_logs`. The fixture asserts it, so the agent cannot claim to have read them. |
| 6 | "20 tests, passing in 0.03 seconds, no cluster and no API key" (B06) | **ACCURATE** | `pytest tests/ -q` → `20 passed in 0.03s`. `tests/conftest.py` sets `RUNBOOKS_DIR` and puts `src/` on the path; nothing network-bound runs. |
| 7 | What the benchmark measures and refuses to (B07, B08) | **ACCURATE** | Quoted from `benchmark/benchmark.py`'s module docstring, which lists `agent_seconds`, `root_cause_hit`, `grounded` under "What this measures HONESTLY" and a human SRE's triage time under "What this does NOT measure". |
| 8 | "Grounded is not correct" (B09) | **EDITORIAL, and correct** | A judgement, phrased as one. Citation establishes provenance; nothing in the pipeline validates runbook content. |
| 9 | "Claude drives the investigation" (implied, B02) | **ACCURATE** | Per the README stack line. The video does not show or claim any model output. |

## What this video does not claim

- No benchmark result is shown, because running it needs an API key and none was run here.
  Only the scoring rule, the fixtures and the offline test suite appear on screen.
- No speed-up over a human is claimed anywhere, matching the benchmark's own refusal.
