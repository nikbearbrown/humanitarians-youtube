# FACTCHECK — Spotting a Market Regime (Short)

**Backfill for the week of 29 Nov – 5 Dec 2026, made on 7 Dec 2026.**

Every claim in the Short is a subset of the 16:9 film's claims. Full table, sources, math and honest
notes: `../FACTCHECK.md`. Numbers come from `../code/results.json` and are asserted in `../make_sheet.py`.

| Beat | Claim | Verdict | Evidence |
|---|---|---|---|
| B00 | "this is an AI voice reading my script"; composer lines 89% real time, median delay 2 days | ✓ | Kokoro am_onyx; test.acc_realtime 0.8925, test.lag_on_median 2 |
| B20 | synthetic market, calm and stormy days, stormy move twice as much; the model only sees the returns | ✓ code | true σ 0.80 / 1.60; the filter's only input is the return series |
| B20 | screen: "calm: ~0.8% a day", "stormy: ~1.6% a day", 200 held-out days shown | ✓ code | true σ; window days 80–279 of the 500-day display window |
| B30 | "On ten years it never saw ... eighty-nine percent ... in real time, and ninety-four percent with hindsight. Calling every day calm scores seventy-six." | ✓ code | 0.8925 / 0.9444 / 0.7611 on the 2,520-day held-out series |
| B40 | "noticed a new storm a median two days late"; "storms of five days or less? It missed five of eight" | ✓ code | lag_on_median 2.0; short_missed 5 of 8 |
| B50 | "it confirms a storm. It doesn't predict one"; synthetic market, not a real one | ✓ | filter uses past returns only; simulator in code/regime_hmm.py |
| B90 | "Data: synthetic returns"; "Backfill: 29 Nov – 5 Dec 2026, made 7 Dec 2026" | ✓ | — |
