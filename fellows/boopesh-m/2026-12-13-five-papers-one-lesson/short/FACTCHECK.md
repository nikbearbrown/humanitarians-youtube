# FACTCHECK — Short: Five Papers, One Lesson (9:16, 2160×3840)

Same data and sources as the landscape film: every number comes from `../code/results.json`
(`../code/series_summary.py`, run twice, byte-identical output). Full claim table, read statuses and
arithmetic: [`../FACTCHECK.md`](../FACTCHECK.md). All five experiments used synthetic or simulated data.

| Claim (beat) | Verdict | Source |
|---|---|---|
| Narration is an AI voice (B00) | ✅ | Kokoro `am_onyx`; approval recorded in `beat_sheet.json → metadata.approvals.voice` from Boopesh's own chat approval (2026-12-07), not written by this build |
| B00 composer lines: one number each 42% · 99.8% · −0.37 · 2 of 3 · 18%; main sources read directly 2 of 5 | ✅ | `papers.*.headline.show`, `series` |
| A learned hedge paid 42 % less in fees (B10) | ✅ | 1 − 0.6488 / 1.1139 = 41.8 % (vs the Black–Scholes delta hedge, 0.5 % fee, 40,000 test paths) |
| A fraud model was 99.8 % accurate and caught no fraud (B10; on screen “accurate, caught no fraud”) | ✅ | “always legit” model, synthetic data: accuracy 0.99827, caught 0 of 148 |
| The best backtest scored −0.37 on new data (B10) | ✅ | best of 10,000 rules on pure noise, Sharpe on 2 held-out years −0.369 |
| Two equally good credit models shared two of three reasons (B10) | ✅ | `n_shared` 2; test AUC 0.836 / 0.836 |
| A learned seller cut its bad-day cost by 18 % (B10) | ✅ | 95th-percentile cost 65.37 → 53.59 bps (its average cost is higher, 13.31 vs 9.89 bps; said in the landscape film) |
| Financial data are noisy and scarce; hold data out, count your trials, judge by cost and risk, explain each decision (B20) | editorial (the brief's lesson) | mapping in `lesson.habits`; see ../FACTCHECK.md |
| Only two of the five main sources could be read directly: Regulation B, and Almgren and Chriss; per-source status on screen (B30) | ✅ | copied from each earlier folder's FACTCHECK.md and asserted by the script; Regulation B was read from a GitHub mirror of the official eCFR text |
| Next up: DeMiguel, Garlappi and Uppal (2009), on 1/N portfolios (B30) | ✅ brief / ⚠️ citation | citation seen in search listings only; none of its numbers or findings shown |
