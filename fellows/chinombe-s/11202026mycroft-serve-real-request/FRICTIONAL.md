# Friction log — Sprint 13

**Project:** Mycroft — Adaptive Model Routing & Inference Gateway
**Project manager:** Durga Sai Tanmay Sangam
**Sprint:** 13 of 15
**Commit:** [`5ceae8c`](https://github.com/nikbearbrown/mycroft/commit/5ceae8c18c3ebe8723bb6d9adf5bf86c9d80db49) — *Gateway Sprint 13: serve a real Mycroft request end to end*
**Report:** [REPORT.md](REPORT.md) · **Slides:** [slides.html](slides.html)
**STEM topic:** [REPORT.md](../11202026ai-overthinking/REPORT.md) · [FRICTIONAL.md](../11202026ai-overthinking/FRICTIONAL.md)

---

## 1. A flag that was printed but never used

**What happened.** I asked for a measurement at 2,000 output tokens. The plan the tool printed said 2,000. The call went out at 512.

**What it cost.** Three live calls and $0.000552 before I saw it. The answer truncated on cheap, escalated to mid, truncated again, and returned nothing — which looks exactly like a model that cannot do the task.

**Why it took so long to see.** The plan and the call were produced by different code paths. The plan read the override; `gateway.handle` never received it. Everything I was looking at to diagnose the failure was telling me the number I had asked for.

**Fix.** `gateway.handle` takes `max_tokens`, and it carries onto the retry.

**What I'd do differently.** The printed plan should be derived from the same value the call uses, not computed alongside it. A plan that can disagree with the call is a plan that will eventually lie to you at the worst moment.

---

## 2. The right answer, rejected twice

**What happened.** The request was mapped to the `contradiction_detection` task type because the topic matched. That validator wants a verdict and a quote. The recipe emits a flag report — `ticker`, `company`, `resolve_id`, `flags`. The model answered correctly and the gateway failed it, twice, at 464 and 803 output tokens.

**Why it was not catchable earlier.** The mapping was a human judgment I made in an earlier sprint and recorded as a judgment. Nothing in the fixtures could have caught it, because the fixtures are the ones I wrote for the task type as I understood it. Only a live call against somebody else's real work could expose the gap.

**Fix.** Policy 0.4.0 adds `contradiction_report`. The gateway took on the recipe's contract rather than making the recipe take on the gateway's — I had promised adoption without a rewrite, and that promise has to survive contact with the first real adopter or it was never worth making.

**Structural change.** The action-to-task-type mapping moved out of a table inside a tool and into policy (`serves_actions`), so the two cannot drift.

---

## 3. Three samples pretending to be a distribution

**What happened.** I set the token budget from three observed runs: 464, 803, 963. I chose 1,024.

**Why it is friction and not a result.** 963 of 1,024 is 61 tokens of headroom. I wrote that down in the findings, compared it to the strong tier in Sprint 2 (245 of 256, shortly before it truncated), and said it should be watched. I still shipped 1,024.

**What it cost.** Nothing yet, in this sprint. In Sprint 14 it truncated four of twenty-one calls and contaminated the comparison the whole sprint existed to produce.

**The lesson, stated plainly.** Three samples looked like a settled range and were not. A budget should come from a distribution, not a handful of runs, and it should be revisited as the sample grows.

---

## 4. A task type with a check and no answer key

`contradiction_report` arrived with a validator and no benchmark fixtures. That means the gateway can tell whether an answer has the required shape and cannot tell whether it is right.

Rather than leave that as a note nobody reads, `test_fixtures.py` carries a `WITHOUT_FIXTURES` list naming the gap — and the test **fails when the gap closes**, so the exemption cannot quietly become permanent. The fixtures are owed before any result quotes this task type.

---

## 5. The sprint's own report video overstates two costs tenfold

Found on review of the finished video. Both figures are correct on screen and wrong in the voice track.

| Said | Actual value | Off by |
|---|---|---|
| "half a cent spent, nothing returned" | $0.000552 ≈ **one twentieth** of a cent | 10× |
| "check passed, a third of a cent" | $0.000319 ≈ **one thirtieth** of a cent | 10× |

The second then compounds: *"about a third of one cent, times eleven — call it three and a half thousandths of a dollar."* The destination is right — $0.000319 × 11 ≈ $0.0035 — but a third of a cent times eleven is $0.037, so the arithmetic spoken aloud contradicts the figure it lands on.

**Why it matters more here than it would elsewhere.** This project exists to insist that a number traces back to a record. A tenfold overstatement in a video *about* provenance is the worst possible place for one, and a listener not watching the screen has no way to catch it.

**Status.** Both cuts are produced. The second error is in the 9:16 cut as well, so both versions carry at least one.

**Root cause.** "A third of a cent" is the phrase reached for to make a small number feel concrete. The safer habit is to state the figure and let it be small — three ten-thousandths of a dollar — rather than translate it into a unit it does not fit.

## 6. A self-correction written into the narration

One line reads: *"The new ceiling is eleven hundred — sorry, ten twenty-four."*

A spoken stumble written into the script and carried through to synthesis, where it reads as a mistake rather than as the natural hesitation it imitates. The ceiling is 1,024 and there is no reason to say 1,100 first.

Minor, and logged because a synthesised voice does not get the benefit of the doubt a human speaker would.

## Carried in from earlier sprints, still open

| Item | Open since |
|---|---|
| The model this recipe names, `llama-3.3-70b-versatile`, has no published price — Enterprise, "Contact Sales" | Sprint 12 |
| Ruling on `contra-003` and `extract-004` — they account for every wrong answer in the baseline | 10 Sep 2026 |
| Rotate the Groq API key | 10 Sep 2026 |
| Sprint 5 and Sprint 7 run-log backfill | Sep / Oct 2026 |
