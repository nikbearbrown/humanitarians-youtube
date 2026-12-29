# Sources: Pipeline-Induced Alpha, Week 5.

Every project number was counted on 28 Dec 2026 from the frozen data (manifest commit `bb05904`).

| On screen | Value | Source |
| --- | --- | --- |
| 14 features from filings, 6 from prices | F = 20 | `docs/spec.md`, `pipeline/features.py` |
| 3,728 trading days | 3 Jan 2012 to 29 Oct 2026 | `dates.npy` |
| Tradable stocks per day (median) | 2012 1,154; 2014 1,400; 2016 1,527; 2018 1,733; 2020 1,976; 2022 2,260; 2024 2,432; 2026 2,919 | `tradable.npy` |
| Match with market 0.94 and 0.00 | 0.944 same day; 0.000 one day either side | correlation of the equal-weight return with the market factor, training years |
| 7 of 7 files identical | 7 of 7 | SHA-256 of a second full `build_arrays` run against `manifest.json` |
