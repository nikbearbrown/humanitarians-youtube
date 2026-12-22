# Street connections and shop access — December 9, 2026

This methods note is adapted from the linked project commit. The full-project
reproduction commands require access to the private source repository. For the
public demo packet, run `python3 open_demo.py` in this folder and open the restored
`report.html`. Full physical route traces are linked to the private source; the
route estimates, coverage matrix and audit summaries are included here.

The [December 7 speed study](../2026-12-07-walking-speed-sensitivity/METHODS.md) showed that a walking
speed assumption can change short-budget coverage. This follow-up checks another
assumption: **where a building or shop joins the street network**.

The nearest-junction and nearest-street-point models use the same 146 mapped
residential features, 252 shops, 24 street networks, destination categories,
retained seeds, speeds and time budgets. This is a sensitivity analysis on the
existing Chicago and Seattle snapshots. It adds no RL training or new city test.

## Main finding: connection choice matters most in the slower scenario

Five-minute grocery coverage on real streets:

| Reference area | Speed | Nearest junction | Nearest street point |
| --- | ---: | ---: | ---: |
| Chicago Loop | 0.8 m/s | 13/23 (56.5%) | 14/23 (60.9%) |
| Seattle | 0.8 m/s | 86/123 (69.9%) | 97/123 (78.9%) |
| Chicago Loop | 1.4 m/s | 23/23 (100%) | 23/23 (100%) |
| Seattle | 1.4 m/s | 122/123 (99.2%) | 122/123 (99.2%) |

At 0.8 m/s, 13 Seattle origins cross into the five-minute grocery budget while
two cross out, for a net gain of 11. Chicago has two crossings in and one out.
At 1.4 m/s, neither reference area's classification changes. A stable aggregate
at the baseline speed therefore does not establish stability at another speed.

The generated layouts also respond differently. At 0.8 m/s, mean five-minute
grocery coverage in Seattle changes from 82.9% to 87.0% for the walking-selected
grid, 72.8% to 73.5% for the joint-selected pruned layouts, and 49.1% to 50.6% for
the structure-selected pruned layouts. All five pruned-layout seeds are retained.

## This is not a uniformly better model

Across **3,504 paired home/layout/category comparisons**, 3,502 have a reachable
shop in both models. Of those, 2,074 routes shorten by more than 1 cm, 1,376
lengthen by more than 1 cm, and 52 differ by at most 1 cm. No pair gains or loses
overall reachability. The same inaccessible Seattle origin remains inaccessible
in both destination categories. These counts repeat the same features across
layouts and categories; they are not independent people or households.

The selected shop ID changes in 424 commonly reachable pairs, including any
equal-cost tie changes. On the real Seattle map, grocery routes shorten by
12.23 m on average over the 122 commonly reachable origins; 71 shorten and 51
lengthen. Chicago's corresponding mean change is only -0.99 m.

Nearest-street-point access shortens the mean origin connector from 26.02 m to
16.35 m in Seattle and from 22.21 m to 16.13 m in Chicago. This alone does not
guarantee a shorter total route: the two models choose different street access
points and approaches, and can select different shops. Neither candidate set
contains all the other's permitted access paths.

## Methods

**Junction model:** choose the nearest junction using projected point distance,
with node-ID ties resolved deterministically. Include the origin's straight
connector, the shortest street route, and the selected shop's own connector.

**Street-point model:** project each feature to its nearest physical street
polyline. Split that street at every feature projection in cumulative arclength
order. Divide its stored routing cost in proportion to projected geometric
arclength, preserving its original total cost. This allows two features on the
same street to walk directly between their projected points without detouring
through an endpoint. Preserve parallel physical streets. Geometric crossings
are not connected unless the archived graph already shares a junction there.

Both models choose the cheapest eligible mapped shop through multi-source
Dijkstra, charging each shop's own access cost before street routing. Residential
connectors are not through-street shortcuts. Every origin and unreachable case
remains in the exports. Coverage is computed at 0.8, 1.1, 1.4 and 1.7 m/s, with
five-, ten- and fifteen-minute budgets. These are declared speed scenarios,
not estimates for demographic groups. Seed summaries use an equal mean over
all retained layouts within each earlier selection rule. Seed ranges are
descriptive minima/maxima, not confidence intervals.

## Archived graphs and baseline reproduction

Exact reference GraphML files and Seattle generated snapshots are reused with
their original hashes. The Chicago generated layouts use the same seeds,
configuration and 1000 m square, translated from the archived Seattle geometry.
This translation is checked against **every saved display street geometry** and
**all 7,008 original access estimates**, including street-only controls, before
calculating the new street-point outcomes. The maximum baseline distance
difference is 4.9 × 10⁻¹⁰ m; reachability and origin connector lengths reproduce.
Source paths, hashes, translations and code hashes are frozen in the protocol.

This reconstruction avoids changing the old environment or relying on rounded
display coordinates for routing. Exact GraphML geometry and stored edge weights
are used for calculations. No map refresh, generator retuning or seed selection
is performed.

## Verification and development record

The runner routes on a graph split at feature points. The independent audit
instead routes on the **original unsplit junction graph**, tests all combinations
of access endpoints, and includes the direct same-physical-edge alternative.
It also checks every saved route's physical edge fractions, shared-junction
continuity, cost, destination eligibility and access legs.

- 24 graph snapshots checked.
- 7,008 earlier access estimates reproduced independently.
- 7,008 new route estimates and 39,113 physical route segments checked.
- 3,504 paired comparisons, 1,152 coverage rows and 84,096 building/budget
  decisions checked; all aggregate summaries reproduce.
- Ten new focused geometry/routing tests pass, including a regression for
  endpoint rounding and rejection of a route that jumps at an unconnected
  geometric crossing. The five December 7 sensitivity tests also pass.
- The report rendering harness checks all 576 combinations of area, layout,
  category, speed and budget. Live browser checks also confirmed both reference
  areas, speed changes, a generated layout, route maps and metrics.

The independent audit caught an endpoint fraction slightly greater than one due
to floating-point rounding. Fractions are now clamped to the physical interval
before splitting, and a deterministic endpoint regression test was added. The
failed preliminary run and its original implementation were preserved outside
the published result directory. The final corrected run passes the audit.

The legacy geospatial environment still stalls on imports in a bounded probe.
A fresh full legacy-suite pass is not claimed. The new runner, geometry code,
verifier and focused tests use only Python's standard library.

## Open and reproduce

- [Interactive report and route-inspector archive](report.html.xz)
- [All route estimates](access.csv)
- [All saved physical route segments, compressed](https://github.com/sunil8446/walkable-cities/blob/302d2044d64469de81552dcfe7b9656ac299aea5/results/street-connections/routes.json.xz)
- [Coverage matrix](coverage.csv)
- [Paired diagnostics](paired.json)
- [Frozen protocol](protocol.json)
- [Independent verification](verification.json)
- [Short progress update](README.md)

Large HTML and route-segment exports are stored losslessly as XZ archives because
the large transfers repeatedly failed. From a fresh clone, restore the exact
audited files with `python3 -m walkable_cities.connection_artifacts`. Both archive
and restored SHA-256 checksums are verified, and different existing files are
never overwritten. The CSV, summaries, source and preview remain directly
available on GitHub.

From the repository root, using Python 3.12+:

```sh
python3 -m walkable_cities.connection_artifacts
python3 -m walkable_cities.connection_study --output /tmp/walkable-connections-replay
python3 -m walkable_cities.connection_verify --output /tmp/walkable-connections-replay
python3 -m unittest discover -s tests -p test_street_connections.py -v
python3 -m unittest discover -s tests -p test_access_sensitivity.py -v
node tests/check_connection_report.cjs
```

The runner refuses to overwrite an existing output directory. The saved run
can be checked with `python3 -m walkable_cities.connection_verify` without a new
map download. The restored standalone HTML also works offline.

## Limits and next step

Both models use building representative points and straight access legs. Neither
verifies entrances, barriers, level changes, building interiors, crossings or
whether the closest street point is usable. A point can be geometrically close
to an elevated street without having a pedestrian connection. The reference
maps use all original components; the generated maps remain connected by design.
Outside-square shops, terrain, signals and opening times are not added by this
run. The earlier boundary study is separate.

The next research step is to inspect a fixed set of disputed connections against
entrance/barrier information before treating either model as ground truth. This
analysis establishes where that inspection matters; it does not establish that
street-point access is physically more accurate or that RL performs better.

Map data © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), ODbL.
