# Frictional Log

## 2026-12-06 — Week 19

### What I was trying to do

I was investigating why the existing Phase 5 causal-intelligence workflow was not producing usable estimates and wanted to determine whether the problem originated in the estimator, application integration, or available dataset.

### What resisted

The inspected unified dataset contained only three observations across three distinct SKUs and did not contain consecutive daily observations.

This meant the temporal design could not form next-day observation pairs or valid temporal candidate rows. The data-quality gate therefore returned a blocked status.

### What I changed

I added a read-only preflight diagnostic to make the data-sufficiency problem explicit.

I then created a reproducible synthetic retail fixture with 50 SKUs and 180 consecutive days per SKU. The generator uses a fixed random seed and produces sales, inventory, social-engagement, web-traffic, and unified daily-SKU files using the existing project schemas.

I also integrated the Causal Intelligence Studio into the existing application so analytical results and diagnostic states can be reviewed through the main frontend.

### Evidence

Primary implementation commit:

https://github.com/ushasvirachelp/Causal-Couture-S/commit/269a995ef2aa6a0de584060d508410b19794f181

### What I learned

The absence of a causal estimate was not enough by itself to diagnose a model problem. The inspected data first had to satisfy the temporal requirements of the analytical design.

Synthetic longitudinal data can support controlled development and software testing, but successful execution on synthetic data does not establish empirical causal validity or business impact.

### Still Open

Full local estimator verification, regression testing, and end-to-end live dashboard validation remain to be completed and recorded separately.
