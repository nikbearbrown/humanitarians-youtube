CREATE VIEW diagnostic AS SELECT period, orders, orders*unit_price_cents AS gross_cents,
orders*refund_per_order_cents AS refunds_cents, orders*cogs_per_order_cents AS cogs_cents,
orders*(unit_price_cents-refund_per_order_cents) AS net_sales_cents,
orders*(unit_price_cents-refund_per_order_cents-cogs_per_order_cents) AS gross_profit_cents,
orders*(unit_price_cents-refund_per_order_cents-cogs_per_order_cents)-marketing_cents AS contribution_profit_cents,
1.0*marketing_cents/NULLIF(new_customers,0) AS cac_cents,
100.0*orders/NULLIF(sessions,0) AS conversion_percent FROM periods;
CREATE VIEW retention AS SELECT cohort, COUNT(*) AS new_customers, SUM(returned_within_30_days) AS retained,
100.0*SUM(returned_within_30_days)/NULLIF(COUNT(*),0) AS retention_percent FROM cohorts GROUP BY cohort;
