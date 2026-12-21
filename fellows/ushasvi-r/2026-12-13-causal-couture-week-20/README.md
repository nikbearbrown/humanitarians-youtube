# Causal Couture — Week 20 Technical Progress Report

**Organization:** Humanitarians.ai  
**Phase:** 5 — Controlled estimator benchmarking

## Objective and baseline
Week 19 local preflight confirmed 9,000 synthetic rows, 8,900 temporal candidates, 8,741 model rows, an estimated coefficient of 61.057831 and R² of 0.613. The generator's latent demand coefficient was 60. The difference of 1.057831 (1.76%) is a comparison across related but distinct estimands, not empirical causal validation.

## Experimental design
The new benchmark generates 20 SKUs over 120 consecutive days per experiment. Four structural coefficients (-60, 0, 30, 60), five deterministic seeds (1905–1909) and two inventory regimes yield 40 runs. Engagement varies within SKU; demand depends on prior-day engagement, SKU baseline, weekend effects and random noise. Demand is rounded and nonnegative. The constrained regime introduces supply shocks; random draws are shared across paired regimes. This is a new controlled fixture, not a reproduction of the Week 19 generator. Inventory is independently reset daily in this simplified experiment.

## Estimation and reporting
The existing causal dataset builder, inventory status helper and adjusted linear estimator are reused unchanged. The JSON report records each seed, structural coefficient, regime, estimator status, rows used, stockouts, estimated coefficient, signed error and direction recovery. Group summaries report successful/attempted runs, mean signed error, MAE, RMSE and non-null direction recovery. Null cases have no sign-recovery metric. Output creation refuses to overwrite an existing report.

## Interpretation and limitations
The structural coefficient describes latent demand; the estimator targets observed sales. Inventory censoring, rounding, adjustment and finite samples can produce discrepancies. The experiment does not establish identification in real retail data, confidence interval coverage, statistical significance, or policy effectiveness. Five seeds are a modest sensitivity exercise, not a comprehensive Monte Carlo study. No estimator thresholds were changed.

## Verification status
Python syntax checked. Benchmark tests and full experimental results require execution against the local repository. No numerical Week 20 results are claimed before execution.
