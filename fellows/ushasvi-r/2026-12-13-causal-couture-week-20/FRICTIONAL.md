# Frictional Log — Week 20

**Reporting Period:** December 7–13, 2026  
**Project:** Causal Couture  
**Documentation Status:** Retrospective/backfilled note prepared with the Week 20 Fellows submission. A separate contemporaneous Frictional log was not maintained during the original reporting period.

## Friction

The Week 19 synthetic estimator result provided only a single controlled comparison between a simulated structural relationship and the corresponding estimated observed-sales coefficient.

A single successful synthetic evaluation was not sufficient to understand estimator stability across different data-generating conditions.

## Response

The Week 20 work introduced a systematic benchmark design using:

- multiple structural effect sizes;
- five deterministic random seeds;
- normal and constrained inventory conditions;
- paired random draws across inventory regimes;
- structured machine-readable reporting.

The existing estimator was intentionally reused without benchmark-specific tuning.

## Evidence

Primary implementation commit:

https://github.com/ushasvirachelp/Causal-Couture-S/commit/e5bf6f76217fe1ed258b3f8ee43fbee36a1a25ba

Key files:

- `apps/api/run_week20_benchmark.py`
- `apps/api/test_week20_benchmark.py`
- `docs/WEEK20_TECHNICAL_REPORT.md`

## What I Learned

Estimator evaluation becomes more informative when performance is examined across multiple controlled synthetic environments rather than inferred from one successful synthetic dataset.

Inventory constraints are especially important because observed sales may differ from latent customer demand when products are unavailable.

## Remaining Work

At the time of this report:

- full execution of the 40-run numerical benchmark remained to be locally verified;
- combined regression testing remained outstanding;
- no empirical causal conclusions were drawn from the synthetic benchmark.
