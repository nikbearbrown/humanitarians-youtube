# Mycroft — Adaptive Model Routing & Inference Gateway

**Fellow:** Simbaremuteuro Chinombe
**Project manager:** Durga Sai Tanmay Sangam
**Sprint:** 15 of 15 — *How a recipe actually adopts this*
**Repository:** [nikbearbrown/mycroft](https://github.com/nikbearbrown/mycroft) · branch `chinombesimbaremuteuro/adaptive-model-routing`

| | |
|---|---|
| Weekly progress folder | [Drive](https://drive.google.com/drive/folders/1n-91QUzLW7dpKl-tJgbJ-n2bU9fz59G6?usp=sharing) |
| STEM topic folder | [Drive](https://drive.google.com/drive/folders/1naOmOsL_kwtQpsDaTTSRxujVto2Xjq1x?usp=sharing) |
| STEM topic write-up | *KV-cache-aware routing — which server already has what you need?* — [REPORT.md](../12042026kv-cache-aware-routing/REPORT.md) · [FRICTIONAL.md](../12042026kv-cache-aware-routing/FRICTIONAL.md) |
| Sprint report video | 16:9 — 2:50 · 9:16 — 1:20 |
| Commit | [`fb391af`](https://github.com/nikbearbrown/mycroft/commit/fb391af123cb78f6cfff2c7526e4849bceffcb95) |
| Findings | [FINDINGS.md §19](https://github.com/nikbearbrown/mycroft/blob/chinombesimbaremuteuro/adaptive-model-routing/scripts/gateway/FINDINGS.md) |
| Run log | [RUN_LOG.md](https://github.com/nikbearbrown/mycroft/blob/chinombesimbaremuteuro/adaptive-model-routing/logs/RUN_LOG.md) |
| Friction log | [FRICTIONAL.md](FRICTIONAL.md) |
| Slides | [slides.html](slides.html) |

---

## What I set out to do

Answer the question that had been hanging over the whole project: **when somebody wants to use this gateway, what do they actually do?**

## The first answer was wrong

I drafted a one-line Python helper and a `python -m gateway` CLI. Then I read how Mycroft already runs its agents, and the design was wrong — it was built for a developer who does not exist in this repository.

**Mycroft runs steps, not libraries.** `snickerdoodle run <recipe> --step <slug>` parses two tables out of the recipe's own markdown — Step Commands and Script Locations — and spawns `python <script> --flags`. The recipe file *is* the registry. There is nothing else to configure. Every step takes `--input` as a JSON string or a path, writes `--output`, and prints a JSON node result.

Nobody in this repository imports anything. They write a row in a table.

## So adoption is two rows in a recipe's markdown

| Serve the LLM call | `snickerdoodle run <recipe> --step serve-llm` | `--input` `--output` `--approved` |
| Serve the LLM call | `scripts/tools/gateway-serve.py` | tools |

No import, no path manipulation, no new vocabulary, no change to any other step. One generic script serves every recipe instead of one copy per recipe.

## Four decisions, each with a reason

**The gate is respected, not bypassed.** Every converted node in this repository emits `live_call_performed: false` and waits for Gate 5. So does this one. Without `--approved` it emits a plan — tier, budget, cost ceiling, routing reason, and any note about a model that cannot be priced — and calls nothing. Approval is a flag a human types. A gate that defaults to open is not a gate (SNICKERDOODLE P4).

**A failed check is not a failed step.** When an answer comes back and fails its validator, the step still exits 0 and reports `served_check_failed` with `review_required: true`. The call happened, it is in the logbook, and it cost money. Whether the answer is usable is a human's judgment, not an exit code. A *provider error* is a different thing and does exit 1.

**The project's oldest finding, applied to itself.** The entry point has to be `gateway-serve.py` to match this repo's tool naming — and a file with a hyphen in its name cannot be imported in Python. That is exactly the defect Findings §3 recorded about 101 scripts under `scripts/tools`, `gigo` and `ingest`. So the logic lives in `scripts/gateway/recipe.py`, which is importable and unit tested, and the hyphenated file is a 40-line shim. The one test that must run as a subprocess says so in its docstring.

**No HTTP service, deliberately.** Sprint 9's plan allowed for one. Sprint 10 found Mycroft makes no live model calls at all — every recipe gated, every recipe in sample mode, 493 of 509 requests in the repository the gateway's own. Building a service for traffic that does not exist is the exact mistake this project keeps catching in other people's reasoning. The handover document says what would have to be true before building one.

## Result

`contradiction-detection-agent` can adopt the gateway with a **two-row diff**, and the step will refuse to call until its Gate 5 clears — which is the state it is already in.

Any other recipe with an LLM node can do the same without a line of code.

The step's output carries cost, tier, tokens, check result, request id and both config versions, so a recipe's own report inherits the provenance rather than having to reconstruct it.

## Where the project stands at the end of the plan

- **271 tests**, none touching the network
- **$0.063** of live spend across every call the project has ever made
- **Two claims withdrawn** after measurement contradicted them — the Sprint 5 quality result (Sprint 6, Cohen's κ = 0.00) and the routing recommendation for one task type (Sprint 14)
- Sprints 1–12 are merged to `main`; **13, 14 and 15 are on the branch awaiting a pull request**

## Still open

| Item | Why it matters |
|---|---|
| Raise `contradiction_report`'s budget and re-measure both tiers | Blocks quoting any Sprint 14 result |
| Benchmark fixtures for `contradiction_report` | The task type has a shape check and no correctness measure |
| Ruling on `contra-003` and `extract-004` | They account for every wrong answer in the baseline |
| Rotate the Groq API key | Open since 10 Sep 2026 |
| Merge Sprints 13–15 to `main` | The branch is 17 commits behind `origin/main` |
