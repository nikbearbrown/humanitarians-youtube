# Frictional log — Week 9: Sizing the Medhavy Pilot on AWS

## 2026-12-07

Started costing the Medhavy 2.0 pilot on AWS with Chaitanya. The handover notes (doc 15) give the
starting point: two t3.large instances in us-east-2, the prod disk 89% full and no automated EBS
snapshots since a manual one on 2026-03-23. Expected that running the pilot on the prod host would
be the cheap option; at on-demand list prices, scaling prod to t3.xlarge costs about the same as a
separate t3.large, so the separate box the isolation rule asks for costs no more. Proposed a daily
Data Lifecycle Manager snapshot policy keeping 7, plus one before each deploy. Still open: confirm
prices in the AWS Pricing Calculator, the real volume size, and the Professor's decision on sharing.

## 2026-12-08

Chaitanya and I sent the pilot plan to the Professor and Sri as two emails, his first and mine adding
to it ([proposal](2026-12-08-pilot-proposal.md)). Looking at the real options changed the plan: the
cheapest way to run the pilot is an extra EBS volume on the dev server, used with test data and its
own database and removed after testing, instead of a new instance (about $68 a month) or a Hetzner
test server ($38.09 a month). I added the data-safety side: monthly Data Lifecycle Manager snapshots
of both servers keeping the last 3, copied to a second region, cover images copied to S3, and one
test restore. This replaces the daily, keep-7 schedule proposed in the film. Still open: the
Professor's approval to use the dev server, whether the three old prod snapshots are still needed,
and whether to take a fresh prod snapshot before the pilot.

<!-- Append your own dated entries below. Never rewrite an earlier entry. -->
