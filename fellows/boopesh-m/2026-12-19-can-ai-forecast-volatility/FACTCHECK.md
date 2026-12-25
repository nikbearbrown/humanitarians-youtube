# FACTCHECK — Can AI Forecast Volatility? (16:9 + Short)

**Week covered:** 13–19 Dec 2026
**Built:** 18–19 Dec 2026

Boopesh M. · claims checked 2026-12-19 (UTC) against a double run of the code (byte-identical outputs).

Status: checked by Claude (Claude Code) on 19 Dec 2026 (UTC; evening of 18 Dec in New York); every row below is ✓.
Boopesh has not yet signed off on the claims (his approval covers the narrator voice only).

Every number in the film comes from `code/results.json`, written by `code/volatility.py` (numpy simulation,
seed 20261218, single-threaded BLAS; scipy's Nelder-Mead for the GARCH likelihood and `lfilter` for the variance
recursion). It was run twice and both outputs were byte-identical (`code/determinism.txt`). `make_sheet.py`
asserts each spoken number against results.json before it writes the beat sheets, and the scenes read
results.json at render time. **The market is synthetic.** It is a GARCH(1,1) process with normal shocks and zero
mean, ω = 0.02, α = 0.08, β = 0.90 (daily returns in percent; long-run volatility exactly 1% a day). There are no
real prices in it.

## Sources

| Source | Status | What it supports |
|---|---|---|
| Engle R.F., *Autoregressive Conditional Heteroscedasticity with Estimates of the Variance of United Kingdom Inflation*, Econometrica 50(4), 1982 | ⚠️ **NOT READ.** JSTOR, econometricsociety.org and RePEc are blocked from this machine; a GitHub code/filename search found no copy. Title, journal, volume and year are from web-search result listings only (snippets). | Credited in B70 and the outro as the origin of the ARCH idea (today's variance depends on recent squared shocks). Nothing quoted; no claim about the paper's content beyond the name of the idea. |
| Bollerslev T., *Generalized Autoregressive Conditional Heteroskedasticity*, Journal of Econometrics 31(3), 1986, pp. 307–327 | ⚠️ **NOT READ.** The publisher, RePEc/IDEAS and the free EERI working-paper host (eeri.eu, HTTP 403 from the proxy) are blocked; no GitHub copy found. Bibliographic details from web-search result listings only (snippets). | Credited in B70 and the outro as the origin of GARCH(1,1), the model used to build the market and as forecast 2. The model equation on screen is the standard GARCH(1,1) recursion as implemented in `code/volatility.py`, not taken from the paper's text. |

Nothing else is cited. The film says "the ideas come from" these two papers; it does not claim what they found.

## Claims

| # | Beat | Claim (as spoken / shown) | Verdict | Source / derivation | Fix |
|---|---|---|---|---|---|
| 1 | B00 | "this is an AI voice reading my script" | ✓ PASS | Kokoro `am_onyx`, metadata.voice_kokoro; approval recorded by the coordinator from Boopesh's own words (18 Dec) | — |
| 2 | B00 (screen) | "direction: 49.6% of days right, a coin flip"; "GARCH: 89% less error than the long-run average"; "learned ridge model: 35% less, never beats GARCH" | ✓ PASS | `main.direction.learned_logistic` 0.4956; `main.scores.garch.rmse_sigma_cut_vs_longrun` 0.894; ridge 0.349; `markets_train10.summary.ridge_beats_garch` 0 of 200 (and 0 in the main market) | — |
| 3 | B10 | Nobody can reliably say which way prices move tomorrow; how much they move is different; big moves bunch together | ✓ PASS (for this market) | B30 numbers: direction ≈ 50%; size autocorrelation 0.09–0.16 at lags 1–20. Said as the idea of the film, shown on a synthetic market | — |
| 4 | B20 | "I built the market myself, with a GARCH model: twenty years of synthetic daily returns" | ✓ PASS | params: 10 train + 10 test years of 252 days (5,040 days) after a 500-day burn-in | — |
| 5 | B20 | "moving about one percent a day in the long run" | ✓ PASS | √(ω / (1 − α − β)) = √(0.02 / 0.02) = 1.00% a day; sample sd of the 20 years 0.95 (`main.return_sample_sd`) | — |
| 6 | B20 | "I know the true volatility of every single day" | ✓ PASS | `simulate()` returns σ_t for every day; the scores compare forecasts with it | — |
| 7 | B20 | "Ten years train the models; the other ten test them" | ✓ PASS | models fitted on days 0–2,519 only; forecasts for days 2,520–5,039 use only earlier days | — |
| 8 | B20 (screen) | 250 test days of returns and a ±2 × true volatility band | ✓ PASS | `main.example` (test days 1,432–1,681, chosen by rule: centred on the test-year day of highest true volatility, 1.90%) | — |
| 9 | B30 | "Today's return says almost nothing about tomorrow's: their correlation is about zero" | ✓ PASS | `main.acf_returns` lag 1 −0.023; all 20 lags within ±0.032 (20 years of returns) | — |
| 10 | B30 | "A learned model calling up or down got forty-nine point six percent of test days right. That's a coin flip." | ✓ PASS | logistic regression on the last 5 returns, fitted on the training years: 49.56% of 2,520 test days; the 95% range for a fair coin over 2,520 days is 48.0–52.0% (shown on screen). Always-up 49.3%, same-as-today 49.2%. Over 200 more markets: mean 49.8%, range 46.8–52.4% | — |
| 11 | B30 | "the size of today's move does carry over: a correlation of about point one five, day after day" | ✓ PASS | `main.acf_size` (absolute returns): lag 1 0.150; lags 1–5 0.14–0.16; it stays positive at every lag to 20 (0.086 at lag 20, mean 0.128). "About 0.15" describes the first days; the bars on screen show the slow fade | — |
| 12 | B40 | One: the average of the last twenty days | ✓ PASS | `rolling`: mean of the last 20 squared returns, ending the day before the forecast day | — |
| 13 | B40 | Two: GARCH, fitted by maximum likelihood; "tomorrow's variance is a floor, plus a share of today's squared move, plus a share of today's variance" | ✓ PASS | Gaussian likelihood maximised with Nelder-Mead (3 starts) on the training years only: ω 0.0175, α 0.0917, β 0.8885 (true 0.02 / 0.08 / 0.90). Screen formula σ²ₜ₊₁ = ω + α rₜ² + β σₜ² (`assets/garch-formula-ink.svg`) is the recursion in `garch_var()` | — |
| 14 | B40 | Three: a ridge regression that picks its own weights for the last twenty squared moves | ✓ PASS | target r²ₜ₊₁, features r²ₜ … r²ₜ₋₁₉ with an intercept; penalty chosen from 10⁻²…10⁶ on the last 20% of training years (time order kept): λ = 10⁵, then refit on all training years. Learned weights 0.004–0.021 (shown), intercept 0.64 | — |
| 15 | B40 (screen) | weight on the move k days back: flat 1/20; GARCH fades slowly; ridge small | ✓ PASS | `main.garch_implied_weights` (α̂·β̂ᵏ⁻¹, 0.092 at k = 1, still 0.010 at k = 20); ridge weights from `main.fit.ridge_weights` | — |
| 16 | B50 | "Scored against the true volatility, and compared with just using the long-run average" | ✓ PASS | metric: root-mean-square error of the forecast volatility (√ of the variance forecast) against the true σ over the 2,520 test days; "cut" = 1 − RMSE / RMSE of the long-run average (the training years' average squared return, a constant) | — |
| 17 | B50 | the twenty-day average cuts the error by fifty-four percent; GARCH by eighty-nine; the learned model only thirty-five | ✓ PASS | RMSE 0.0939 / 0.0217 / 0.1334 vs 0.2048 for the long-run average → cuts 54.1% / 89.4% / 34.9% | — |
| 18 | B50 | "In storms, it reacts too slowly" | ✓ PASS | on the stormiest 10% of test days the ridge's mean absolute error is 0.273 points of volatility vs 0.017 for GARCH (0.085 vs 0.019 on other days); in the example window its forecast peaks at 1.35% while the truth peaks at 1.90% | — |
| 19 | B60 | "I ran two hundred more" markets | ✓ PASS | seeds 20261219…20261418, same parameters and procedure | — |
| 20 | B60 | the learned model beat the twenty-day average in a hundred and twenty-seven of them | ✓ PASS | `markets_train10.summary.ridge_beats_rolling` 127 / 200 (on the main market it did not: 0.133 vs 0.094) | — |
| 21 | B60 | "it never beat GARCH: zero out of two hundred" | ✓ PASS | `ridge_beats_garch` 0 / 200; mean cuts: 20-day 60.0%, GARCH 91.3%, ridge 61.9% | — |
| 22 | B60 | "these markets were built by GARCH, so GARCH has home advantage" | ✓ PASS (honest caveat) | the data-generating process is exactly GARCH(1,1), so forecast 2 has the right shape by construction | — |
| 23 | B70 | "The size of a move is forecastable; its direction isn't" | ✓ PASS (for this market) | rows 10, 11, 17 | — |
| 24 | B70 | "in real data you never see the true volatility" | ✓ PASS | true σ exists here only because the market is simulated | — |
| 25 | B70 | "Scored against actual squared returns, every gain shrinks to under seven percent" (screen: 4.8%, 6.6%, 4.4%) | ✓ PASS | mean squared error of the variance forecast against r²ₜ₊₁: cuts vs the long-run average 4.8% (20-day), 6.6% (GARCH), 4.4% (ridge). QLIKE cuts 3.5% / 5.3% / 3.6%. A single day's squared return is a very noisy measure of that day's variance | — |
| 26 | B70 | "Robert Engle's ARCH paper, from nineteen eighty-two, and Tim Bollerslev's GARCH, from nineteen eighty-six" | ✓ PASS (⚠️ papers not read) | bibliographic listings only (see Sources); cited for the idea, nothing quoted | — |
| 27 | B80 | the viewer's guess: with forty years of training data instead of ten, does the learned model catch GARCH? | ✓ PASS (answer: no) | `markets_train40`: ridge's mean cut rises from 61.9% to 73.7% but GARCH reaches 95.5%; ridge beats GARCH in 0 / 200. With 2 years: ridge 28.5%, GARCH 76.8% | — |
| 28 | B90 | outro credits: AI voice (Kokoro am_onyx), data: synthetic GARCH market, ideas: Engle (1982), Bollerslev (1986) | ✓ PASS | metadata.voice_kokoro; code/volatility.py; Sources table above (papers ⚠️ not read) | — |

## What the numbers do not say
- They are about one synthetic market built by GARCH(1,1) and 200 more like it. Real returns have fat tails,
  jumps, leverage effects and changing regimes; none of that is in this market.
- A different learned model (more features, a neural network, more data) could do better than this ridge
  regression; the film tests one small learned model.
- Scored the way a real analyst would score them (against squared returns), all three forecasts improve on the
  long-run average by only 4–7%.
