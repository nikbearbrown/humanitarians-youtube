# Frictional log — Week 9: Sizing the Medhavy Pilot on AWS

## 2026-12-07

Started costing the Medhavy 2.0 pilot on AWS with Chaitanya. The handover notes (doc 15) give the
starting point: two t3.large instances in us-east-2, the prod disk 89% full and no automated EBS
snapshots since a manual one on 2026-03-23. Expected that running the pilot on the prod host would
be the cheap option; at on-demand list prices, scaling prod to t3.xlarge costs about the same as a
separate t3.large, so the separate box the isolation rule asks for costs no more. Proposed a daily
Data Lifecycle Manager snapshot policy keeping 7, plus one before each deploy. Still open: confirm
prices in the AWS Pricing Calculator, the real volume size, and the Professor's decision on sharing.

<!-- Append your own dated entries below. Never rewrite an earlier entry. -->
