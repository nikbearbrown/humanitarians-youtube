# Street connections and shop access

**Report by Sunil C. — prepared December 10, 2026**
**Reporting week:** December 7–13, 2026, in progress. Analysis completed December 9.

- **Individual project:** [Walkable Cities](https://github.com/sunil8446/walkable-cities).
- **Group project:** RL_Environment / Optimus, within the [RL/Iacon workstream](../../project-managers/README.md#program-roster).
- **Project manager / supervision contacts:** [Dev S.](../../project-managers/README.md#program-roster) — task assignment and technical lead; [Shilpa V.](../../shilpa-v/) — reporting coordination. These are the observed roles, not a separate certification of a formal PM designation.
- **Role / GitHub:** AI Engineer · [@sunil8446](https://github.com/sunil8446).
- **Project code:** [commit 302d204](https://github.com/sunil8446/walkable-cities/commit/302d2044d64469de81552dcfe7b9656ac299aea5), private; access required.
- **Earlier work in this reporting week:** [December 7 walking-speed report](../2026-12-07-walking-speed-sensitivity/README.md), submitted in [merged PR #542](https://github.com/nikbearbrown/humanitarians-youtube/pull/542).
- **Process record:** [FRICTIONAL.md](FRICTIONAL.md), separate from this report.
- **Hours:** no verified current-week total supplied; none is asserted.
- **Presentation / slides:** not included; presentation delivery and attendance are not verified by this packet.
- **Required videos:** both approved links and Drive evidence remain outstanding.
- **Approval:** this is a progress-report submission for review, not a claim of supervisor approval or complete weekly compliance.

## What changed

Built on the December 7 speed study by comparing two ways that mapped residential buildings and shops join a street: the nearest junction, or the nearest point along a physical street. The same 24 reference/generated layouts, 146 residential features, 252 shops and all retained layout seeds are preserved.

The new street-point model splits a street at each feature projection. Two locations on the same street can route directly between their projections. Parallel streets stay available, and a geometric crossing does not create a junction. Both models charge the straight access leg at each end.

On Seattle's real streets, five-minute grocery coverage at 0.8 m/s changes from 86/123 origins (69.9%) to 97/123 (78.9%). Chicago changes from 13/23 (56.5%) to 14/23 (60.9%). At 1.4 m/s, coverage is unchanged in both reference areas. Across all layouts/categories, some individual routes lengthen. This is connection-model sensitivity, not evidence that actual pedestrian access improved.

Added a route inspector where a reviewer can change city, layout, category, speed, budget and residential origin, then compare paths, selected shops, street distance and straight access distance.

![Seattle five-minute grocery coverage at 0.8 m/s](preview.jpg)

## Evidence for each claim

| Claim | Artifact | What to check | Evidence class |
| --- | --- | --- | --- |
| Same locations and 24 layouts retained | [Protocol](protocol.json), [methods](METHODS.md) | Input hashes, graph sources, translated generated maps, model definitions | Saved source manifest; exact source files require project access |
| All 7,008 earlier access estimates reproduce | [Baseline check](baseline_verification.json), [independent audit](verification.json) | Record count, reachability and maximum distance error | Machine-checked in the project run |
| 7,008 new routes and 39,113 physical route segments audited | [Verification](verification.json), [all route estimates](access.csv) | Counts, distances, destination eligibility and source/output hashes | Machine-checked; full route-segment traces remain in the private source project |
| 84,096 building/budget decisions checked | [Coverage CSV](coverage.csv), [summaries](summary.json), [verification](verification.json) | Every layout, speed, budget, category and access model | Saved outputs and audit |
| Both shorter and longer routes retained | [Paired diagnostics](paired.json) | 3,504 pairs, common reachability and direction of distance change | Full paired export; repeated features are not independent people |
| Ten new focused tests and five prior sensitivity tests pass | [QA record](qa_checks.json), [checks performed](checks.md), [source commit](https://github.com/sunil8446/walkable-cities/commit/302d2044d64469de81552dcfe7b9656ac299aea5) | Test scope and limitations; no fresh full legacy-suite pass claimed | Recorded test results; rerun requires source access |
| Interactive report works across controls | [Demo archive](report.html.xz), [restore helper](open_demo.py), [source render checks](render_checks.json), [public-package render checks](package_render_checks.json), [preview](preview.jpg) | 576 rendering combinations and documented live browser views | Machine checks plus live browser inspection |
| Numerical evidence and rendering logic match the source | [Source/evidence register](sources.md), [demo manifest](demo_artifact.json) | CSV/JSON hashes; identical embedded data and JavaScript | File integrity checks; only evidence-link destinations changed |

## Open the public demo

Download this folder's files together. Run:

```sh
python3 open_demo.py
```

Then open the restored `report.html` in a browser. Python 3.12+ is sufficient; no package installation or private-repo access is needed for this demo. The helper verifies compressed and restored hashes and refuses to replace a different existing file. The demo is interactive offline; CSV/JSON evidence links work when the files stay together.

[Methods and interpretation](METHODS.md) explain how the source run is reproduced. Those full-project commands require the private project repository. The public packet includes the demo and result exports for review.

## Blockers and missing evidence

Actual entrances, barriers, terrain, signals and opening times are not modelled. The next research step is to inspect a fixed sample of disputed connections before treating either geometric model as ground truth. Owner: Sunil C.; no completion date is committed here.

A fresh full legacy geospatial-suite run remains uncompleted because dependency reads stalled. The new standard-library implementation has focused tests and an independent routing audit; that does not substitute for a fresh full-suite result.

Weekly hours, the presented slide deck, both approved Brutalist video links and Drive evidence are not supplied. The technical/reporting contacts above are known; a separate formal PM designation is not independently confirmed. These gaps remain visible for review. No new RL training, fresh-city test or population inference is claimed.

This report records completed analysis through December 9 and preparation on December 10. It does not claim work or hours for the remainder of the reporting week.
