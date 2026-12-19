# Mycroft — Adaptive Model Routing & Inference Gateway

**Fellow:** Simbaremuteuro Chinombe
**Project manager:** Durga Sai Tanmay Sangam
**Sprint:** 16 of 16 — *The ceiling was set from censored data*
**Repository:** [nikbearbrown/mycroft](https://github.com/nikbearbrown/mycroft) · merged to `main`

> Sprint 16 ran on 13–14 December 2026 and is filed under the week of 11 December.
> Pull request [#98](https://github.com/nikbearbrown/mycroft/pull/98) merged on 14 December, which also brought Sprints 13, 14 and 15 to `main`.

| | |
|---|---|
| Weekly progress folder | [Drive](https://drive.google.com/drive/folders/15gKaj_nCWFJynkUCNc8EGvfSx_t9daQX?usp=sharing) |
| STEM topic folder | [Drive](https://drive.google.com/drive/folders/1taFWUDfjol1z2_zRAc9nvzEqWsDLV7rF?usp=sharing) |
| Pull request | [#98 — Gateway sprints 13-16](https://github.com/nikbearbrown/mycroft/pull/98) · 33 files, +2,746 / −50 · all checks green |
| Commit | [`512fe69`](https://github.com/nikbearbrown/mycroft/commit/512fe69a39a58f448b92794931a76d54b586894f) |
| Findings | [FINDINGS.md §20](https://github.com/nikbearbrown/mycroft/blob/main/scripts/gateway/FINDINGS.md) |
| Run log | [RUN_LOG.md](https://github.com/nikbearbrown/mycroft/blob/main/logs/RUN_LOG.md) |
| New tool | [bench/realtraffic.py](https://github.com/nikbearbrown/mycroft/blob/main/scripts/gateway/bench/realtraffic.py) |
| New tests | [tests/test_realtraffic.py](https://github.com/nikbearbrown/mycroft/blob/main/scripts/gateway/tests/test_realtraffic.py) — 20 tests |
| Policy change | [policy.json](https://github.com/nikbearbrown/mycroft/blob/main/scripts/gateway/policy.json) — 0.4.0 → 0.5.0 |
| Measurements | [cheap](https://github.com/nikbearbrown/mycroft/blob/main/scripts/gateway/bench/results/2026-12-14-real2000-cheap.json) · [mid](https://github.com/nikbearbrown/mycroft/blob/main/scripts/gateway/bench/results/2026-12-14-real2000-mid.json) |
| STEM topic write-up | *Paged experts — a 186 GB model on a 16 GB card* — [REPORT.md](../12112026paged-experts/REPORT.md) · [FRICTIONAL.md](../12112026paged-experts/FRICTIONAL.md) |
| Friction log | [FRICTIONAL.md](FRICTIONAL.md) |
| Slides | [slides.html](slides.html) |

---

## What I set out to do

Sprint 14 suspended the project's standing "always use the cheap tier" recommendation for one task type, because 4 of its 21 live calls had stopped dead at the 1,024-token budget. The suspension was explicitly pending a corrected budget.

Sprint 16 corrects the budget and re-runs the comparison. The budget turned out to be the smaller of two problems.

## What I did

- Built `scripts/gateway/bench/realtraffic.py`, which computes the tier comparison and the break-even rule from the result files rather than by hand, and refuses to name a winner when any call sat at the budget.
- Wrote `scripts/gateway/tests/test_realtraffic.py` — 20 tests, two of which assert the tool reproduces the figures FINDINGS §18 published, which it does exactly.
- Changed `handoff.py` to record the effective output budget on every measured row and in the result header.
- Ran both tiers over the recipe's 11 real requests with the budget raised to 2,000 — 21 served calls, $0.008713 total.
- Raised `contradiction_report`'s `max_tokens_override` from 1,024 to 2,000 in policy 0.5.0, with the rule that should have governed 1,024 written into the file.
- Wrote FINDINGS §20 and the run-log entry, and fixed the indented §16/§18/§19 headings.
- Resolved a 46-commit merge from `main` and got PR #98 from `CONFLICTING` to merged.

## Finding 1 — Sprint 14's correction was underdetermined

This came out before any new call was made. Truncation is this project's defect rather than the model's, so Sprint 14 reported the comparison with truncated calls removed. There is more than one defensible way to remove them, and on Sprint 14's data they disagree:

| correction | p_cheap | p_mid | start cheap | start mid | winner |
|---|---|---|---|---|---|
| as observed | 40% | 64% | $0.000597 | $0.000548 | mid |
| pass rate only — what shipped | 50% | 78% | $0.000542 | $0.000548 | cheap |
| excluded from cost too | 50% | 78% | $0.000510 | $0.000517 | cheap |
| paired complete cases, n=6 | 33% | 67% | $0.000562 | $0.000500 | mid |

Sprint 14 took truncated calls out of the pass rate but left them in the cost means, where they sit at the ceiling and are the most expensive output a call can produce. Taking them out of both flips nothing — but then the two tiers are averaged over different requests, because they truncated on different ones. Pairing restores identical work and costs five of eleven requests to do it.

Two say cheap, two say mid. The choice of correction decided the answer.

## Finding 2 — the ceiling was derived from a ceiling

Sprint 13 set 1,024 from three observed lengths: 464, 803 and 963. Two of those three had themselves been cut off at the 512 ceiling then in force. It was not measuring how long the answers are; it was measuring where the old ceiling was.

Measured with the budget at 2,000, nothing reached it:

| | cheap | mid |
|---|---|---|
| served | 11 of 11 | 10 of 11 (one rate-limited) |
| check passed | 5 (45%) | 7 (70%) |
| truncated | 0 | 0 |
| output tokens p50 | 899 | 782 |
| output tokens max | 1,306 | 1,131 |
| total cost | $0.003321 | $0.005392 |
| p50 latency | 1,645 ms | 2,126 ms |

Across the 21 calls: minimum 576 output tokens, median 825, p90 1,131, maximum 1,306. **Five exceeded 1,024 and one exceeded 1,280** — the figure Sprint 13 had floated as the honest one.

Policy 0.5.0 sets the override to 2,000, which is the figure the recipe asked for from the start. The floor is measured; the headroom over 1,306 is judgment, and the file says so.

## Finding 3 — half the comparable calls changed outcome

Taking only requests served on both dates and truncated on neither — so the budget change cannot explain them — **8 of 16 flipped** pass to fail or fail to pass. Five of eight on cheap, three of eight on mid. One request on cheap emitted 655 output tokens on 29 November and 1,306 on 14 December, on the same prompt, same tier, same model.

Starting cheap pays only when `p_cheap > c_cheap / c_mid`, which on these costs is **56.0%**. The observed rate is 45.5% — five of eleven. Two more passing requests out of eleven take it to 63.6% and the answer reverses. The instrument has just demonstrated swings larger than two requests.

## Verdict

- The budget is fixed, and the rule it lacked is now in policy: **a ceiling is set only from a run in which no call reached it.**
- Mid leads on both dates — 64% against 40%, then 70% against 45% — and on the uncensored run all four corrections agree.
- The margin is nevertheless inside the measurement's own noise, so **the recommendation stays suspended** for `contradiction_report`. What it waits on has changed: not a budget, which is now correct, but repeats.
- "Always cheap" for the six synthetic task types is untouched. Nothing in this sprint measured them.

## What this cannot say

Nothing here is about correctness — `required_keys` is a shape check and no answer key exists for a real request, so a wrong report carrying four correct keys passes. One task type, one recipe, one provider, one attempt per request. Why the answers vary this much is not established.

## Next

Settling the tier question needs repeats, which the Sprint 7 benchmark had and the real-traffic harness never inherited. Three repeats over eleven requests on both tiers is 66 calls, about $0.028 at the rates measured here.

290 tests pass. `node scripts/conformance.mjs scripts/gateway` clean on 85 files.
