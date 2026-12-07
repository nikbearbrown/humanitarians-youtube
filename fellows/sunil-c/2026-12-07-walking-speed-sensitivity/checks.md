# Checks performed — December 7, 2026

## Numerical and source checks

- Five focused tests passed: units and speed scaling, exact budget boundaries, missing routes, identical origin sets, seed aggregation, and rejection of modified exports/input hashes.
- Independent audit: 7,008 source estimates, 1,152 coverage rows, 384 aggregated conditions, and 84,096 building/budget decisions checked.
- Original 1.4 m/s coverage reproduced; coverage monotonicity with speed/budget and connector inequalities checked.
- Git whitespace check passed on the project changes.

Commands, from the project repository root:

```sh
python3 -m unittest discover -s tests -p test_access_sensitivity.py -v
python3 -m walkable_cities.access_sensitivity_verify
git diff --check
```

## Report checks

The embedded report script ran through all 24 combinations of area, shop category, time budget and connector setting in an isolated JavaScript harness. Each combination produced four layout rows and sixteen plotted speed points, with no undefined or NaN display values. This is a rendering-logic test, not a visual browser test.

The original source JSON/CSV files in this submission match the project result files. Local HTML/Markdown evidence links and the public-tree identity constraints were checked before submission.

## Checks not completed

- A fresh full geospatial-suite run and original route-verifier rerun stalled reading cloud-backed package files. They were stopped; a fresh full-suite pass is not claimed.
- Browser visual preview was blocked by the local-file URL policy.
- No video, presentation delivery, actual-hours record or supervisor approval was verified by these software checks.
