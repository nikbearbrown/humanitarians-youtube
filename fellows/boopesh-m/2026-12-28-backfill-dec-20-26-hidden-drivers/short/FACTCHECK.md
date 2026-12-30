# FACTCHECK — Can AI Find a Market's Hidden Drivers?, Short

**Backfill.**

- **Week covered:** 20–26 Dec 2026 (week 11)
- **Built:** 28 Dec 2026, New York time

Status: checked by Claude (Claude Code) on 28 Dec 2026 (New York time); every row below is ✓.

Every claim in the Short is a subset of the 16:9 film's claims. Full table, sources and math notes:
`../FACTCHECK.md`. Numbers come from `../code/results.json` and are asserted in `../make_sheet.py`;
the scenes read results.json at render time.

| # | Beat | Claim | Verdict | Source / derivation | Fix |
|---|---|---|---|---|---|
| 1 | B00 | "This backfill covers December twentieth to twenty-sixth" (the build date is not said in the video, at Boopesh's request) | ✓ PASS | week 11 = 20–26 Dec 2026; built Mon 28 Dec 2026, New York time (`../code/determinism.txt`) | — |
| 2 | B00 | "this is an AI voice reading my script" | ✓ PASS | Kokoro am_onyx; approval in metadata.approvals.voice (Boopesh, recorded by the coordinator) | — |
| 3 | B00 (screen) | "component 1 vs the true market: correlation 0.97"; "3-component hedge: 67% less risk (market only: 40%)" | ✓ PASS | `main.corr[0][0]` 0.9746; `main.hedge.risk_drop` pca3 0.6659, market_only 0.3953 | — |
| 4 | B20 | a synthetic market: fifty stocks pushed by three hidden drivers; PCA, an unsupervised method, saw only the returns | ✓ PASS | `build()` in `../code/hidden_drivers.py`; `pca()` receives only the learning-half returns | — |
| 5 | B30 | on the test years, the first component tracked the true market at point nine seven, the second the sector at point nine two, the weakest, interest rates, only point seven one | ✓ PASS | `main.corr` diagonal 0.9746 / 0.9158 / 0.7076 (test half, sign ignored) | — |
| 6 | B40 | as a hedge for a ten-stock portfolio, the three components cut risk by sixty-seven percent; the market alone, forty | ✓ PASS | test-half daily risk 1.133% → 0.378% (−66.6%) and → 0.685% (−39.5%) | — |
| 7 | B50 | the strong drivers, it finds; weak ones get muddled; this market is synthetic | ✓ PASS | rows 5; with twice the noise the rates match falls to 0.08 (`main_noise_x2`); the market is simulated | — |
| 8 | B90 | credits: AI voice, synthetic market, ideas Connor & Korajczyk (1986), Avellaneda & Lee (2010), backfill 20–26 Dec 2026 | ✓ PASS (⚠️ papers not read; cited for the idea only) | see ../FACTCHECK.md Sources | — |
