# FACTCHECK — The 1/N Surprise (16:9 + Short)

**Week covered:** 6–12 Dec 2026
**Built:** started 7 Dec 2026 (code, script, narration), finished 12 Dec 2026 (renders; Saturday evening, New York time, which is 13 Dec in UTC), within the week; merged to main on 17 Dec

Boopesh M. · claims checked 2026-12-07; re-checked 2026-12-13 against a fresh double run of the code
(byte-identical to the 7 Dec outputs).

Status: checked by Claude (Claude Code) on 7 Dec 2026 and re-checked on 13 Dec 2026; every row below is ✓.
Boopesh has not yet signed off on the claims (his approval covers the narrator voice only).

Every number in the film comes from `code/results.json`, written by `code/one_over_n.py`
(numpy only, seed 20261207, single-threaded BLAS). It was run twice and both outputs were
byte-identical (`code/determinism.txt`). `make_sheet.py` asserts each spoken number against
results.json before it writes the beat sheets. **The market is synthetic.** It has 10 assets with
i.i.d. normal monthly excess returns whose true means and covariances I set: true average excess
return 1%, 2%, … 10% a year, volatility 20% a year for every asset, correlation 0.5 between every
pair. There are no real prices in it.

## Sources

| Source | Status | What it supports |
|---|---|---|
| DeMiguel V., Garlappi L., Uppal R., *Optimal Versus Naive Diversification: How Inefficient Is the 1/N Portfolio Strategy?*, Review of Financial Studies 22(5):1915–1953, 2009, doi:10.1093/rfs/hhm075 (Advance Access Dec 3, 2007) | **Read.** The author pages (london.edu, LBS research), the NBER draft, OUP and every university mirror tried were blocked from this machine (HTTP 403). The published PDF (39 pp.) was found inside a public GitHub replication repository, `MichaelKibsgaard/replicating_DEMIGUEL-2009-` (file `1_Article.pdf`, sha256 `718c3157d4da470da7073a6cf64602adad1c299f4a1a3b1e3e19d48fa0e8a0a0`), a library download of the publisher's PDF, not an author copy. A second copy in `nsusvitlana/MAS_NaiveVsMarkowitzStrategySharpeRatio` (`10.1.1.1031.3574.pdf`, sha256 `dc983c25…0f53`) has the same text apart from its download stamp. It was read, not redistributed. Read: abstract, introduction (pp. 1915–1921), §1 opening, §1.1, §1.2, start of §1.3, §2, §3.1 with Table 3, §4 with Proposition 1 and the Figure 1 discussion, §5.1–5.2 with Table 6. Not read: rest of §1.3–1.6, §3.2–3.4, §6, §7 in full, Appendices A and B (the proof) | B10 framing, B60 (14 models, 7 datasets, "none consistently better", Sharpe / CEQ / turnover, ~3,000 months for 25 assets, 60 or 120 months used in practice), B70 ("kinder to the optimiser"), the calibration of the synthetic market (true optimum Sharpe = 2 × the 1/N Sharpe), the tangency weights of eqs. 1 and 3, the Sharpe ratio of eq. 12, Proposition 1 re-run in code |

Nothing from any other paper is used. The fourth-century "divide your wealth into three" rule the
paper opens with is not used in the film.

## Claims

| Beat | Claim (as spoken / shown) | Verdict | Evidence |
|---|---|---|---|
| B00 | "this is an AI voice reading my script" | ✓ | Kokoro `am_onyx`, metadata.voice_kokoro; approval recorded by the coordinator from Boopesh's own words |
| B10 | Smart weights learned from noisy data often lose to equal weights; the culprit is estimation error | ✓ code + source | code: at 60 months the optimiser loses to 1/N in 55.5% of 1,000 histories (beats it in 44.5%). Paper abstract: "the gain from optimal diversification is more than offset by estimation error" |
| B20 | a synthetic market: ten assets, true average returns from one to ten percent a year, all equally risky | ✓ code | params: mu 1%…10% a year, vol 20% a year each, correlation 0.5 (excess returns over cash) |
| B20 | one investor splits equally; one knows the true numbers and holds the best mix; the optimiser sees five years and must estimate them | ✓ code | 1/N weights 10%; true tangency weights −80, −60, −40, −20, 0, 20, 40, 60, 80, 100% (`true_weights`); optimiser = sample tangency from 60 months |
| B20 (screen) | mini strips: flat 10% and the −80%…+100% ramp | ✓ code | same scale (0.5 units = 100%) for both |
| B30 | "one typical history" | ✓ rule fixed in code | the history whose out-of-sample Sharpe ratio is the median of 1,000 (#583, Sharpe 0.339). Not hand-picked |
| B30 | "Each estimate is off by about seven points a year" | ✓ code | mean absolute error of all 10,000 estimated means (1,000 histories × 10 assets) at 60 months: 7.12 percentage points a year; rms 8.91 (theory σ/√5 = 8.94). "Typical" = average size; single estimates vary |
| B30 | "neighbouring assets differ by one" | ✓ code | true means step by 1 point |
| B30 | "The worst asset looks like one of the best" | ✓ code | in history #583 asset 1 (true 1%) is estimated at 19.9%, tied 2nd-highest of the ten estimates (asserted: top 3) |
| B30 | "it buys the worst asset and shorts ones it should own" | ✓ code | that history's weights: asset 1 **+52%** (true best mix −80%); asset 7 −40% (true +40%), asset 10 −2% (true +100%) |
| B30 (screen) | "7 pts · typical error of each estimate", "1 pt · true gap between neighbours", "asset 1: true 1% · estimated at 20%" | ✓ code | as above (19.9% rounded) |
| B40 | Sharpe ratio = average return divided by risk | ✓ | paper eq. 12: mean excess return / its standard deviation. "Risk" = volatility. This is the one formula on screen (`assets/sharpe-fraction-ink.svg`, toolkit typeset_math.py) |
| B40 | "score them on new months" | ✓ code, with a definition | each portfolio is scored with the **true** means and covariances: Sharpe(w) = w′μ / √(w′Σw), i.e. what the chosen weights earn per unit of risk on new months from the same market, on average. Check with simulated data: 120 new months per history give realised averages of 0.324 (optimiser), 0.384 (1/N) and 0.737 (true optimum), the same picture |
| B40 | knowing the truth 0.74; equal split 0.37; optimiser averages 0.32 across a thousand histories | ✓ code | sharpe_opt 0.7416, sharpe_ew 0.3708, 60-month mean 0.3191 (median 0.339), 1,000 histories. Annualised (monthly × √12) |
| B40 | "beats the equal split less than half the time"; on screen "44.5% beat the equal split" | ✓ code | beat_ew 0.445 at 60 months. On realised 120-month scores the optimiser beat 1/N in 45.9% |
| B40 (screen) | histogram of the 1,000 scores | ✓ code | hist_60 (bins of 0.05); 6.6% of the histories score below zero |
| B50 | "needs twenty years of history to beat the equal split nine times out of ten" | ✓ code (grid) | share beating 1/N: 87.6% at 210 months, **90.4% at 240 months (20 years)**. Grid step there is 2.5 years |
| B50 | "the best mix is twice as good as the equal split" | ✓ code | 0.7416 / 0.3708 = 2.000 (exact by construction: S*² = S_ew² + N·var(μ)/(σ²(1−ρ)) = 4 S_ew²) |
| B50 | "Halve the differences between assets, and it needs more than a hundred years"; on screen marker "110 years" | ✓ code | scenario `smaller_edge`: true means 3.25%…7.75% (steps of 0.5 point instead of 1, same average), best mix 0.4905 vs 1/N 0.3708 (1.32×). Share beating 1/N: 87.3% at 100 years, 90.8% at 110 years |
| B60 | "In 2009, DeMiguel, Garlappi and Uppal tested fourteen optimising models on seven real datasets. None was consistently better than one over N." | ✓ source | abstract: "Of the 14 models we evaluate across seven empirical datasets, none is consistently better than the 1/N rule in terms of Sharpe ratio, certainty-equivalent return, or turnover" |
| B60 | "Calibrated to US stocks, their formula needs about three thousand months of data for twenty-five assets: two hundred and fifty years" | ✓ source + recomputed | abstract: "Based on parameters calibrated to the US equity market … around 3000 months for a portfolio with 25 assets". Proposition 1 (eqs. 25–27) re-run in code for Figure 1 panel E (S* = 0.15, S_ew = 0.12 monthly): 3,239 months for N = 25 and 6,470 for N = 50 (paper text: "more than 3000", "more than 6000"). 3,000 / 12 = 250 years |
| B60 (screen) | "data such models typically use: 60 or 120 months" | ✓ source | intro: "these portfolio models are typically estimated using only 60 or 120 months of data" |
| B60 (screen) | "RFS 22(5), 2009 · re-run in code: 3,239 months" | ✓ code | prop1_check.E |
| B60 (screen) | the 14 × 7 grid | ✓ illustrative | stands for 14 models × 7 datasets; it does not show any per-cell result |
| B70 | "Estimation error eats the optimiser's edge" (bar from 0.74 eaten down to 0.32) | ✓ code | the numbers of B40 |
| B70 | "a synthetic market with stable, normal returns, which is kinder to the optimiser than real markets" | ✓ source (as the paper argues it) | paper §5: returns i.i.d. normal; "this setup should favor the mean-variance model and its various extensions". Ours has the same assumptions |
| B70 | "a model that learns from data must beat the simple rule out of sample before you trust it" | ✓ opinion, matching the source | paper intro: 1/N "should serve as a natural benchmark to assess the performance of more sophisticated asset-allocation rules" |
| B80 | the viewer's guess: with fifty assets, more data or less? | ✓ answer: more | Proposition 1 (both terms grow with N); re-run: panel E needs 3,239 months for 25 assets and 6,470 for 50 |
| B90 | "Data: synthetic market", "Paper: DeMiguel, Garlappi & Uppal, RFS 2009" | ✓ | — |

## Math (MATH-TYPESETTING.md)

On-screen formula (B40, Short B30): Sharpe ratio = average return / risk, typeset by
`code/make_formula.py` (toolkit `typeset_math.py`, MathText → SVG; the words "Sharpe ratio =" are set
as serif text beside the fraction). Definition: paper eq. 12, SR = μ̂ₖ / σ̂ₖ of excess returns.
Annualisation used on screen: monthly SR × √12 (i.i.d. returns).

Optimiser weights (not shown as a formula): ŵ = Σ̂⁻¹μ̂ / |1′Σ̂⁻¹μ̂| (paper eqs. 1 and 3), with μ̂ the
sample mean and Σ̂ the sample covariance (denominator M − 1; the scale does not change the Sharpe ratio).

Check of the market design: with equal volatility σ and equal correlation ρ,
S*² = S_ew² + N·var(μ)/(σ²(1 − ρ)). Here S_ew² = 0.1375 and N·var(μ)/(σ²(1 − ρ)) = 10 × 0.000825 / 0.02
= 0.4125 (annual), so S*² = 0.55 = 4 S_ew² and S* = 2 S_ew exactly (code: 0.7416 and 0.3708).
The tangency weights are ∝ μᵢ − 5%, giving −80% … +100% (code: `true_weights`).

## Honest notes

- **Calibration choice.** I chose the means so that the true best mix has exactly twice the 1/N
  Sharpe ratio, following the paper's Figure 1 calibration ("the Sharpe ratio for the 1/N strategy
  is about half of that for the in-sample mean-variance strategy"). In-sample Sharpe ratios overstate
  the true ones, so this is generous to the optimiser. The paper's US-stock calibration (Figure 1
  panels E/F, Table 6) has a much smaller edge, and there the optimiser needs far longer. The
  "differences halved" scenario shows the direction of that effect.
- **Before settling on this design** I tried a one-factor market like the paper's §5.1 (betas 0.5–1.5,
  idiosyncratic volatility 10–30%) in a scratch prototype. With zero mispricing, the best mix was barely
  better than 1/N (Sharpe 0.134 vs 0.133 monthly), and the optimiser never beat 1/N in 400 histories at
  any window up to 3,840 months. Adding mispricing made the true best mix a large long-short portfolio
  that is harder to explain. The equal-risk, equal-correlation market keeps the one idea visible.
  Its numbers were fixed before the main run (means 1…10%, 20% volatility, correlation 0.5).
- **Our Sharpe measure differs from the paper's.** We score each history's weights with the true
  parameters (scale-free, so a portfolio with huge leverage is not penalised for it). The paper runs a
  rolling window through one long simulated series and takes the Sharpe ratio of the resulting
  returns, so month-to-month swings in leverage hurt it. That is why its sample mean-variance
  Sharpe ratios in Table 6 (e.g. −0.0019 monthly for N = 10, M = 120) are much lower than ours. Our
  numbers are not comparable to its tables, and the film does not compare them.
- **The paper's own criterion is stricter.** Proposition 1 compares certainty-equivalent returns, which
  also penalise wrong leverage. Applied to this synthetic market it gives 341 months (28 years) for
  the main scenario and 1,225 months for the smaller edge, longer than our Sharpe-based 20 and 110 years.
- **Grid resolution.** The crossings are read off a grid of windows (60 … 6,000 months). The 1,320–1,680-month
  points were added after the first run showed a coarse step between 100 and 150 years (87.3% → 96.8%);
  the narration was changed from "a hundred and fifty years" to "more than a hundred years". **Correction (13 Dec):**
  the 7 Dec notes said this happened before any audio was used, but the B50 audio had already been generated from
  the old sentence (the beat sheet still held "a hundred and fifty years" when the voice was made). On 13 Dec only
  B50 was re-voiced from the corrected sentence (14.52 s → 14.59 s); the film now says "more than a hundred years".
- **At five years the optimiser is not hopeless.** It wins in 44.5% of histories and its average is close to 1/N
  (0.32 vs 0.37). The surprise is that a strategy chasing a 0.74 target lands below 0.37 on average. The narration
  says "often loses" and "less than half the time", not "always loses".
