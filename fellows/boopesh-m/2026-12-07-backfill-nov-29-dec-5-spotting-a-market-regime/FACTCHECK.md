# FACTCHECK — Spotting a Market Regime (16:9 + Short)

**Backfill for the week of 29 Nov – 5 Dec 2026, made on 7 Dec 2026.**

Boopesh M. · checked 2026-12-07

Every number in the film comes from `code/results.json`, written by `code/regime_hmm.py`
(numpy only; seeds 20261129 for training, 20261205 for the held-out series). It was run twice and
both outputs were byte-identical (`code/determinism.txt`). `make_sheet.py` asserts each spoken
number against results.json before it writes the beat sheets, and the scenes read results.json
at render time. **The market is synthetic.** Daily returns are drawn from a two-state hidden Markov
chain that the script itself defines. There are no real prices in this folder.

## Sources

| Source | Status | What it supports |
|---|---|---|
| Hamilton J. D., *A New Approach to the Economic Analysis of Nonstationary Time Series and the Business Cycle*, Econometrica 57(2), 1989 | ⚠️ **NOT READ.** JSTOR, the Econometric Society site, RePEc/IDEAS and the author's UCSD pages are blocked from this machine, and no GitHub mirror of the paper was found (one R replication repo, `ccsegurag/hamilton-1989-markov-switching-R-replicated`, holds code and data only). Page numbers (357–384) and the JSTOR id (1912559) were seen only in search listings. **Nothing from the paper is quoted or paraphrased**, and none of its results appear | the B70 line "The idea goes back to James Hamilton's paper on regime switching, from 1989", the on-screen "Read more: Hamilton (1989), Econometrica 57(2)", and description.txt. That the 1989 paper is the origin of Markov regime switching in econometrics is a characterization from search listings and citing pages ⚠️ |
| `code/regime_hmm.py` (this folder) | Written and run for this video | every number on screen and in the narration |

**How this model differs from Hamilton's.** Hamilton's 1989 model (as described in citing sources ⚠️)
lets the mean growth rate of an autoregressive series switch between states. The model here is a
simpler two-state Gaussian HMM on i.i.d. daily returns, where both the mean and the volatility switch.
The film calls it "a two-state hidden Markov model" and credits Hamilton only for the idea.

## The model and the run (code/run.log)

| Item | Value |
|---|---|
| True model (percent per day) | calm μ +0.05, σ 0.80; stormy μ −0.10, σ 1.60; stay calm 0.99, stay stormy 0.96; each series starts calm |
| Series | 2 × 2,520 days ("ten years" = 2,520 / 252 trading days) |
| Training series | 377 stormy days (15.0%), 17 storms |
| Held-out series | 602 stormy days (23.9%), 27 storms |
| Baum–Welch start guess | μ 0.0438 / 0.0438, σ 0.4842 / 1.4527 (0.5× and 1.5× the sample std), stay 0.9 / 0.9 |
| Baum–Welch | 143 iterations; log-likelihood −3544.510 → −3371.276, never decreasing |
| Learned | μ +0.0862 / −0.1953, σ 0.8130 / 1.5594, stay calm 0.9915, stay stormy 0.9543 |
| "Stormy" flag | P(stormy) > 0.5 |

## Claims

| Beat | Claim (as spoken / shown) | Verdict | Evidence |
|---|---|---|---|
| B00 | "this is an AI voice reading my script" | ✓ | Kokoro `am_onyx`; metadata.voice_kokoro; approval in metadata.approvals.voice (Boopesh, recorded by the coordinator) |
| B00 | composer lines: "real time: 89% of days labelled right", "a new storm noticed a median 2 days late", "short storms: 5 of 8 missed" | ✓ code | test.acc_realtime 0.8925; test.lag_on_median 2.0; test.short_missed 5 of short_storms 8 |
| B10 | "Markets seem to switch moods, between calm stretches and stormy ones" | framing | the premise of regime models (⚠️ general background, not measured here). The film then tests it only on a synthetic market |
| B10 | "A model can't see a storm coming. But it can notice one, a few days in." | ✓ by construction + code | the forward filter uses only past returns, and the switch odds are constant (1% a day), so nothing in the model anticipates a switch. Median real-time delay 2 days (B60) |
| B20 | "ten years of synthetic daily returns" | ✓ code | 2,520 days per series |
| B20 | "Calm days move about point eight percent" / screen "moves ~0.8% a day" | ✓ code | true σ_calm = 0.80 (standard deviation of a day's return; the average absolute move is σ·√(2/π) ≈ 0.64%). "about" covers this |
| B20 | "Stormy days move twice as much, and drift down" | ✓ code | σ_stormy 1.60 = 2 × 0.80; μ_stormy −0.10%/day |
| B20 | "I know exactly when every storm began" / shaded stretches | ✓ code | the true states are saved with the returns (results.json window.truth) |
| B20 | screen: "500 of 2,520 held-out days" | ✓ code | window days 1640–2139 of the held-out series (9 whole storms inside) |
| B30 | stays 99% / 96%, switches 1% / 4% | ✓ code | true A |
| B30 | "each day the model updates its belief: yesterday's belief, times the odds of switching, times how well today's return fits" + the formula | ✓ code | `a = (alpha[t - 1] @ A) * b[t]`, then normalised (see Math) |
| B40 | "learns from one ten-year series, with the Baum-Welch algorithm" from "a vague guess" | ✓ code | training series only; start guess in the table above |
| B40 | "calm days moving point eight one percent, and stormy days one point five six; the truth was point eight and one point six" | ✓ code | learned σ 0.8130 / 1.5594 |
| B40 | "A storm lasts another day ninety-five percent of the time; truly, ninety-six" | ✓ code | learned stay_stormy 0.9543; true 0.96 |
| B40 | "The drift was harder: minus point two percent a day, against a true minus point one" | ✓ code | learned μ_stormy −0.1953 (rounds to −0.2); true −0.10. The calm drift (not shown) was also off: +0.0862 learned vs +0.05 true |
| B40 | "Volatility is what gives a regime away" | ✓ interpretation of the run | volatilities are recovered within 3%; drifts are off by 70–95%. Sensitivity (below): the more the volatilities differ, the better the recovery |
| B50 | "a second ten-year series it never saw" | ✓ code | held-out seed 20261205; parameters frozen after training |
| B50 | "With hindsight, using later days too, ... ninety-four percent" | ✓ code | smoothed (forward–backward) accuracy 0.9444 |
| B50 | "In real time, using only the past, eighty-nine" | ✓ code | filtered (forward only) accuracy 0.8925 |
| B50 | "Calling every day calm would score seventy-six, since most days are calm" | ✓ code | 1 − 602/2,520 = 0.7611 |
| B60 | "Here's one storm" (held-out day 380, 25 days long) | ✓ code | example = the first storm longer than 20 days that was caught; its delay equals the median (asserted) |
| B60 | "crosses fifty percent two days in, then wobbles for about two weeks before it's sure" | ✓ code | P(stormy) real time on days 0,1,2 of the storm: 0.338, 0.442, 0.659; it drops below 0.5 again on day 4 and stays above 0.5 from day 15 to the end of the storm (asserted in make_sheet.py). Day 2 → day 15 ≈ two weeks |
| B60 | screen: hindsight line is clean | ✓ code | smoothed P(stormy) ≥ 0.86 on every day of that storm |
| B60 | "Across the twenty-one storms it caught, the median delay was two days; the worst, eleven" | ✓ code | caught 21 of 27; delays (days after the storm's first day) median 2.0, mean 3.81, max 11 |
| B70 | "Eight storms lasted five days or less, and in real time it missed five of them" | ✓ code | short storms (≤ 5 days): 8; never flagged in real time: 5. Of the 19 longer storms, 1 was missed |
| B70 | "This market also had exactly two regimes, by design" | ✓ | the simulator has two states |
| B70 | "The idea goes back to James Hamilton's paper on regime switching, from 1989" | ⚠️ bibliographic only | see Sources |
| B80 | the "guess first" question (1.5× volatility: longer or shorter delay?) | ✓ code | sensitivity row σ_stormy 1.20: median delay 6 days (vs 2), see PROMPTS.md |
| B90 | "Data: synthetic returns (code/regime_hmm.py)"; "Backfill for 29 Nov – 5 Dec 2026, made 7 Dec 2026" | ✓ | — |

## Math (the one formula)

α_t(j) ∝ [ Σ_i α_{t−1}(i) a_ij ] · b_j(r_t), typeset by `code/make_formula.py` with the toolkit's
`typeset_math.py` (MathText → SVG, no LaTeX).

- α_t(j) = P(state_t = j | r_1 … r_t), the real-time (filtered) belief; ∝ means "then rescale so the two
  beliefs add to 1". a_ij = P(state_t = j | state_{t−1} = i). b_j(r_t) = Normal pdf of today's return
  under state j.
- Code: `forward()` in regime_hmm.py, `a = (alpha[t - 1] @ A) * b[t]; alpha[t] = a / a.sum()`.
- The hindsight curve is γ_t(j) ∝ α_t(j) β_t(j) from `backward()` (not shown as a formula).
- Baum–Welch re-estimates π, A, μ, σ from γ and ξ (`baum_welch()`); the log-likelihood never decreased
  over the 143 iterations (smallest step +7.1e−10).

## Sensitivity (same seeds; only the stormy volatility changes)

| Stormy σ (× calm) | Real time | Hindsight | Median delay | Mean delay | Storms missed |
|---|---|---|---|---|---|
| 1.20 (1.5×) | 83.4% | 87.8% | 6 days | 6.82 | 10 / 27 |
| **1.60 (2×, the film)** | **89.3%** | **94.4%** | **2 days** | **3.81** | **6 / 27** |
| 2.40 (3×) | 94.6% | 97.4% | 0 days | 1.57 | 4 / 27 |

## Honest notes

- **The stormy volatility was chosen after seeing one run.** The first run used 3× the calm volatility
  (σ 2.40). Storms were then so obvious that the median delay was 0 days, which made the "delay" part
  of the story disappear. It was changed to 2× (σ 1.60) before any narration was written. Both settings,
  and a third (1.5×), are in the sensitivity table, run by the same script, so the choice is visible.
- Seeds were fixed before the first run and not changed.
- "Accuracy" counts days. Stormy days caught in real time (recall) were 70.6%, and 81.9% of real-time
  stormy flags were right (precision); with hindsight 86.4% and 90.0%. Not spoken; in run.log.
- The real-time flag flickers: 54 separate runs of "stormy" flags on the held-out series, 12 of which
  start on a calm day (false alarms). Not spoken; the B60 "wobbles" shows one example.
- The delay back to calm (not spoken): median 3 days, max 13.
- A real market need not have two regimes, Gaussian returns or constant switching odds. The film says
  only that this market had exactly two regimes by design.
