# Checks performed

## Source run — December 9, 2026

- Ten focused connection/geometry tests and five earlier sensitivity tests passed.
- All 7,008 previous access estimates reproduced.
- Independent unsplit-graph endpoint oracle checked all 7,008 new routes and 39,113 physical route segments.
- All 84,096 building/budget decisions, 1,152 coverage rows and 384 aggregate conditions checked.
- Rendering harness exercised 576 area/layout/category/speed/budget combinations.
- Live browser checks covered both reference cities, speed changes, a generated layout, maps and route labels.
- Endpoint-rounding and display-only negative-zero issues were corrected and checked.

The [verification file](verification.json), [QA record](qa_checks.json) and [source commit](https://github.com/sunil8446/walkable-cities/commit/302d2044d64469de81552dcfe7b9656ac299aea5) identify the artifacts. The project source is private.

## Submission package — December 10, 2026

Copied CSV/JSON evidence is checked byte-for-byte against the source run. Only HTML evidence-link destinations are adapted to this public folder; its embedded analysis data and JavaScript remain identical. The compressed demo and restored HTML both have recorded SHA-256 hashes in [demo_artifact.json](demo_artifact.json).

The restore helper is checked in a fresh folder and must refuse to overwrite a different existing HTML file. JSON validity, local evidence links, personal-information limits, file sizes and Git whitespace are checked before submission.

## Limits

A fresh full legacy geospatial-suite pass is not claimed. These software checks do not verify actual pedestrian entrances, weekly hours, meeting attendance, approved videos or supervisor approval.
