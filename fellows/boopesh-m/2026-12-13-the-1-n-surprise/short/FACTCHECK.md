# FACTCHECK — The 1/N Surprise, Short

**Week covered:** 6–12 Dec 2026
**Built:** started 7 Dec 2026 (code, script, narration), finished 12 Dec 2026 (renders; Saturday evening, New York time, which is 13 Dec in UTC), within the week; merged to main on 17 Dec

Status: checked by Claude (Claude Code) on 7 Dec 2026 and re-checked on 13 Dec 2026; every row below is ✓.

Every claim in the Short is a subset of the 16:9 film's claims. Full table, sources and math notes:
`../FACTCHECK.md`. Numbers come from `../code/results.json` and are asserted in `../make_sheet.py`;
the scenes read results.json at render time.

| Beat | Claim | Verdict | Evidence |
|---|---|---|---|
| B00 | "this is an AI voice reading my script" | ✓ | Kokoro am_onyx; approval in metadata.approvals.voice (Boopesh) |
| B20 | synthetic market, ten assets, true average returns one to ten percent a year | ✓ code | `params`, `scenarios.main.mu_annual` |
| B20 | five years of data; estimates off by about seven points a year | ✓ code | 60-month window; `mu_error_60.mean_abs_error_annual` 7.12 points; on screen "typical error: 7 pts a year" |
| B30 | Sharpe ratio: knowing the truth 0.74, equal weights 0.37, the optimiser 0.32 | ✓ code | `sharpe_opt` 0.7416, `sharpe_ew` 0.3708, 60-month mean 0.3191 (1,000 histories) |
| B40 | twenty years of data to beat equal weights nine times out of ten | ✓ code | `crossover.nine_in_ten_months` 240 (90.4% at 240 months, 87.6% at 210) |
| B40 | DeMiguel, Garlappi and Uppal found the same pattern in real data, in 2009 | ✓ source | RFS 22(5) 2009, abstract: none of 14 models is consistently better than 1/N across seven empirical datasets |
| B50 | estimation error eats the optimiser's edge; this is a synthetic market | ✓ code | the B30 numbers; the market is simulated |
| B90 | "Data: synthetic market", paper credit | ✓ | — |
