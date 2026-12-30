# FACTCHECK — Can AI Find a Market's Hidden Drivers? (16:9 + Short)

**Backfill.**

- **Week covered:** 20–26 Dec 2026 (week 11)
- **Built:** 28 Dec 2026, New York time

Boopesh M. · claims checked 2026-12-28 (New York; the machine clock reads UTC, 5 hours ahead) against a double
run of the code (byte-identical outputs).

Status: checked by Claude (Claude Code) on 28 Dec 2026 (New York time); every row below is ✓.
Boopesh has not yet signed off on the claims (his approval covers the narrator voice only).

Every number in the film comes from `code/results.json`, written by `code/hidden_drivers.py` (numpy only,
seed 20261228, single-threaded BLAS). It was run twice and both outputs were byte-identical
(`code/determinism.txt`). `make_sheet.py` asserts each spoken number against results.json before it writes the
beat sheets, and the scenes read results.json at render time. **The market is synthetic.** 50 stocks, 10 years
of 252 trading days, daily returns in percent: rᵢ = bᵢ₁ f₁ + bᵢ₂ f₂ + bᵢ₃ f₃ + eᵢ. Driver 1 ("the whole market")
has a standard deviation of 1.0% a day and loadings 1.0 + 0.3z; driver 2 ("a sector") 0.7% a day, loadings +0.8
(stocks 1–25) or −0.8 (stocks 26–50) plus 0.2z; driver 3 ("interest rates") 0.5% a day, loadings 0.6z; each
stock's own noise has a standard deviation drawn between 1.0% and 2.0% a day. All draws are independent normals.
The names "market", "sector" and "interest rates" are labels I gave the three drivers; nothing in the simulation
is a real market, sector or interest rate. There are no real prices in it.

## Sources

| Source | Status | What it supports |
|---|---|---|
| Connor G., Korajczyk R.A., *Performance measurement with the arbitrage pricing theory: A new framework for analysis*, Journal of Financial Economics 15(3), 1986, pp. 373–394 | ⚠️ **NOT READ.** The publisher (sciencedirect.com) and the Maynooth University repository copy (mural.maynoothuniversity.ie) were refused by this machine's network proxy (HTTP 403); a GitHub search found no copy. Title, journal, volume, issue, pages and year are from web-search result listings only (RePEc and Kellogg listings, snippets). | Credited in B70, the outro and the description as a source of the idea of estimating hidden market factors with principal components. Nothing quoted; no claim about what the paper found. |
| Avellaneda M., Lee J.-H., *Statistical arbitrage in the US equities market*, Quantitative Finance 10(7), 2010, pp. 761–782 | ⚠️ **NOT READ.** The publisher (tandfonline.com), SSRN, the authors' NYU pages and two other hosts of copies (traders.berkeley.edu, web.stanford.edu) were refused by the proxy (HTTP 403); a GitHub search found no copy. Bibliographic details from web-search result listings only (RePEc, publisher listing). | Credited in B70, the outro and the description as an example of PCA factors used in trading. Nothing quoted; no claim about its strategies or results. |

Nothing else is cited. The narration says "the ideas come from the two papers on screen"; it does not claim
what they found. The authors' surnames are shown on screen but not spoken: Kokoro's phonemizer reads
"Korajczyk" and "Avellaneda" in ways I could not confirm as right (kˈɔːɹɐdʒkzˌɪk, ˈævɪlˌeɪndə), and I did not
want to guess at anyone's name.

## Claims

| # | Beat | Claim (as spoken / shown) | Verdict | Source / derivation | Fix |
|---|---|---|---|---|---|
| 1 | B00 | "This is a backfill for the week of December twentieth to twenty-sixth" (the build date is not said in the video, at Boopesh's request) | ✓ PASS | Week 11 = Sun 20 – Sat 26 Dec 2026; this folder was built on Mon 28 Dec 2026, New York time (code run 22:41 UTC = 17:41 EST, `code/determinism.txt`) | — |
| 2 | B00 | "this is an AI voice reading my script" | ✓ PASS | Kokoro `am_onyx`, metadata.voice_kokoro; the approval is recorded by the coordinator from Boopesh's own answer (not by this builder) | — |
| 3 | B00 (screen) | "component 1 vs the true market: correlation 0.97"; "3-component hedge: 67% less risk (market only: 40%)"; "weakest driver, interest rates: only 0.71" | ✓ PASS | `main.corr[0][0]` 0.9746; `main.hedge.risk_drop.pca3` 0.6659, `market_only` 0.3953; `main.corr[2][2]` 0.7076 | — |
| 4 | B10 | stocks move together because a few hidden forces push many at once: the whole market, a sector, interest rates | ✓ PASS (for this market) | That is how the synthetic market is built (`build()`); said as the idea of the film. Real markets are described this way in factor models (the cited papers), not shown here | — |
| 5 | B20 | "a synthetic market: fifty stocks, ten years of daily returns" | ✓ PASS | params: 50 stocks, 5 + 5 years of 252 days (2,520 days) | — |
| 6 | B20 | "Each stock is pushed by three hidden drivers I chose, plus its own noise" | ✓ PASS | rᵢ = bᵢ₁f₁ + bᵢ₂f₂ + bᵢ₃f₃ + eᵢ (`build()`); on screen as r = b₁f₁ + b₂f₂ + b₃f₃ + e, for each stock (the stock index dropped; `code/make_formula.py`) | — |
| 7 | B20 | "Because I built it, I know the truth" | ✓ PASS | the true drivers F and exposures B are returned by `build()` and used only for scoring | — |
| 8 | B20 | "Five years are for learning; five for testing" | ✓ PASS | PCA, the hedge betas and the rebuild regressions use days 1–1,260 only; scores use days 1,261–2,520 | — |
| 9 | B20 (screen) | 50 lines, one per stock, running total of daily moves over 10 years | ✓ PASS | `main.picture.cum_every5` (cumulative sum of daily % returns, every 5th day); stocks 1–25 teal, 26–50 accent | — |
| 10 | B30 | PCA "is unsupervised: nobody tells it what the drivers are" | ✓ PASS | `pca()` receives only the learning-half return matrix | — |
| 11 | B30 | "It finds the directions in which stocks move together most" | ✓ PASS | eigenvectors of the covariance matrix of demeaned returns, ranked by eigenvalue (variance explained) | — |
| 12 | B30 | "Its top three components explain forty percent of the day-to-day movement" | ✓ PASS | top 3 eigenvalues / sum of all 50 = 0.3962 (learning half). "Day-to-day movement" = total variance of daily returns across the 50 stocks. On the test half the learned top three capture 39.1% | — |
| 13 | B30 | "The true share is thirty-five; PCA overstates it a little, because it also soaks up noise" | ✓ PASS | true share = trace(B Σ_f Bᵀ) / (that + Σ noise variances) = 0.3515 (from the model's parameters). Over 200 more markets the top-three share is above the true share in 200 of 200, by 3.9 points on average (max 5.6) | — |
| 14 | B30 (screen) | shares of components 1–10: 27%, 9%, 3%, then about 2% each, "small and flat: noise" | ✓ PASS | `main.share_learn`: 0.273, 0.092, 0.031, then 0.023 … 0.019 | — |
| 15 | B40 | "I checked on the test years" | ✓ PASS | component scores on the test half = (test returns − learning-half means) × learned loadings; compared with the true driver series of the same days | — |
| 16 | B40 | "Component one tracks the true market with a correlation of point nine seven" | ✓ PASS | `main.corr[0][0]` 0.9746 (sign ignored, as PCA's sign is arbitrary) | — |
| 17 | B40 | "Component two tracks the sector at point nine two: it split the stocks into my two groups" | ✓ PASS | `main.corr[1][1]` 0.9158; learned loadings of component 2 are positive for all of stocks 1–25 and negative for all of stocks 26–50 (`main.picture.learned_loadings[1]`, asserted in make_sheet.py) | — |
| 18 | B40 | "Component three, interest rates, the weakest driver, only point seven one" | ✓ PASS | `main.corr[2][2]` 0.7076; rates has the smallest standard deviation (0.5% a day) and the smallest exposures. Component 3 also correlates 0.18 with the sector driver: it is partly a blend | — |
| 19 | B40 (screen) | true exposures (ghost) vs learned loadings (teal) per stock | ✓ PASS | `main.picture.true_loadings`, `learned_loadings`; learned loadings rescaled by least squares onto the true scale for the drawing only (a component's scale is arbitrary) | — |
| 20 | B50 | "a portfolio of ten stocks, all from one sector" | ✓ PASS | stocks 1–10, equal weights; all in the +0.8 sector group | — |
| 21 | B50 | "hedging with the market alone cuts its daily risk by forty percent" | ✓ PASS | market-only hedge: short β × the equal-weight index of all 50 stocks, β = 0.948 by least squares on the learning half. Test-half daily standard deviation 0.685% vs 1.133% unhedged → cut 39.5% | — |
| 22 | B50 | "Hedging with the three learned components cuts it by sixty-seven" | ✓ PASS | weights w − V₃V₃ᵀw (the portfolio's exposure to the three learned components removed, set up on the learning half): test-half risk 0.378% → cut 66.6% | — |
| 23 | B50 | "about the same as a hedge built from the true drivers" | ✓ PASS | the same projection with the TRUE exposures, w − B(BᵀB)⁻¹Bᵀw: 0.380% → cut 66.5% (on screen: 66%). Over 200 markets the two are within 2 points in 200 of 200 | — |
| 24 | B50 (screen) | daily risk 1.13% / 0.68% / 0.38% / 0.38% a day | ✓ PASS | `main.hedge`: none 1.1325, market_only 0.6849, pca3 0.3783, true_exposure 0.3796 | — |
| 25 | B60 | "I built two hundred more" | ✓ PASS | seeds 20261229 … 20261428, same recipe (new exposures, noise levels and days each time) | — |
| 26 | B60 | "Each component matched its own driver in all two hundred" | ✓ PASS | `markets_noise1.summary.best_driver_is_own` [200, 200, 200]: in every market, component k's highest test-half correlation is with driver k. Median correlations 0.98 / 0.93 / 0.77; lowest 0.96 / 0.90 / 0.63 | — |
| 27 | B60 | "the component hedge beat the market-only hedge every time: sixty-nine percent less risk on average, against forty-two" | ✓ PASS | `pca3_beats_market_only` 200 / 200; mean cuts 69.4% vs 42.1% (true-exposure hedge 69.5%) | — |
| 28 | B70 | "The strong ones, yes" | ✓ PASS (for this market) | rows 16, 17, 26: market and sector found at 0.97 / 0.92 here and in all 200 more markets | — |
| 29 | B70 | "with twice the noise, the rates component is lost, at a correlation of point zero eight" | ✓ PASS | same seed, each stock's own noise × 2: `main_noise_x2.corr_diag` 0.908 / 0.746 / 0.076. Over 200 such markets the rates median is 0.25 (and component 3 best matches rates in only 172 of 200) | — |
| 30 | B70 | "Components after the third are noise; learned again, the fourth comes back different" (screen: 1.00 · 0.99 · 0.94 alike, then 0.52) | ✓ PASS | PCA re-run on the test half alone; similarity = absolute cosine between learned and re-learned loadings: 0.998, 0.994, 0.943, then 0.522 for component 4 (median over 200 markets 0.35). Component 4's best correlation with any true driver: 0.15 (median 0.07). Each component after the third explains about 2% (row 14) | — |
| 31 | B70 | "PCA can't name what it finds: I could check only because this market is synthetic" | ✓ PASS | PCA returns unlabelled directions; the names come from comparing with the true drivers, which exist only because the market was simulated | — |
| 32 | B70 / B90 (screen) | Read more: Connor & Korajczyk (1986), J. Financial Economics; Avellaneda & Lee (2010), Quantitative Finance | ✓ PASS (⚠️ papers not read) | bibliographic listings only (see Sources); cited for the idea, nothing quoted | — |
| 33 | B80 | the viewer's guess: with only one month of data to learn from, does PCA still find the interest-rate driver? | ✓ PASS (answer: mostly not) | learning on the last 21 days before the test half: rates correlation 0.15 here (`main.windows.21`), median 0.32 over 200 markets; the market component stays at 0.97 | — |
| 34 | B90 | outro: "Backfill for 20–26 Dec 2026"; AI voice (Kokoro am_onyx); data: synthetic market; ideas: the two papers | ✓ PASS | rows 1, 2 and Sources | — |

## What the numbers do not say
- They are about one synthetic market and 200 more built the same way: normal draws, three drivers that never
  change, noise that is independent across stocks. Real markets have fat tails, drivers that come and go and
  change strength, and correlated noise; none of that is in this market.
- "Explains 40%" is a share of variance in the learning years. PCA overstates the true share here because its top
  directions also pick up some noise (row 13).
- The hedge is a projection on the same 50 stocks, so it also trims and spreads the holdings. Hedging with more
  than three components keeps cutting measured risk a little (10 components: 68.7% here, 72.8% on average), partly
  because the position keeps shrinking; that is not evidence of more drivers, and the film does not claim it.
  A first draft compared the hedge with "the portfolio's own noise as held" (0.458%), which the PCA hedge beat
  because of that trimming; it was replaced by the same projection with the true exposures (row 23) before any
  narration was written.
- No trading costs, no rebalancing, no real prices.
