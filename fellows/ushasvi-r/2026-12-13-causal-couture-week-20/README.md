# Causal Couture — Week 20

**BACKFILL:** Added to the Fellows folder after the original reporting period. This report documents work completed during December 7–13, 2026.

**Reporting Period:** December 7–13, 2026  
**Organization:** Humanitarians.ai  
**Project:** Causal Couture  
**Project Manager:** Ushasvi Rachel  
**Role:** Data Analyst / Project Manager  
**Phase:** 5 — Causal Intelligence and Analytical Validation  
**Focus:** Multi-Seed Synthetic Estimator Benchmarking

## Weekly Summary

Week 20 extended Causal Couture's synthetic estimator validation from a single dataset into a systematic multi-seed benchmarking framework.

Following the Week 19 synthetic-data implementation, the work introduced multiple simulated structural effect sizes, deterministic random seeds, and two inventory regimes to evaluate the behavior of the existing causal effect estimator across controlled data-generating environments.

The Week 19 synthetic dataset had previously produced 9,000 observations across 50 SKUs, with 8,900 valid temporal observations and 8,741 observations used by the estimator. The simulated latent-demand coefficient was 60.000 and the estimated observed-sales coefficient was 61.057831, a relative difference of approximately 1.76 percent.

This Week 19 comparison served as an initial controlled validation result but does not establish empirical causal validity.

## Benchmark Design

The Week 20 framework defines four structural effect configurations:

- Negative relationship: -60
- Null relationship: 0
- Moderate positive relationship: 30
- Strong positive relationship: 60

Each configuration is evaluated using:

- five deterministic random seeds;
- two inventory regimes;
- 20 SKUs;
- 120 consecutive days per SKU;
- 2,400 observations per experimental run.

The complete benchmark design therefore contains:

- 40 controlled experimental runs;
- 96,000 simulated observations across the full benchmark design.

The two inventory regimes distinguish between normal availability and constrained inventory conditions that may suppress observed sales below latent demand.

## Analytical Components Reused

The benchmark reuses the existing Phase 5 analytical workflow, including:

- temporal causal dataset construction;
- lagged and leading SKU-level variables;
- inventory-demand classification;
- adjusted linear effect estimation;
- SKU fixed effects;
- day-of-week fixed effects;
- prior sales adjustment;
- prior engagement adjustment.

The estimator itself was retained without tuning its coefficients, adjustment variables, or minimum observation requirements specifically for this benchmark.

## Benchmark Metrics

The framework records:

- simulated structural coefficient;
- estimated engagement coefficient;
- estimator execution status;
- observations used;
- inventory stockout counts;
- signed coefficient error;
- effect-direction recovery;
- Mean Absolute Error;
- Root Mean Squared Error;
- mean signed estimation error.

Null-effect experiments are evaluated using numerical estimation error rather than direction recovery.

## Evidence

**Primary Week 20 implementation commit:**  
https://github.com/ushasvirachelp/Causal-Couture-S/commit/e5bf6f76217fe1ed258b3f8ee43fbee36a1a25ba

**Implemented files:**

- `apps/api/run_week20_benchmark.py`
- `apps/api/test_week20_benchmark.py`
- `docs/WEEK20_TECHNICAL_REPORT.md`

## Verification Status

Python syntax validation was completed during development, and the implementation was committed and pushed to the Causal Couture repository.

Full numerical execution of the complete benchmark and combined regression testing remained subject to local verification at the time of this report.

No unverified Week 20 benchmark-performance statistics are presented as completed experimental findings.

## Interpretation Boundary

This framework evaluates estimator behavior under explicitly controlled synthetic conditions.

It does not establish:

- empirical causal identification in real retail environments;
- production readiness;
- guaranteed model performance on real data;
- business impact;
- intervention validity.

Differences between simulated structural coefficients and observed-sales estimates may arise from inventory censoring, finite-sample variability, rounding, and model adjustment.


## Video Deliverables

### Causal Couture Project Progress

**Horizontal:** `CausalCoutureWeek20.mp4`  
Resolution: 3840×2160  
Duration: approximately 4:53  
Audio: verified  
Render status: passed local ffprobe validation

**Vertical:** `CausalCoutureWeek20Vertical.mp4`  
Resolution: 2160×3840  
Duration: approximately 2:47  
Audio: verified  
Render status: passed local ffprobe validation

### STEM / AI Educational Video

**Topic:** Why One Successful Model Test Is Not Enough: Multi-Seed Validation

**Horizontal:** `MultiSeedValidationExplainer.mp4`  
Resolution: 3840×2160  
Duration: approximately 3:45  
Audio: verified  
Render status: passed local ffprobe validation

**Vertical:** `MultiSeedValidationExplainerVertical.mp4`  
Resolution: 2160×3840  
Duration: approximately 2:42  
Audio: verified  
Render status: passed local ffprobe validation

Rendered video files are maintained separately from the GitHub source repository. External render links may be added where available.

## Presentation

- `slides.html`

## Frictional Documentation

- `FRICTIONAL.md`
