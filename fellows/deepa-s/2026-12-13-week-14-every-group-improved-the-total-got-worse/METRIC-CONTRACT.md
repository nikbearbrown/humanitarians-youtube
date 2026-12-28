# Synthetic demonstration contract

The explicit input counts in [Python](src/validate_analytics.py) are teaching data supplied for this project, not observed organizational outcomes. Generated [visualization data](data/visualization.json) is imported by the scene code.

| Period | Easy | Hard | Total |
|---|---|---|---|
| Previous | 81/90 = 90% | 1/10 = 10% | 82/100 = 82% |
| Current | 19/20 = 95% | 16/80 = 20% | 35/100 = 35% |

Group weights are cases divided by period total: (0.90, 0.10) then (0.20, 0.80). Weighted averages use exact rational arithmetic: 0.90×0.90 + 0.10×0.10 = 0.82; 0.20×0.95 + 0.80×0.20 = 0.35. Both groups improve; the pooled rate declines 47 percentage points. The marker transition represents composition, not longitudinal case identities. No causal effect is estimated.

Assertions cover group rates, weights, pooled rates, reversal, weighted identities, common-weight comparison, valid 0/100% rates, and rejection of empty, duplicate, noninteger, zero-denominator and impossible counts. At previous-period weights, current group rates produce 87.5%; this auxiliary check is not an observed aggregate result.
