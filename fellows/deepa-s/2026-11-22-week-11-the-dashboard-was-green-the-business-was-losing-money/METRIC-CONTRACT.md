# Synthetic model and limitations

Two fictional completed observation periods A and B; neither is Deepa's work calendar or a real company. Period-level inputs use integer USD cents. All orders completed; no discounts/taxes/shipping. COGS remains incurred for refunded goods (no recovery). Marketing is entirely acquisition spend in this example.

Gross order revenue = orders × unit price. Net sales = gross - refunds. Gross profit = net sales - COGS. Contribution profit after acquisition marketing = gross profit - marketing; other variable costs are assumed zero. Fixed overhead, tax, financing and full accounting net income are outside the model. Period B loses $2,250 on this explicitly defined contribution measure, not a claim of audited net loss.

CAC = acquisition marketing / distinct acquired customers. Conversion = completed orders / sessions, with at most one order per session in this model. These are deliberately different denominators.

Retention = fraction of each acquisition cohort with at least one repeat purchase within 30 days. Both cohorts have a complete equal 30-day observation window. `cohorts.csv` contains synthetic binary outcome records, not event-level transactions; later follow-up purchases need not occur in acquisition periods A/B. Do not infer retention from the fraction of current orders placed by returning customers.

Customer lifetime value requires additional horizon, margin and repeat-purchase assumptions. It is not estimated from these two periods. No LTV/CAC ratio is claimed.

This is an educational counterexample, not an empirical business finding or production warehouse. Null denominators remain unknown, not zero. All data are generated and contain no personal records.
