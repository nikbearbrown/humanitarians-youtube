# Sources and claim boundaries

- **Built-in Aggregate Functions** — SQLite; Living documentation; accessed 2026-11-22. [Primary source](https://www.sqlite.org/lang_aggfunc.html). Supports: SUM, NULL and empty-input behavior; explicit aggregation rules.

- **Semantic models** — dbt Labs; Living documentation; accessed 2026-11-22. [Primary source](https://docs.getdbt.com/docs/build/semantic-models). Supports: Semantic models describe entities and metric calculations; no deployed dbt implementation claimed.

- **Analytics data points (fields) reference** — Shopify; Living documentation; accessed 2026-11-22. [Primary source](https://help.shopify.com/en/manual/reports-and-analytics/shopify-reports/report-types/analytics-fields). Supports: Gross sales, net sales, gross profit and reporting denominator distinctions; our synthetic contract is explicit rather than a reproduction of all Shopify rules.

All numerical examples are original synthetic data, not research observations. [Contract](METRIC-CONTRACT.md) defines assumptions; [SQL/Python results](ANALYTICS-RESULTS.json) are executable. AI failure modes are possibilities, not measured model failure rates. No accounting or investment recommendation is made.
