# SOURCES — hai-confidently-wrong

Every on-screen artifact is listed here with how it was obtained. Nothing shown as evidence
is a reconstruction or a stock asset. Claim-level verdicts are in [FACTCHECK.md](FACTCHECK.md);
this file records provenance.

## Primary sources — first-party, my own run

**1. The prompt, shown in B05**
The exact response schema put to the model on every one of the 131 calls. Recorded verbatim
in `results/run.meta.json` under `prompt_template`, alongside the system prompt, the model
id and the CLI flags. The on-screen version is trimmed to the JSON shape; the wording is not
paraphrased.

**2. The four confidence means, shown in B06**
Computed from `results/resp_occluded.jsonl` (58 answered responses) and
`results/resp_none.jsonl` (40 answered responses). Each line carries the model's own
`sufficient`, `missing` and `confidence` fields as returned. The split is by what the model
answered and by whether the context was in fact deficient, which is known from the task
construction rather than judged after the fact.

**3. The AUC of 0.536, shown in B07**
A rank-based AUC over the same two sets of confidences, asking whether the score separates a
deficient context from a complete one. No library, no threshold tuning, no smoothing.

**4. The run record**
`results/run.meta.json`: `claude-sonnet-5`, Claude Code CLI 2.1.316, `--restricted
--max-turns 1`, tools off, one call per task. 131 answered, 19 skipped for context size,
0 errors, $14.39.

## Where this sits in the project

The measurement is Part 4 of Known Unknowns, a research project in the Cognitive
Architectures vertical, approved 13 November 2026. The full write-up with its limits is in
`PART_4_RESULTS.md`. That repository is private to the Nenyax organisation, which is why
this reel repeats the figures on screen rather than pointing at a link a viewer cannot open.

## What is not sourced

- The definition of calibration in B02 and of AUC in B04 are standard and are not quoted
  from a named reference in this session. Marked TEXTBOOK in the factcheck.
- The routing/gating/warning framing in B03 is design reasoning, not a surveyed practice.
  Marked ARGUMENT. No numbers are attached to it and none are spoken.
