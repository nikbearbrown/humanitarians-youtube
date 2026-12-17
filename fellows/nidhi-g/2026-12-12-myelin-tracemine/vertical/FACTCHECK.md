# FACTCHECK — From Myelin to tracemine

| Beat | Claim | Source | Check |
|---|---|---|---|
| B02 | user ID: 42/42 and 102/102 correct | Downloads/myelin/insights/remeasure_v2.csv, extract_user_id, all, full_context (gpt-4o, sonnet-35-new) | ✓ |
| B02 | reservation ID answered 39–50%, agreed 97.4% / 97.7%, below the 98% bar | same file, extract_reservation_id, all, full_context: coverage 0.50 / 0.387, 37/38, 85/87 | ✓ ("under half the time": 38.7% and 50.0%) |
| B03 | Most reservation IDs copied from an earlier tool result, not typed by the customer | myelin insights/EMPIRICAL_FINDINGS.md | ✓ |
| B04 | Stalled: no clear direction, limited Claude access; scope widened for applicability and generalization | Nidhi, in chat | ✓ (author's account) |
| B05 | Process mining for AI agents; workflows, failing variants, breaks of written procedure; deterministic counts and statistics | tracemine README "Why"; docs/DESIGN.md | ✓ (workflow graph drawn is illustrative) |
| B06 | 120 conversations, 67 different paths | `tracemine variants gpt-4o-airline.json --level 0 --split dev` (run 2026-12-12) | ✓ |
| B06 | 73% of reservation IDs first appeared in a tool result (377 lookups), 27% from the customer | `tracemine sources gpt-4o-airline.json --tool get_reservation_details` (default --by origin) | ✓ |
| B07 | Test plan written before tuning; new tasks / model / domain / dataset | tracemine docs/EVALUATION.md sec 1, 3 | ✓ |
| B08 | Done: paths with CIs, argument sources. Next: full workflow, policy checks, more datasets | README status; DESIGN.md | ✓ |

Not used: synthetic benchmark and process discovery (uncommitted, in progress).
Exposure: the `sources` run covers all gpt-4o-airline tasks (aggregate numbers only), same kind as the existing EVALUATION.md exposure-log entry.
