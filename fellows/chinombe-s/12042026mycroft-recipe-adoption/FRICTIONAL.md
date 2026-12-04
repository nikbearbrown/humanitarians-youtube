# Friction log — Sprint 15

**Project:** Mycroft — Adaptive Model Routing & Inference Gateway
**Project manager:** Durga Sai Tanmay Sangam
**Sprint:** 15 of 15
**Commit:** [`fb391af`](https://github.com/nikbearbrown/mycroft/commit/fb391af123cb78f6cfff2c7526e4849bceffcb95) — *Gateway Sprint 15: a step script any recipe can point at*
**Report:** [REPORT.md](REPORT.md) · **Slides:** [slides.html](slides.html)
**STEM topic:** [REPORT.md](../12042026kv-cache-aware-routing/REPORT.md) · [FRICTIONAL.md](../12042026kv-cache-aware-routing/FRICTIONAL.md)

---

## 1. I designed for a user who does not exist

**What happened.** Asked how anyone would use the gateway, I drafted a Python helper function and a `python -m gateway` CLI — the obvious answer if you are an engineer and the question is "how do I expose a library."

**What was wrong with it.** Nothing in this repository imports anything. Mycroft runs **steps**: `snickerdoodle run <recipe> --step <slug>` reads two tables out of the recipe's own markdown and spawns `python <script> --flags`. The recipe file is the registry. A library would have required every adopter to learn a vocabulary this project does not use.

**How it was caught.** By reading how the existing agents are actually called, rather than by reasoning about what a good interface looks like. The prompt that unstuck it was blunt: *look at the whole project, look at how they are calling their agents.*

**Cost.** A draft thrown away. Cheap, because it was caught before anything was built on it.

**The lesson.** "How will people use this" is a question about the people, and it is answered by reading their code, not by designing an API. I had been in this repository for fourteen sprints and still reached for the general answer before the local one.

---

## 2. The repository's oldest defect, aimed at my own entry point

**What happened.** The step script has to be called `gateway-serve.py` to match this repo's tool naming. A file with a hyphen in its name cannot be imported in Python — so it cannot be unit tested the way everything else in the gateway is.

**Why that is funny and not funny.** This is exactly the defect Findings §3 recorded in **Sprint 1**, about 101 scripts under `scripts/tools`, `gigo` and `ingest`. The first thing this project ever found, waiting at the end for the project itself.

**Fix.** The logic lives in `scripts/gateway/recipe.py` — importable, unit tested — and `gateway-serve.py` is a 40-line shim. The one test that genuinely has to run as a subprocess carries the reason in its docstring, so nobody later "simplifies" it into an import that cannot work.

---

## 3. Deciding not to build the thing the plan allowed for

**What happened.** Sprint 9's plan made room for an HTTP service. I did not build it.

**Why that was friction.** Not building something that is in the plan requires a written reason, and the reason has to survive a reader who thinks you just ran out of time.

**The reason.** Sprint 10 established that Mycroft makes no live model calls at all — every recipe gated, every recipe in sample mode, 493 of 509 requests in the repository the gateway's own. A service is infrastructure for traffic. There is no traffic. Building one would have been the exact mistake this project has spent fifteen sprints catching in other people's reasoning.

**What I did instead.** The handover states what would have to be true before a service is worth building, so the decision can be revisited on evidence rather than re-argued from scratch.

---

## 4. Getting the exit codes right was harder than the feature

A validator failure and a provider error look similar in code and mean opposite things:

| Outcome | Exit | Reported as |
|---|---|---|
| Answer served, check failed | **0** | `served_check_failed`, `review_required: true` |
| Provider error | **1** | step failure |

If a failed check exits 1, the recipe treats a real call — one that happened, is in the logbook, and cost money — as if it never occurred, and a human never sees an answer that may well be fine. If a provider error exits 0, a broken pipeline looks healthy. Both directions lose something, and neither is obvious until you write down who reads the exit code and what they do next.

---

## 5. Record-keeping slips, caught on review

- Three headings in `FINDINGS.md` and `RUN_LOG.md` were pasted with two leading spaces, from a copy that included indentation.
- The Sprint 15 run-log entry says "Sprint 15 of 16" where Sprint 14's says "of 15".

Neither affects a result. Both are in a project whose central claim is that provenance is the evidence, so they are worth logging rather than quietly fixing.

---

## 6. The report video misattributes a real latency number

The closing line says this project *"started by measuring four hundred milliseconds of latency."*

The number is real and the attribution is not. `logs/RUN_LOG.md` records a p50 of **393 ms**, but it belongs to the first full benchmark run in Sprint 4 — not to the project's opening. Sprint 2's first live calls measured 1,126 ms and 382 ms.

**Why it is logged rather than shrugged off.** A real figure attached to the wrong event is a provenance break, not a rounding problem — it is the exact failure the gateway's own node results exist to prevent. It appears in both cuts.

**Fix direction.** Either name the sprint — "Sprint 4 measured a 393 ms p50" — or drop the number and say the project started by benchmarking. Do not keep a figure whose home is a different sprint.

## Open at the close of the plan

| Item | Open since |
|---|---|
| Raise `contradiction_report`'s budget and re-measure both tiers — **blocks quoting any Sprint 14 result** | Sprint 14 |
| Benchmark fixtures for `contradiction_report` | Sprint 13 |
| `llama-3.3-70b-versatile` has no published price | Sprint 12 |
| Ruling on `contra-003` and `extract-004` | 10 Sep 2026 |
| Rotate the Groq API key | 10 Sep 2026 |
| Sprint 5 and Sprint 7 run-log backfill | Sep / Oct 2026 |
| Merge Sprints 13–15 to `main` — branch is 17 commits behind | 29 Nov 2026 |
