# Friction log — Sprint 14

**Project:** Mycroft — Adaptive Model Routing & Inference Gateway
**Project manager:** Durga Sai Tanmay Sangam
**Sprint:** 14 of 15
**Commit:** [`5fa83a5`](https://github.com/nikbearbrown/mycroft/commit/5fa83a5a7553da8ae1c63e934ff07f356039ea0d) — *Gateway Sprint 14: cheap passes 40% on real work against mid's 64%*
**Report:** [REPORT.md](REPORT.md) · **Slides:** [slides.html](slides.html)
**STEM topic:** [REPORT.md](../11272026prefill-decode-disaggregation/REPORT.md) · [FRICTIONAL.md](../11272026prefill-decode-disaggregation/FRICTIONAL.md)

---

## 1. My own measurement was wrong within one sprint

**What happened.** Sprint 13 set `contradiction_report`'s token budget to 1,024, from three observed runs: 464, 803, 963. In Sprint 14, four of twenty-one calls stopped at exactly 1,024 and were recorded as truncated.

**Why it is the worst kind of friction.** It did not break the run. It contaminated the result the sprint existed to produce. Two of the cheap tier's six failures and two of mid's four were my budget, not the model — and I could not separate them until I looked at the stop reasons.

**What makes it worse.** I had already written the warning down. Findings §17 said 963 of 1,024 was 61 tokens of headroom, compared it to the strong tier in Sprint 2 (245 of 256, shortly before it truncated), and said 1,280 may be the honest number. I shipped 1,024 anyway.

**What the record now says.** The recipe originally asked for 2,000. Sprint 11 called that inherited rather than needed. Sprint 13 overruled it with three samples. Twenty-one samples say the recipe was closer to right than the measurement that overruled it.

**The lesson.** A budget should be set from a distribution, not a handful of runs, and revisited as the sample grows. Three samples looked like a settled range and were not.

---

## 2. Having to suspend my own recommendation

**What happened.** Sprint 8's result — always start cheap, 31% cheaper and 31% faster at the same accuracy — was the headline of this project. On real work the cheap tier passed its check 40% of the time against mid's 64%.

**The friction is not technical.** It is that the honest action was to suspend a result I had spent four sprints producing, in the one place it can actually be tested, while a correction is pending.

**What I did not do.** I did not withdraw it for the six benchmark task types, where nothing new has been measured, and I did not quote the 40/64 split as a finding. Both would have been overreach in opposite directions. The findings say exactly which claim is suspended, for which task type, and what would lift the suspension.

**Precedent.** Sprint 6 withdrew the Sprint 5 quality claim when the automated scorer turned out to agree with human scoring at chance level (Cohen's kappa 0.00). That was the right call then and it made this one easier.

---

## 3. A near-tie I cannot resolve

The break-even rule — start cheap iff `c_cheap + (1 − p_cheap) · c_mid < c_mid` — gives opposite answers depending on whether truncated calls are excluded:

| | start cheap | go straight to mid | winner |
|---|---|---|---|
| observed pass rates | $0.000597 | $0.000548 | mid |
| excluding truncated | $0.000542 | $0.000548 | cheap, by $0.000006 |

Six millionths of a dollar. On synthetic fixtures this rule reduced to a hand-written table with an obvious answer; on real work it sits on a knife edge, and which side it falls on depends entirely on the budget I already know is wrong. So the correct output of this analysis is *no answer yet*, which is an unsatisfying thing to write up and the only honest one.

---

## 4. A check that cannot tell me whether an answer is right

`contradiction_report` has a validator and no fixtures. So every number in this sprint is a **check-pass rate, not an accuracy**. A model can produce the four required keys and fill them with nonsense and pass.

There is no answer key for real requests and nobody has written one for this task type. Until that exists, this task type has a free shape check and no correctness measure of any kind. The gap is named in `test_fixtures.py` in a list that fails the moment it closes.

---

## 5. The project's first live rate limit

FXL returned a 429 on the cheap tier — the first in the project's history. Minor as an incident, useful as a test of the rules: in serving mode the retry rule would have caught it as a retryable provider error; in measuring mode it was correctly left to fail, because retrying it would have put two tiers in one row and quietly broken the comparison.

It also means the latency figures describe this account on a free plan, not the models. Both tiers show tails to 9.9 s and 11.5 s consistent with pacing.

---

## Carried forward

| Item | Status |
|---|---|
| Raise `contradiction_report`'s budget and re-run both tiers | **Blocks quoting any result from this sprint** |
| Benchmark fixtures for `contradiction_report` | Owed before any correctness claim |
| `llama-3.3-70b-versatile` has no published price | Open since Sprint 12 |
| Ruling on `contra-003` and `extract-004` | Open since 10 Sep 2026 |
| Rotate the Groq API key | Open since 10 Sep 2026 |
