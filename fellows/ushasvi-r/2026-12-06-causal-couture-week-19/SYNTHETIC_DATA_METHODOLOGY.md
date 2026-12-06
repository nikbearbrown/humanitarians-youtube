CAUSAL COUTURE — WEEK 19 SYNTHETIC RETAIL FIXTURE
50 synthetic SKUs, 180 consecutive days (2025-01-01 through 2025-06-29), 9,000 rows per CSV.
Four raw files match the repository source schemas; the unified file matches its processed schema.
The unified file is a direct shortcut for testing the Phase 5 API; alternatively upload all four raw files through the existing ingestion workflow and build unified data.
Seed 1905. Prior-day engagement has a structural coefficient of 60 latent demand units per unit engagement rate (6 per +10 percentage points), before rounding and stock constraints. SKU differences, weekly and seasonal variation, campaigns, random noise, replenishment and supply shocks are simulated. The observed-sales regression need not recover exactly 60 because of clipping, adjustment, noise and model assumptions. Supply shocks simplify inventory dynamics. No empirical retailer claims are supported.
Generator requires pandas and numpy. Do not run it over files you intend to preserve; it writes the five CSVs alongside itself.
