# Walking-speed sensitivity — December 7, 2026

**Author:** Sunil C.
**Project:** Walkable Cities / RL_Environment
**Status:** project report submitted for pull-request review; approval email and video evidence are still pending.

## Work recorded today

Added a sensitivity analysis using the previously verified distances for the same 23 Chicago and 123 Seattle residential features. All 24 reference/generated networks, both shop categories, both connector models and all previously retained layout seeds are preserved. Four declared speeds (0.8, 1.1, 1.4 and 1.7 m/s) are compared at five-, ten- and fifteen-minute budgets.

On real streets, five-minute grocery coverage changes from 100% at 1.4 m/s to 56.5% at 0.8 m/s in Chicago, and from 99.2% to 69.9% in Seattle. Fifteen-minute coverage changes much less. These are modelling scenarios on existing snapshots, not new observations of people, a new held-out-city test or new RL training.

## Reviewable artifacts

- [Offline interactive report](report.html) — download and open in a browser; no external scripts or services.
- [Methods and findings](METHODS.md).
- [Per-layout coverage export](coverage.csv): 1,152 rows.
- [Aggregated seed results](summary.json): 384 conditions.
- [Frozen analysis choices](protocol.json).
- [Numerical verification](verification.json): all 84,096 building/budget decisions checked.
- [Process log](FRICTIONAL.md).
- [Checks performed](checks.md).
- [Source/evidence register](sources.md).

Five focused tests pass, including a tamper-rejection integration test. The older full geospatial suite and source route-verifier rerun stalled on cloud-backed package reads and were stopped. The saved source export still matches the hash in its existing 7,008-route verification. A fresh full-suite pass is not claimed.

## Earlier evidence, not new work this week

The existing project baseline is commit [f4c7c60](https://github.com/sunil8446/walkable-cities/commit/f4c7c60), with a [Seattle flyover](https://github.com/sunil8446/walkable-cities/blob/f4c7c60/results/street-flyover/report.html) and an [eight-second silent example](https://github.com/sunil8446/walkable-cities/blob/f4c7c60/results/street-flyover/seattle-trip-1.webm). Those artifacts were completed by November 17 and already reported then.

Today's code and results are published in project commit [4722144](https://github.com/sunil8446/walkable-cities/commit/47221441f0e2ba89e375f12da378850ab78f9e5c). The project repository is private; reviewers need access to the source links. The report, methods, CSV and JSON included in this submission can be downloaded directly from this fellows folder without project-repository access.

## Outstanding submission evidence

- Current-week hours: no verified dated hours record has been supplied; no total is asserted here.
- Two required Brutalist videos: not rendered, PM-approved, linked or uploaded by this work. The old silent demo is not presented as satisfying those requirements.
- Weekly meeting/presentation: no attendance or delivered presentation is asserted. A required dated slides.html presentation still needs preparation/review.
- Shared Drive folder and direct rendered-video links: pending.
- Human review of claims: pending. The code is pushed to the project repository.
- Fellows report pull request: this submission. Approval email: not sent.

Earlier milestones are labelled by their original dates; this entry records the December 7 analysis. It does not reconstruct earlier weekly hours or process logs.

## Next research step

Inspect real entrance connections, snapping choices and barriers before stronger real-pedestrian-access claims. Keep speed sensitivity separate from the original learned replanning results.
