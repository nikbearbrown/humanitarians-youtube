-- Synthetic, order-grain educational metrics in integer cents.
-- Refunds attributed to the original order cohort, not refund-event dates.
CREATE VIEW january_orders AS SELECT * FROM orders
WHERE order_date >= '2026-01-01' AND order_date < '2026-02-01';
CREATE VIEW gross_order_value AS SELECT COALESCE(SUM(gross_cents),0) AS cents FROM january_orders;
CREATE VIEW completed_gross AS SELECT COALESCE(SUM(gross_cents),0) AS cents FROM january_orders WHERE status='completed';
CREATE VIEW completed_after_discount AS SELECT COALESCE(SUM(gross_cents-discount_cents),0) AS cents FROM january_orders WHERE status='completed';
CREATE VIEW governed_net_order_sales AS SELECT COALESCE(SUM(gross_cents-discount_cents-refund_cents),0) AS cents FROM january_orders WHERE status='completed';
