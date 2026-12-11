# Source Notes — Building the Madison Pilot Runner

Primary local project sources reviewed on 2026-09-18:

- `madison-persona-visibility/README.md`
- `madison-persona-visibility/docs/PILOT_PROTOCOL.md`
- `madison-persona-visibility/docs/RUNNER_GUIDE.md`
- `madison-persona-visibility/docs/COUNTING_RULES.md`
- `madison-persona-visibility/docs/MEETING_DEMO.md`
- `madison-persona-visibility/config/runner.json`
- `madison-persona-visibility/pilot/run_schedule.json`
- `madison-persona-visibility/pilot/request_preview.json`
- `madison-persona-visibility/pilot/response_template.json`
- `madison-persona-visibility/pilot/response_slots.json`
- `madison-persona-visibility/pilot/dry_run_report.json`
- `madison-persona-visibility/scripts/run_pilot.py`
- `madison-persona-visibility/scripts/test_runner.py`
- `madison-persona-visibility/scripts/validate_collection.py`

## Verification performed

- Dataset validator: passed all structural checks for exactly 39 prompts.
- Offline runner tests: 5 tests passed.
- Offline preview: 117 requests prepared, 0 sent.
- No model API was called and no experimental output was generated during verification.

## Claims requiring human confirmation before live collection

- Three repetitions per prompt are proposed, not final.
- Provider, model, access, budget, settings, and counting rules remain unapproved.
- No live-query compatibility has been demonstrated.
