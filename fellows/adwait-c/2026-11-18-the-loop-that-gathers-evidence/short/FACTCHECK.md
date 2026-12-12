# FACTCHECK — "The Loop That Gathers Evidence"

Source of truth is `mycroft_finance_investigator/agent.py` in the Mycroft Finance Investigator
project. See `SOURCES.md`.

| # | Claim (beat) | Verdict | Basis |
|---|---|---|---|
| 1 | "210 lines" (B00) | **ACCURATE** | `wc -l agent.py` → 210. |
| 2 | "Three tools, all read-only" (B02) | **ACCURATE** | `self.tools` contains exactly `scan_material_variances`, `analyze_category`, `inspect_driver_records`. Each returns engine output; none writes. |
| 3 | "There is no write tool" (B02) | **ACCURATE** | No entry in `self.tools` performs a write, and the class exposes no other tool dispatch path. |
| 4 | "A step budget that raises before the work" (B04) | **ACCURATE** | `if steps >= self.max_steps: raise RuntimeError(...)` is the first statement inside `while state.pending:`, before the tool call. Shown verbatim. |
| 5 | "max_steps defaults to 20" (narration) | **ACCURATE** | `def __init__(self, engine, max_steps: int = 20)`. |
| 6 | The five fields a trace entry records (B05) | **ACCURATE** | `state.trace.append({...})` records `step`, `tool`, `arguments`, `reason`, `observation`. |
| 7 | "observation is the full tool output, not a summary" (B05) | **ACCURATE** | The dict stores `observation` directly, the value returned by the tool. |
| 8 | "Terminal status is COMPLETED_PENDING_HUMAN_REVIEW" (B07) | **ACCURATE** | The returned dict sets `"status": "COMPLETED_PENDING_HUMAN_REVIEW"`. |
| 9 | Agent name and policy strings (B07) | **ACCURATE** | `"monthly-performance-investigator"` and `"local-evidence-driven-v0.1"` in the same return. |
| 10 | "The agent plans, the engine computes" (B01) | **ACCURATE** | The class docstring: "Plans tool calls from observations while calculations remain deterministic." Every figure comes from `self.engine`. |
| 11 | "Bounded is not correct" (B09) | **EDITORIAL, and correct** | A judgement, phrased as one. A budget constrains duration, not relevance. |
| 12 | The B08 claim that every component refuses something | **EDITORIAL** | A synthesis across the project. Each individual refusal named is real and documented in its own reel's FACTCHECK. |

## What this video does not claim

- The example trace entry at B05 shows the field shape with an illustrative first step. The
  field names and their order are verbatim; the values illustrate rather than transcribe a run.
