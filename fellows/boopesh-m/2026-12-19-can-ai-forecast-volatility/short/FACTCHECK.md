# FACTCHECK — Can AI Forecast Volatility?, Short

**Week covered:** 13–19 Dec 2026
**Built:** 18–19 Dec 2026

Status: checked by Claude (Claude Code) on 19 Dec 2026 (UTC); every row below is ✓.

Every claim in the Short is a subset of the 16:9 film's claims. Full table, sources and math notes:
`../FACTCHECK.md`. Numbers come from `../code/results.json` and are asserted in `../make_sheet.py`;
the scenes read results.json at render time.

| # | Beat | Claim | Verdict | Source / derivation | Fix |
|---|---|---|---|---|---|
| 1 | B00 | "this is an AI voice reading my script" | ✓ PASS | Kokoro am_onyx; approval in metadata.approvals.voice (Boopesh, via the coordinator) | — |
| 2 | B20 | in a synthetic market, a learned model called tomorrow's direction right on 49.6 percent of days; a coin flip | ✓ PASS | `main.direction.learned_logistic` 0.4956 over 2,520 test days; fair-coin 95% range 48.0–52.0% | — |
| 3 | B20 | big moves bunch together, so the size of tomorrow's move can be forecast | ✓ PASS | size autocorrelation 0.15 at lag 1, positive at all lags to 20; the B30 scores | — |
| 4 | B30 | against the true volatility, a 20-day average cut the error by 54 percent, GARCH by 89, a learned ridge model by 35 | ✓ PASS | RMSE of forecast volatility vs true σ, relative to the long-run average: 54.1% / 89.4% / 34.9% | — |
| 5 | B40 | across two hundred more markets, the learned model never beat GARCH: zero out of two hundred | ✓ PASS | `markets_train10.summary.ridge_beats_garch` 0 | — |
| 6 | B50 | size is forecastable, direction isn't; a synthetic market built by GARCH, so GARCH had home advantage | ✓ PASS | rows 2–5; the market is simulated from GARCH(1,1) | — |
| 7 | B90 | credits: AI voice, synthetic GARCH market, ideas Engle (1982), Bollerslev (1986) | ✓ PASS (⚠️ papers not read; cited for the idea only) | see ../FACTCHECK.md Sources | — |
