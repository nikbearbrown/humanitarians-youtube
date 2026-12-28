# Week 36 topic video: research and ANGLE (2026-12-24)

**Status: built and staged 2026-12-24. Angle A with B as closing act, measured and checked; see `PROOF-REVIEW.md` for the final scores.**

**Topic:** `claude-for-finance/nbb-behavioral-debiaser` (library film "Reference Class Forecasting: Replacing Hope with Base Rates", 15 beats, Kokoro af_kore). Decision record: `TOPIC-DECISION.md`.
**Formats (house rule):** one 16:9 long film (3840x2160) and one 9:16 Short (2160x3840), each its own script. Working title below; Tanmay may rename.

## 1. What the library film is, and the starting point
It applies three bias corrections (planning fallacy, overconfidence, integration costs) to one illustrative deal and compares an adjusted price with the deal price. It is a worked example of applying corrections. It does not examine how the corrections were measured or whether they can be added together. That question is the starting point; everything below is ours. None of its deal numbers, its inside/outside-view frame or its title is used.

## 2. Research: what is true and checkable (to be sourced line by line in FACTCHECK; `[VERIFY]` until then)
- **Omitted-variable bias.** In a regression of an outcome on one cause alone, the slope equals that cause's own effect plus the effects of the other causes weighted by how strongly they move with it: slope_i = a_i + sum over j of a_j x Cov(x_i, x_j) / Var(x_i). With uncorrelated causes the extra terms vanish. `[VERIFY: textbook statement, Wooldridge or Greene]`
- **Consequence for stacking.** For k causes of equal effect and equal pairwise correlation r, the single-cause slopes sum to (1 + (k-1) r) times the true total. The scratch run below matches this. `[VERIFY: derivation written out in FACTCHECK]`
- **Joint fit recovers the total.** Fitting all causes together returns each cause's own effect. With equal correlation r, the variance of one cause's estimate grows like 1 / (1 - r^2) for two causes (the variance inflation factor, VIF = 1 / (1 - R^2)), while the variance of the *sum* of the estimates scales like 1 / (1 + (k-1) r) and so *falls* as r rises. That is why the total stays well determined while the split does not. `[VERIFY: both formulas, then confirm by repeated-sample simulation before any claim]`
- **Boundary.** All of this concerns the model we build. Whether any real forecaster's haircuts were measured one cause at a time, or how correlated real causes are, is not established here and is not claimed.
Sources to cite (verify before Gate P): a regression textbook for omitted-variable bias and VIF (Wooldridge, *Introductory Econometrics*; or Greene, *Econometric Analysis*); the library film only as the starting point it is, not as a source.

## 3. Measurement plan (what the angle commits to)
**Scratch check already run (2026-12-24, not the film's code):** three causes, effect 0.10 each, single-cause slopes stacked, 400,000 deals per setting. Ratio of stacked to true: 1.00, 1.50, 2.00, 2.50 at correlation 0, 0.25, 0.50, 0.75, matching 1 + (k-1) r.

**The film's own code (to build, own numbers, one script, seeded):**
- **Model:** log overstatement = sum over causes of (effect x exposure) + noise. Exposures drawn with a chosen correlation matrix. Both continuous exposures and binary present/absent exposures (haircut = mean overstatement when present minus when absent), since haircuts in practice come from "with and without" comparisons.
- **Single-cause haircuts** measured on a historical sample, then **stacked** on a new deal; compared with the true total and with the **joint-fit** total.
- **Sweeps (MEASUREMENTS.md):** correlation 0 to 0.9; number of causes k = 2 to 6; unequal effect sizes; sample size of the historical set (for B) from tens to thousands, with spread over repeated samples (many seeds), not a single run.
- **Outputs:** stacked / true ratio against correlation and k; the pricing consequence (the share of fairly priced simulated deals rejected after stacking, against after the joint-fit total); for B, the spread of each cause's estimated share against the spread of the total, as correlation rises.
- **Checks before any claim:** correlation-0 case returns ratio 1; closed form agrees with simulation across the grid; two independent implementations of the single-cause slope agree; results stable across seed sets.
- **Compute:** seconds on one core; no heavy jobs, but run with `nice` and one job at a time as the house habit.
- **Fallback:** if unequal effects or binary exposures change the factor, the film states the measured factor for that case and gives the closed form only where it was confirmed.

## 4. Candidate angles (chosen: A with B closing)
| | Angle | Verdict |
|---|---|---|
| **A** | **"Counted Twice"**: separately measured haircuts, stacked, overshoot by 1 + (k-1) r | **Chosen** |
| B | "Report the Total, Not the Split": the joint fit gets the total right though the split is unstable | **Closing act of A** |
| C | "Three Haircuts, One Cause" | Not chosen; psychology-of-optimism framing easiest to over-claim |

## 5. A: "Counted Twice" (slug `counted-twice`)
**Claim:** when each correction for a bias is measured on its own, it also carries the effect of the causes it travels with; add the corrections together and the total overshoots by a factor that grows with how correlated the causes are. The fix is to estimate the causes jointly and report the total with its range, not a list of per-cause numbers.
**Hook (an action with a result; numbers filled from MEASUREMENTS, not before):** "I priced a simulated deal correctly. Then I applied three haircuts, each one measured honestly from past deals, and my model said no. I had counted the same thing [N] times." (the figure and the factor from the run of record.)
**Teachable move for the viewer:** before adding up adjustments, ask of each one whether it was measured holding the others fixed.
**Shape (derived from the subject, not a question list):** one correction that **grows**. Start with a single cause where its haircut is exact; add a second cause that moves with it and watch the stack overshoot; add a third; then turn the correlation dial and see the factor climb as 1 + (k-1) r. Last act: the joint fit, where each cause's share wobbles from sample to sample but their sum holds still.
**Beats (about 10 to 12):** cold open (a fairly priced deal rejected); one cause, one honest haircut; where a haircut comes from (with and without, from past cases); the second cause that travels with the first; the haircut absorbs it; stacking two; stacking three; the dial (correlation against overshoot); the rule 1 + (k-1) r, with the measured points on it; the fix (fit together); the split wobbles, the total does not; what this does and does not say (our model, chosen causes and correlations); the viewer's own check.
**Short:** one arc: a fair deal rejected, the same effect counted twice, the dial, the viewer's question ("measured holding the others fixed?").
**Tone:** first person, learning register; own measurements first, algebra as explanation; no claim beyond our model; no critique of the library film or anyone's work.

## 6. Uniqueness (five axes: claim, teachable move, shape, hook, vocabulary)
- **Fellows (origin/main, 2026-12-24):** nothing on stacked or overlapping corrections, double counting adjustments, or correlated biases (method and limits in TOPIC-DECISION.md). Nearest: Sanjana R. (reference class for effort estimates), Kehinde O. (shrinkage), calibration films, Sudhanva D. (winner's curse). Different claim and object from each.
- **Library:** the reel and its M&A sibling apply the corrections; neither tests combining them.
- **Our earlier films (Weeks 15 to 35):** no film on haircuts, stacking or double counting (grep). **Echoes to audit before Gate P:** any earlier "two measurements of the same thing" or "adding up" narrations; run `uniqueness_lint.py` on the drafts and compare against Weeks 30 to 35 for shared phrases.
- **Vocabulary to watch in the lint:** "adding up", "counted twice", "overlap", "adjustment", "correction", "depends on".

## 7. Risks and decisions for Tanmay
1. **Scope:** claims are about our model. The film must not say real forecasters, analysts or firms stack haircuts this way, or that real causes are correlated by any amount. One closing statement of what the simulation does and does not show; FACTCHECK marks each sentence "model" or "textbook".
2. **Finance framing:** a deal price is only the running example, illustrative and simulated; no real company, deal or price; no investment advice. Consider a neutral object (a forecast, a project estimate) if the deal framing draws attention to advice.
3. **Two-act length:** A is the claim, B is the fix. Keep B to two beats so the film stays one claim; cut B from the Short.
4. **Closed-form claims:** state only what the simulation confirms; the B variance formulas stay `[VERIFY]` until the repeated-sample run agrees.
5. **Channel-safety:** library film's numbers, title and frame are not used; own code, data and wording; no third-party visuals.
