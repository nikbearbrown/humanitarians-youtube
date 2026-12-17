# Source Notes — Why AI Experiments Need a Dry Run

The explainer is based on the concrete safeguards documented and locally tested in the Madison project:

- `madison-persona-visibility/docs/PILOT_PROTOCOL.md`
- `madison-persona-visibility/docs/RUNNER_GUIDE.md`
- `madison-persona-visibility/docs/COUNTING_RULES.md`
- `madison-persona-visibility/scripts/prepare_pilot.py`
- `madison-persona-visibility/scripts/run_pilot.py`
- `madison-persona-visibility/scripts/test_runner.py`
- `madison-persona-visibility/scripts/validate_collection.py`

## Verified example used in the video

- 39 approved prompts × 3 proposed repetitions = 117 planned attempts.
- Offline preview prepared 117 request bodies and sent 0.
- Five offline runner tests passed.
- Empty `not_run` slots are placeholders and cannot pass the collection validator as observations.

## Factual boundaries

- A dry run can validate local structure and invariants; it cannot demonstrate live authentication or model compatibility.
- It cannot establish answer quality, causal effects, scientific validity, or experimental findings.
- The suggested three-prompt exercise is illustrative and does not claim statistical adequacy.
