# Shared metric contract — synthetic demonstration

`governed_net_order_sales`, version 1. Owner in the story: Finance and Operations jointly; no real organizational approval implied.

- Grain: one unique order. Integer cents, USD; no joins in the demonstration.
- Period: order_date >= 2026-01-01 and < 2026-02-01, calendar dates; no timestamp timezone conversion.
- Include completed orders only. Subtract discounts and cumulative refunds from those orders.
- Refund attribution: original order cohort as of this fixed synthetic snapshot. This is not a cash-flow or refund-event-date report.
- Exclude tax, shipping and formal accounting revenue recognition. `gross_order_value` includes cancellations intentionally to illustrate a different definition; it is not recognized revenue.
- Reject duplicates, null monetary fields, invalid status, negative values and deductions above gross.
- Empty qualifying populations return zero. Any change requires versioning and rerunning reconciliation.
- Expected bridge: $650 - $150 canceled - $30 discounts - $130 refunds = $340.

A semantic layer can expose the definition consistently; this executable SQLite view is an educational analogue, not a deployed dbt service. Ownership, correct inputs, tests and review remain necessary.
