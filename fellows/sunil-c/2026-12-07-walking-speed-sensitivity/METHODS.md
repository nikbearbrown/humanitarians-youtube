# Walking-speed sensitivity — December 7, 2026

The earlier shop-access study assumed 1.4 m/s. This follow-up asks how much the
coverage result depends on that assumption, using the same distances, residential
features, shops, layouts and retained seeds. It adds no map data or RL training.

## Design

Before calculating outcomes, `results/access-sensitivity/protocol.json` records
four scenario speeds: **0.8, 1.1, 1.4 and 1.7 m/s**, plus budgets of **5, 10 and
15 minutes**. These are declared modelling scenarios, not estimates for age,
disability or any other population. The analysis is post-hoc sensitivity on
previously examined snapshots; declaring the settings does not make these cities
a fresh held-out test.

The 7,008 previously verified route/destination estimates span 24 networks:
reference streets, the previously walking-selected grid, and all five seeds
of each previously joint-selected and structure-selected pruned layout in
Chicago and Seattle. The 23 Chicago and 123 Seattle residential features and
all original shops remain fixed. Both grocery-only and all-shop destinations,
and both connector-inclusive and street-only models, are retained.

New minutes = original minutes × 1.4 / scenario speed. Since all edges and
connector legs use the same positive speed, the selected nearest shop and
shortest route remain unchanged. Missing routes remain missing, zero times remain
zero, and all origins remain in the coverage denominator. The original
classification is preserved exactly at 1.4 m/s.

Coverage is the share of mapped residential features within each budget. It is
not population-weighted, and a building is not a count of people or households.
Generated coverage is averaged equally across all five layout seeds within
each earlier selection rule. The grid and reference are single fixed layouts.
Seed ranges in the demo are observed ranges, not confidence intervals.

## Five-minute grocery access, with straight connectors

| Area / layout | 0.8 m/s | 1.1 m/s | 1.4 m/s | 1.7 m/s |
| --- | ---: | ---: | ---: | ---: |
| Chicago real streets | 56.5% | 91.3% | 100.0% | 100.0% |
| Chicago walking-selected grid | 60.9% | 95.7% | 100.0% | 100.0% |
| Chicago joint-selected pruned | 59.1% | 85.2% | 93.0% | 98.3% |
| Chicago structure-selected pruned | 42.6% | 57.4% | 72.2% | 80.9% |
| Seattle real streets | 69.9% | 93.5% | 99.2% | 99.2% |
| Seattle walking-selected grid | 82.9% | 97.6% | 100.0% | 100.0% |
| Seattle joint-selected pruned | 72.8% | 91.1% | 97.4% | 99.5% |
| Seattle structure-selected pruned | 49.1% | 68.6% | 84.2% | 90.7% |

At the baseline speed, 23/23 Chicago and 122/123 Seattle reference origins
are within five minutes of a mapped grocery. At 0.8 m/s, the corresponding
counts are 13/23 and 86/123. Thus a near-saturated five-minute result at one
speed can hide substantial sensitivity. This is a mechanical model effect,
not evidence of a measured change in resident behaviour.

The joint-selected layout's relation to reference streets also changes: mean
five-minute grocery coverage is above the reference at 0.8 m/s in both areas,
but below it at 1.4 m/s. The grids' higher coverage and complete connectivity
do not establish that they are better real cities.

## Fifteen-minute coverage remains much less discriminating

Reference grocery coverage remains 100% in Chicago and 99.2% in Seattle at all
four speeds. At 0.8 m/s, the structure-selected layouts average 93.9% and 97.9%,
respectively; they reach 100% at 1.1 m/s and above. Both other generated choices
have 100% fifteen-minute coverage across these speeds. The complete CSV includes
ten-minute results, every seed, both shop categories and both connector models.

## Evidence and verification

- [Interactive offline report](report.html)
- [Frozen assumptions and input hashes](protocol.json)
- [All 1,152 per-layout coverage rows](coverage.csv)
- [384 aggregated conditions](summary.json)
- [Independent verification](verification.json)

The independent audit checks **84,096 building/budget decisions**, source hashes,
matching origin IDs, all original 1.4 m/s coverage results, monotonicity with speed
and budget, connector inequalities, and every seed summary. It uses distance
thresholds to independently check the time-rescaling calculation. Five focused
tests cover units, exact budget boundaries, unreachable origins, duplicate and
mismatched origins, seed aggregation, and tampered input/output rejection.

The original geospatial environment stalled while reading cloud-backed package
files during the full-suite and original route-verifier attempts. Those attempts
were stopped; a fresh full-suite pass is **not** claimed. The new audit verifies
the unchanged source export against its existing 7,008-route verification hash.
The new runner, verifier and focused tests use Python's standard library and
completed without those geospatial imports.

```sh
python3 -m walkable_cities.access_sensitivity --output /tmp/walkable-access-sensitivity-replay
python3 -m walkable_cities.access_sensitivity_verify --output /tmp/walkable-access-sensitivity-replay
python3 -m unittest discover -s tests -p test_access_sensitivity.py -v
```

Run from the repository root. The runner refuses to overwrite an existing output
directory. The saved study can be checked without rerunning:

```sh
python3 -m walkable_cities.access_sensitivity_verify
```

## Limits and next work

Straight connector legs can cross barriers; real entrances, terrain, signals,
opening times and crossing delays remain absent. This run uses the original
in-square shops and streets. The [separate boundary audit](https://github.com/sunil8446/walkable-cities/blob/f4c7c60/docs/SHOP_BOUNDARY_RESULTS.md)
does not automatically validate every speed scenario here. The samples are small
mapped-feature sets, not representative neighbourhood or city samples. No new
generator selection, policy selection, RL improvement or independent transfer
claim follows from this analysis.

Next research work should examine entrance/snap choices and street barriers
before treating these estimates as pedestrian accessibility. A larger or new
study area would need a separate protocol and source acquisition. Reporting
work remains: reviewed presentation evidence, two approved Brutalist videos,
Drive links, verified weekly hours, and the fellows submission/approval process.

Map data © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), ODbL.
